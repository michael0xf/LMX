# numeric_extra:cminpack — method reference

Pinned source version: `1.3.15 / 49a7ea4e6edf`. License: MINPACK permissive (University of Chicago acknowledgment required).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `const double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `xp` | `double *` | Parameter of the source C declaration. |
| `fvecp` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `err` | `double *` | Parameter of the source C declaration. |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\chkder(m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xp := input_xp; fvecp := input_fvecp; mode := input_mode; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `ldr` | `int` | Parameter of the source C declaration. |
| `ipvt` | `const int *` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\covar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `fsumsq` | `double` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `ldr` | `int` | Parameter of the source C declaration. |
| `ipvt` | `const int *` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\covar1(m := input_m; n := input_n; fsumsq := input_fsumsq; r := input_r; ldr := input_ldr; ipvt := input_ipvt; tol := input_tol; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `r` | `const double *` | Parameter of the source C declaration. |
| `lr` | `int` | Parameter of the source C declaration. |
| `diag` | `const double *` | Parameter of the source C declaration. |
| `qtb` | `const double *` | Parameter of the source C declaration. |
| `delta` | `double` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\dogleg(n := input_n; r := input_r; lr := input_lr; diag := input_diag; qtb := input_qtb; delta := input_delta; x := input_x; wa1 := input_wa1; wa2 := input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `i` | `int` | Parameter of the source C declaration. |

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\fit\cminpack\dpmpar(i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `const double *` | Parameter of the source C declaration. |

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\fit\cminpack\enorm(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `const double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `ml` | `int` | Parameter of the source C declaration. |
| `mu` | `int` | Parameter of the source C declaration. |
| `epsfcn` | `double` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\fdjac1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; wa1 := input_wa1; wa2 := input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `const double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `epsfcn` | `double` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\fdjac2(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; epsfcn := input_epsfcn; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `xtol` | `double` | Parameter of the source C declaration. |
| `maxfev` | `int` | Parameter of the source C declaration. |
| `ml` | `int` | Parameter of the source C declaration. |
| `mu` | `int` | Parameter of the source C declaration. |
| `epsfcn` | `double` | Parameter of the source C declaration. |
| `diag` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `factor` | `double` | Parameter of the source C declaration. |
| `nprint` | `int` | Parameter of the source C declaration. |
| `nfev` | `int *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `lr` | `int` | Parameter of the source C declaration. |
| `qtf` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |
| `wa3` | `double *` | Parameter of the source C declaration. |
| `wa4` | `double *` | Parameter of the source C declaration. |

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\hybrd(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; xtol := input_xtol; maxfev := input_maxfev; ml := input_ml; mu := input_mu; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |
| `lwa` | `int` | Parameter of the source C declaration. |

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\hybrd1(fcn_nn := input_fcn_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; wa := input_wa; lwa := input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `xtol` | `double` | Parameter of the source C declaration. |
| `maxfev` | `int` | Parameter of the source C declaration. |
| `diag` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `factor` | `double` | Parameter of the source C declaration. |
| `nprint` | `int` | Parameter of the source C declaration. |
| `nfev` | `int *` | Parameter of the source C declaration. |
| `njev` | `int *` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `lr` | `int` | Parameter of the source C declaration. |
| `qtf` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |
| `wa3` | `double *` | Parameter of the source C declaration. |
| `wa4` | `double *` | Parameter of the source C declaration. |

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\hybrj(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; xtol := input_xtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; r := input_r; lr := input_lr; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |
| `lwa` | `int` | Parameter of the source C declaration. |

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\hybrj1(fcnder_nn := input_fcnder_nn; p := input_p; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; wa := input_wa; lwa := input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `ftol` | `double` | Parameter of the source C declaration. |
| `xtol` | `double` | Parameter of the source C declaration. |
| `gtol` | `double` | Parameter of the source C declaration. |
| `maxfev` | `int` | Parameter of the source C declaration. |
| `diag` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `factor` | `double` | Parameter of the source C declaration. |
| `nprint` | `int` | Parameter of the source C declaration. |
| `nfev` | `int *` | Parameter of the source C declaration. |
| `njev` | `int *` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `qtf` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |
| `wa3` | `double *` | Parameter of the source C declaration. |
| `wa4` | `double *` | Parameter of the source C declaration. |

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmder(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |
| `lwa` | `int` | Parameter of the source C declaration. |

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmder1(fcnder_mn := input_fcnder_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `ftol` | `double` | Parameter of the source C declaration. |
| `xtol` | `double` | Parameter of the source C declaration. |
| `gtol` | `double` | Parameter of the source C declaration. |
| `maxfev` | `int` | Parameter of the source C declaration. |
| `epsfcn` | `double` | Parameter of the source C declaration. |
| `diag` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `factor` | `double` | Parameter of the source C declaration. |
| `nprint` | `int` | Parameter of the source C declaration. |
| `nfev` | `int *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `qtf` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |
| `wa3` | `double *` | Parameter of the source C declaration. |
| `wa4` | `double *` | Parameter of the source C declaration. |

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmdif(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; epsfcn := input_epsfcn; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; fjac := input_fjac; ldfjac := input_ldfjac; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `iwa` | `int *` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |
| `lwa` | `int` | Parameter of the source C declaration. |

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmdif1(fcn_mn := input_fcn_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; tol := input_tol; iwa := input_iwa; wa := input_wa; lwa := input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `ldr` | `int` | Parameter of the source C declaration. |
| `ipvt` | `const int *` | Parameter of the source C declaration. |
| `diag` | `const double *` | Parameter of the source C declaration. |
| `qtb` | `const double *` | Parameter of the source C declaration. |
| `delta` | `double` | Parameter of the source C declaration. |
| `par` | `double *` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `sdiag` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\lmpar(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; delta := input_delta; par := input_par; x := input_x; sdiag := input_sdiag; wa1 := input_wa1; wa2 := input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `ftol` | `double` | Parameter of the source C declaration. |
| `xtol` | `double` | Parameter of the source C declaration. |
| `gtol` | `double` | Parameter of the source C declaration. |
| `maxfev` | `int` | Parameter of the source C declaration. |
| `diag` | `double *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `factor` | `double` | Parameter of the source C declaration. |
| `nprint` | `int` | Parameter of the source C declaration. |
| `nfev` | `int *` | Parameter of the source C declaration. |
| `njev` | `int *` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `qtf` | `double *` | Parameter of the source C declaration. |
| `wa1` | `double *` | Parameter of the source C declaration. |
| `wa2` | `double *` | Parameter of the source C declaration. |
| `wa3` | `double *` | Parameter of the source C declaration. |
| `wa4` | `double *` | Parameter of the source C declaration. |

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmstr(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; ftol := input_ftol; xtol := input_xtol; gtol := input_gtol; maxfev := input_maxfev; diag := input_diag; mode := input_mode; factor := input_factor; nprint := input_nprint; nfev := input_nfev; njev := input_njev; ipvt := input_ipvt; qtf := input_qtf; wa1 := input_wa1; wa2 := input_wa2; wa3 := input_wa3; wa4 := input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `fvec` | `double *` | Parameter of the source C declaration. |
| `fjac` | `double *` | Parameter of the source C declaration. |
| `ldfjac` | `int` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |
| `lwa` | `int` | Parameter of the source C declaration. |

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\fit\cminpack\lmstr1(fcnderstr_mn := input_fcnderstr_mn; p := input_p; m := input_m; n := input_n; x := input_x; fvec := input_fvec; fjac := input_fjac; ldfjac := input_ldfjac; tol := input_tol; ipvt := input_ipvt; wa := input_wa; lwa := input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `q` | `double *` | Parameter of the source C declaration. |
| `ldq` | `int` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\qform(m := input_m; n := input_n; q := input_q; ldq := input_ldq; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double *` | Parameter of the source C declaration. |
| `lda` | `int` | Parameter of the source C declaration. |
| `pivot` | `int` | Parameter of the source C declaration. |
| `ipvt` | `int *` | Parameter of the source C declaration. |
| `lipvt` | `int` | Parameter of the source C declaration. |
| `rdiag` | `double *` | Parameter of the source C declaration. |
| `acnorm` | `double *` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\qrfac(m := input_m; n := input_n; a := input_a; lda := input_lda; pivot := input_pivot; ipvt := input_ipvt; lipvt := input_lipvt; rdiag := input_rdiag; acnorm := input_acnorm; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `ldr` | `int` | Parameter of the source C declaration. |
| `ipvt` | `const int *` | Parameter of the source C declaration. |
| `diag` | `const double *` | Parameter of the source C declaration. |
| `qtb` | `const double *` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `sdiag` | `double *` | Parameter of the source C declaration. |
| `wa` | `double *` | Parameter of the source C declaration. |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\qrsolv(n := input_n; r := input_r; ldr := input_ldr; ipvt := input_ipvt; diag := input_diag; qtb := input_qtb; x := input_x; sdiag := input_sdiag; wa := input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `a` | `double *` | Parameter of the source C declaration. |
| `lda` | `int` | Parameter of the source C declaration. |
| `v` | `const double *` | Parameter of the source C declaration. |
| `w` | `const double *` | Parameter of the source C declaration. |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\r1mpyq(m := input_m; n := input_n; a := input_a; lda := input_lda; v := input_v; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `s` | `double *` | Parameter of the source C declaration. |
| `ls` | `int` | Parameter of the source C declaration. |
| `u` | `const double *` | Parameter of the source C declaration. |
| `v` | `double *` | Parameter of the source C declaration. |
| `w` | `double *` | Parameter of the source C declaration. |
| `sing` | `int *` | Parameter of the source C declaration. |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\r1updt(m := input_m; n := input_n; s := input_s; ls := input_ls; u := input_u; v := input_v; w := input_w; sing := input_sing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `ldr` | `int` | Parameter of the source C declaration. |
| `w` | `const double *` | Parameter of the source C declaration. |
| `b` | `double *` | Parameter of the source C declaration. |
| `alpha` | `double *` | Parameter of the source C declaration. |
| `cos` | `double *` | Parameter of the source C declaration. |
| `sin` | `double *` | Parameter of the source C declaration. |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\fit\cminpack\rwupdt(n := input_n; r := input_r; ldr := input_ldr; w := input_w; b := input_b; alpha := input_alpha; cos := input_cos; sin := input_sin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
