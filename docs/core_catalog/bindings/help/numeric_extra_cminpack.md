# numeric_extra:cminpack — method reference

Pinned source version: `1.3.15 / 49a7ea4e6edf`. License: MINPACK permissive (University of Chicago acknowledgment required).

<a id="example"></a>
## LMX example · `enorm`

Two model residuals are 3 and 4. Store them in a contiguous array of doubles and find the vector length.

```lm2
ResidualLength:
    const: @double: residuals
    return: double
    run:
        int: count := 2
        return: math.fit\cminpack\enorm(count residuals)
```

The squared residuals sum to 25, giving Euclidean norm 5.

[`enorm`](#method-capi_a3b86c2a6774e584)

## Practical examples

- [A root of a nonlinear equation](#scenario-more_science_nonlinear_square_root)

## Function examples

[`dpmpar`](#worked-capi_aa549ecdc1e6355d) · [`hybrd1`](#worked-capi_2ba09feffb6cabc4)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `const: @double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `xp` | `@double` | On mode 1 receives a neighboring point at which the caller evaluates the function for the mode-2 derivative check. † |
| `fvecp` | `@double` | Function values evaluated at xp, supplied for the mode-2 gradient consistency check. † |
| `mode` | `int` | Selects the preparation or checking phase of derivative verification. † |
| `err` | `@double` | Per-function derivative-consistency scores: values near one indicate agreement and values near zero disagreement. † |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Call shape [`chkder`](../math.lm2#L2577):**

```lm2
math.fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
```

**C implementation:** [chkder.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fchkder.c&lang=en#line-11)

Source: [cminpack.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-311) · [LMX adapter: math.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2556)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:311 (cminpack: chkder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-311) · [LMX adapter: math.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2556)


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of variables, equal to the order of the triangular factor. † |
| `r` | `@double` | Upper-triangular QR factor on entry, overwritten with the symmetric covariance matrix. † |
| `ldr` | `int` | Leading dimension of the column-major matrix r. † |
| `ipvt` | `const: @int` | Column-pivot permutation used by the matrix factorization. † |
| `tol` | `double` | Relative diagonal tolerance used to decide the numerical rank of the triangular factor. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Call shape [`covar`](../math.lm2#L2767):**

```lm2
math.fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
```

**C implementation:** [covar.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar.c&lang=en#line-6)

Source: [cminpack.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-343) · [LMX adapter: math.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2753)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:343 (cminpack: covar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-343) · [LMX adapter: math.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2753)


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of residual observations used when scaling the covariance estimate. † |
| `n` | `int` | Number of variables, equal to the order of the triangular factor. † |
| `fsumsq` | `double` | Sum of squared residuals used to scale the inverse-normal-matrix covariance. † |
| `r` | `@double` | Upper-triangular QR factor on entry, overwritten with the symmetric covariance matrix. † |
| `ldr` | `int` | Leading dimension of the column-major matrix r. † |
| `ipvt` | `const: @int` | Column-pivot permutation used by the matrix factorization. † |
| `tol` | `double` | Relative diagonal tolerance used to decide the numerical rank of the triangular factor. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Call shape [`covar1`](../math.lm2#L2600):**

```lm2
math.fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
```

**C implementation:** [covar1.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fcovar1.c&lang=en#line-12)

Source: [cminpack.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-354) · [LMX adapter: math.lm2:2582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2582)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:354 (cminpack: covar1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-354) · [LMX adapter: math.lm2:2582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2582)


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of variables, equal to the order of the triangular factor. † |
| `r` | `const: @double` | Upper-triangular QR factor stored rowwise in packed form. † |
| `lr` | `int` | Number of available entries in packed r, at least n*(n+1)/2. † |
| `diag` | `const: @double` | Scaling factors for the optimization variables. † |
| `qtb` | `const: @double` | First n components of Q-transpose times the right-hand-side vector. † |
| `delta` | `double` | Upper bound on the Euclidean norm of the diagonally scaled solution step. † |
| `x` | `@double` | Receives the dogleg solution step within the scaled trust-region bound. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`dogleg`](../math.lm2#L2551):**

```lm2
math.fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
```

**C implementation:** [dogleg.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdogleg.c&lang=en#line-13)

Source: [cminpack.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-359) · [LMX adapter: math.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2534)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:359 (cminpack: dogleg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-359) · [LMX adapter: math.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2534)


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | Machine-constant selector: 1 for relative precision, 2 for the smallest positive magnitude, 3 for the largest magnitude. † |

**LMX result type:** `double`.

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Call shape [`dpmpar`](../math.lm2#L2088):**

```lm2
math.fit\cminpack\dpmpar(input_i)
```

<a id="worked-capi_aa549ecdc1e6355d"></a>
**LMX example · `dpmpar`**

Find the gap from one to the next larger machine number.

```lm2
int: parameter := 1
double: epsilon := math.fit\cminpack\dpmpar(parameter)
```

For standard double precision it is about 2.22 × 10⁻¹⁶.

**C implementation:** [dpmpar.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fdpmpar.c&lang=en#line-9)

Source: [cminpack.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-316) · [LMX adapter: math.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2082)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:316 (cminpack: dpmpar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-316) · [LMX adapter: math.lm2:2082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2082)


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of components in the vector whose norm is computed. † |
| `x` | `const: @double` | Vector whose Euclidean norm is computed with overflow/underflow protection. † |

**LMX result type:** `double`.

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Call shape [`enorm`](../math.lm2#L2529):**

```lm2
math.fit\cminpack\enorm(input_n input_x)
```

**C implementation:** [enorm.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fenorm.c&lang=en#line-98)

Source: [cminpack.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-319) · [LMX adapter: math.lm2:2522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2522)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:319 (cminpack: enorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-319) · [LMX adapter: math.lm2:2522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2522)


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `const: @double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `ml` | `int` | Number of Jacobian subdiagonals in the assumed band structure. † |
| `mu` | `int` | Number of Jacobian superdiagonals in the assumed band structure. † |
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
math.fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
```

Source: [cminpack.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-334) · [LMX adapter: math.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2194)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:334 (cminpack: fdjac1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-334) · [LMX adapter: math.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2194)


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
| `fvec` | `const: @double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Call shape [`fdjac2`](../math.lm2#L2115):**

```lm2
math.fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
```

Source: [cminpack.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-325) · [LMX adapter: math.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2093)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:325 (cminpack: fdjac2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-325) · [LMX adapter: math.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2093)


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
| `ml` | `int` | Number of Jacobian subdiagonals in the assumed band structure. † |
| `mu` | `int` | Number of Jacobian superdiagonals in the assumed band structure. † |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `r` | `@double` | Receives the packed upper-triangular factor from the final approximate-Jacobian QR decomposition. † |
| `lr` | `int` | Number of available entries in packed r, at least n*(n+1)/2. † |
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

**Call shape [`hybrd`](../math.lm2#L2268):**

```lm2
math.fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Source: [cminpack.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-223) · [LMX adapter: math.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2223)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:223 (cminpack: hybrd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-223) · [LMX adapter: math.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2223)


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
| `tol` | `double` | Nonnegative convergence tolerance for the simplified solver's relative-error stopping tests. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | Number of elements allocated in the solver work array wa. † |

**LMX result type:** `int`.

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrd1`](../math.lm2#L2291):**

```lm2
math.fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
```

<a id="worked-capi_2ba09feffb6cabc4"></a>
**LMX example · `hybrd1`**

Compare the result of `hybrd1` with a reference value `expected` of the same type.

```lm2
int:
    observed := math.fit\cminpack\hybrd1(fcn_nn p n x fvec tol wa lwa)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

Source: [cminpack.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-215) · [LMX adapter: math.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2273)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:215 (cminpack: hybrd1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-215) · [LMX adapter: math.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2273)

<a id="scenario-more_science_nonlinear_square_root"></a>
**A root of a nonlinear equation**

Find the positive root of x²−2=0 with MINPACK’s hybrid method. Initial guess 1 selects the desired branch; one variable requires eight workspace elements.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_cminpack.lm2"

NonlinearSquareRoot:
    return: int
    run:
        [1]double:
            x := [1]
            residual
        [8]double: work
        int: status := math.fit\hybrd1(CminpackNative\squareRootResidual() 0 1 @x[0] @residual[0] 1e-10 @work[0] 8)
        Standard\assert(status = 1)
        Standard\assert(math.fabs(x[0] - math.sqrt(2.0)) < 1e-10)
        Standard\assert(math.fabs(residual[0]) < 1e-12)
        Standard\puts("root of x^2 - 2 = sqrt(2); residual < 1e-12")
        return: 0
```

The result is √2 with absolute error below 10⁻¹⁰. Check convergence and a residual below 10⁻¹².

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_nonlinear_square_root.lm3&lang=en&ref=main#line-1)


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
| `r` | `@double` | Receives the packed upper-triangular factor from the final approximate-Jacobian QR decomposition. † |
| `lr` | `int` | Number of available entries in packed r, at least n*(n+1)/2. † |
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

**Call shape [`hybrj`](../math.lm2#L2441):**

```lm2
math.fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Source: [cminpack.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-241) · [LMX adapter: math.lm2:2399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2399)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:241 (cminpack: hybrj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-241) · [LMX adapter: math.lm2:2399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2399)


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
| `tol` | `double` | Nonnegative convergence tolerance for the simplified solver's relative-error stopping tests. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | Number of elements allocated in the solver work array wa. † |

**LMX result type:** `int`.

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrj1`](../math.lm2#L2394):**

```lm2
math.fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
```

Source: [cminpack.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-233) · [LMX adapter: math.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2372)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:233 (cminpack: hybrj1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-233) · [LMX adapter: math.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2372)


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

**Call shape [`lmder`](../math.lm2#L2367):**

```lm2
math.fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Source: [cminpack.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-282) · [LMX adapter: math.lm2:2326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2326)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:282 (cminpack: lmder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-282) · [LMX adapter: math.lm2:2326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2326)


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
| `tol` | `double` | Nonnegative convergence tolerance for the simplified solver's relative-error stopping tests. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | Number of elements allocated in the solver work array wa. † |

**LMX result type:** `int`.

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmder1`](../math.lm2#L2321):**

```lm2
math.fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Source: [cminpack.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-273) · [LMX adapter: math.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:273 (cminpack: lmder1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-273) · [LMX adapter: math.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2296)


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

**Call shape [`lmdif`](../math.lm2#L2163):**

```lm2
math.fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Source: [cminpack.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-261) · [LMX adapter: math.lm2:2120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2120)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:261 (cminpack: lmdif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-261) · [LMX adapter: math.lm2:2120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2120)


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
| `tol` | `double` | Nonnegative convergence tolerance for the simplified solver's relative-error stopping tests. † |
| `iwa` | `@int` | Integer work array of length n used for the QR column permutation. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | Number of elements allocated in the solver work array wa. † |

**LMX result type:** `int`.

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmdif1`](../math.lm2#L2189):**

```lm2
math.fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
```

Source: [cminpack.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-252) · [LMX adapter: math.lm2:2168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2168)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:252 (cminpack: lmdif1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-252) · [LMX adapter: math.lm2:2168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2168)


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | Input upper-triangular QR factor; its lower triangle is reused for the transposed augmented-system factor. † |
| `ldr` | `int` | Leading dimension of the column-major matrix r. † |
| `ipvt` | `const: @int` | Column-pivot permutation used by the matrix factorization. † |
| `diag` | `const: @double` | Scaling factors for the optimization variables. † |
| `qtb` | `const: @double` | First n components of Q-transpose times the right-hand-side vector. † |
| `delta` | `double` | Upper bound on the Euclidean norm of the diagonally scaled solution step. † |
| `par` | `@double` | Initial nonnegative Levenberg–Marquardt damping estimate on entry; receives the chosen damping parameter. † |
| `x` | `@double` | Receives the least-squares solution of the diagonally augmented system. † |
| `sdiag` | `@double` | Receives diagonal entries of the upper-triangular augmented-system factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`lmpar`](../math.lm2#L2725):**

```lm2
math.fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
```

**C implementation:** [lmpar.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Flmpar.c&lang=en#line-11)

Source: [cminpack.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-380) · [LMX adapter: math.lm2:2702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2702)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:380 (cminpack: lmpar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-380) · [LMX adapter: math.lm2:2702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2702)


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

**Call shape [`lmstr`](../math.lm2#L2517):**

```lm2
math.fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Source: [cminpack.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-302) · [LMX adapter: math.lm2:2476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2476)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:302 (cminpack: lmstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-302) · [LMX adapter: math.lm2:2476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2476)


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
| `tol` | `double` | Nonnegative convergence tolerance for the simplified solver's relative-error stopping tests. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | Number of elements allocated in the solver work array wa. † |

**LMX result type:** `int`.

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmstr1`](../math.lm2#L2471):**

```lm2
math.fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Source: [cminpack.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-294) · [LMX adapter: math.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2446)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:294 (cminpack: lmstr1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-294) · [LMX adapter: math.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2446)


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `q` | `@double` | Factored Householder representation on entry, replaced by the explicit orthogonal matrix Q. † |
| `ldq` | `int` | Leading dimension of the column-major q array. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Call shape [`qform`](../math.lm2#L2677):**

```lm2
math.fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
```

**C implementation:** [qform.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqform.c&lang=en#line-10)

Source: [cminpack.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-371) · [LMX adapter: math.lm2:2666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2666)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:371 (cminpack: qform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-371) · [LMX adapter: math.lm2:2666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2666)


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `a` | `@double` | Input matrix overwritten by its QR factorization and Householder-vector data. † |
| `lda` | `int` | Leading dimension of the column-major matrix a. † |
| `pivot` | `int` | Whether QR factorization uses column pivoting. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `lipvt` | `int` | Length allocated for the column-permutation array ipvt. † |
| `rdiag` | `@double` | Receives the diagonal entries of the upper-triangular factor R. † |
| `acnorm` | `@double` | Receives Euclidean norms of the original matrix columns. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Call shape [`qrfac`](../math.lm2#L2661):**

```lm2
math.fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
```

**C implementation:** [qrfac.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrfac.c&lang=en#line-12)

Source: [cminpack.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-363) · [LMX adapter: math.lm2:2643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2643)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:363 (cminpack: qrfac)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-363) · [LMX adapter: math.lm2:2643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2643)


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | Input upper-triangular QR factor; its lower triangle is reused for the transposed augmented-system factor. † |
| `ldr` | `int` | Leading dimension of the column-major matrix r. † |
| `ipvt` | `const: @int` | Column-pivot permutation used by the matrix factorization. † |
| `diag` | `const: @double` | Scaling factors for the optimization variables. † |
| `qtb` | `const: @double` | First n components of Q-transpose times the right-hand-side vector. † |
| `x` | `@double` | Receives the least-squares solution of the diagonally augmented system. † |
| `sdiag` | `@double` | Receives diagonal entries of the upper-triangular augmented-system factor. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Call shape [`qrsolv`](../math.lm2#L2748):**

```lm2
math.fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
```

**C implementation:** [qrsolv.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fqrsolv.c&lang=en#line-6)

Source: [cminpack.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-367) · [LMX adapter: math.lm2:2730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2730)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:367 (cminpack: qrsolv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-367) · [LMX adapter: math.lm2:2730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2730)


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `a` | `@double` | Matrix updated in place by the orthogonal rotations encoded in v and w. † |
| `lda` | `int` | Leading dimension of the column-major matrix a. † |
| `v` | `const: @double` | Compact Givens-rotation parameters returned by the rank-one update routine. † |
| `w` | `const: @double` | Compact Givens-rotation parameters returned by the rank-one update routine. † |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Call shape [`r1mpyq`](../math.lm2#L2617):**

```lm2
math.fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
```

**C implementation:** [r1mpyq.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1mpyq.c&lang=en#line-11)

Source: [cminpack.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-377) · [LMX adapter: math.lm2:2605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2605)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:377 (cminpack: r1mpyq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-377) · [LMX adapter: math.lm2:2605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2605)


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `s` | `@double` | Packed columnwise lower-trapezoidal matrix, replaced by the triangularized rank-one update. † |
| `ls` | `int` | Allocated element count of packed s; the caller must provide at least n*(2*m-n+1)/2 entries. † |
| `u` | `const: @double` | Length-m left vector of the rank-one update u*v-transpose. † |
| `v` | `@double` | Length-n update vector on entry; receives parameters of the first family of Givens rotations. † |
| `w` | `@double` | Workspace/output for parameters of the second family of Givens rotations. † |
| `sing` | `@int` | Receives a true value if an updated diagonal entry is zero. † |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Call shape [`r1updt`](../math.lm2#L2638):**

```lm2
math.fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
```

**C implementation:** [r1updt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Fr1updt.c&lang=en#line-11)

Source: [cminpack.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-374) · [LMX adapter: math.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2622)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:374 (cminpack: r1updt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-374) · [LMX adapter: math.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2622)


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | Upper-triangular matrix updated after adding row w to the QR system. † |
| `ldr` | `int` | Leading dimension of the column-major matrix r. † |
| `w` | `const: @double` | New length-n row to append to the triangular system. † |
| `b` | `@double` | First n right-hand-side components, transformed in place by the new Givens rotations. † |
| `alpha` | `@double` | Last right-hand-side component before and after applying the new rotations. † |
| `cos` | `@double` | Receives cosine values of the new Givens rotations. † |
| `sin` | `@double` | Receives sine values of the new Givens rotations. † |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Call shape [`rwupdt`](../math.lm2#L2697):**

```lm2
math.fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
```

**C implementation:** [rwupdt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Fsrc%2Frwupdt.c&lang=en#line-11)

Source: [cminpack.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-385) · [LMX adapter: math.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2682)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [C source: cminpack.h:385 (cminpack: rwupdt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcminpack%2Finclude%2Fcminpack.h&lang=en#line-385) · [LMX adapter: math.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-2682)
