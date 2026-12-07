# numeric_extra:cminpack — method reference

Pinned source version: `1.3.15 / 49a7ea4e6edf`. License: MINPACK permissive (University of Chicago acknowledgment required).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `xp` | `@double` | — |
| `fvecp` | `@double` | — |
| `mode` | `int` | — |
| `err` | `@double` | — |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Call shape [`chkder`](../math.lm2#L2388):**

```lm2
math\fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Call shape [`covar`](../math.lm2#L2596):**

```lm2
math\fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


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
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Call shape [`covar1`](../math.lm2#L2412):**

```lm2
math\fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `lr` | `int` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `delta` | `double` | — |
| `x` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`dogleg`](../math.lm2#L2361):**

```lm2
math\fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | — |

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Call shape [`dpmpar`](../math.lm2#L1844):**

```lm2
math\fit\cminpack\dpmpar(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `x` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Call shape [`enorm`](../math.lm2#L2336):**

```lm2
math\fit\cminpack\enorm(input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Native result:** `int`.

**Call shape [`fdjac1`](../math.lm2#L1988):**

```lm2
math\fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `epsfcn` | `double` | — |
| `wa` | `@double` | — |

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Call shape [`fdjac2`](../math.lm2#L1872):**

```lm2
math\fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `xtol` | `double` | — |
| `maxfev` | `int` | — |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`hybrd`](../math.lm2#L2044):**

```lm2
math\fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `c.cminpack_func_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrd1`](../math.lm2#L2068):**

```lm2
math\fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_nn` | `c.cminpack_funcder_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `xtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`hybrj`](../math.lm2#L2208):**

```lm2
math\fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_nn` | `c.cminpack_funcder_nn` | — |
| `p` | `@` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrj1`](../math.lm2#L2236):**

```lm2
math\fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_mn` | `c.cminpack_funcder_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmder`](../math.lm2#L2156):**

```lm2
math\fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_mn` | `c.cminpack_funcder_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `ipvt` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmder1`](../math.lm2#L2100):**

```lm2
math\fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `epsfcn` | `double` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmdif`](../math.lm2#L1928):**

```lm2
math\fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `c.cminpack_func_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `tol` | `double` | — |
| `iwa` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmdif1`](../math.lm2#L1956):**

```lm2
math\fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `delta` | `double` | — |
| `par` | `@double` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`lmpar`](../math.lm2#L2552):**

```lm2
math\fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `c.cminpack_funcderstr_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `ftol` | `double` | — |
| `xtol` | `double` | — |
| `gtol` | `double` | — |
| `maxfev` | `int` | — |
| `diag` | `@double` | — |
| `mode` | `int` | — |
| `factor` | `double` | — |
| `nprint` | `int` | — |
| `nfev` | `@int` | — |
| `njev` | `@int` | — |
| `ipvt` | `@int` | — |
| `qtf` | `@double` | — |
| `wa1` | `@double` | — |
| `wa2` | `@double` | — |
| `wa3` | `@double` | — |
| `wa4` | `@double` | — |

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmstr`](../math.lm2#L2292):**

```lm2
math\fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `c.cminpack_funcderstr_mn` | — |
| `p` | `@` | — |
| `m` | `int` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `fvec` | `@double` | — |
| `fjac` | `@double` | — |
| `ldfjac` | `int` | — |
| `tol` | `double` | — |
| `ipvt` | `@int` | — |
| `wa` | `@double` | — |
| `lwa` | `int` | — |

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmstr1`](../math.lm2#L2324):**

```lm2
math\fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `q` | `@double` | — |
| `ldq` | `int` | — |
| `wa` | `@double` | — |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Call shape [`qform`](../math.lm2#L2498):**

```lm2
math\fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `pivot` | `int` | — |
| `ipvt` | `@int` | — |
| `lipvt` | `int` | — |
| `rdiag` | `@double` | — |
| `acnorm` | `@double` | — |
| `wa` | `@double` | — |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Call shape [`qrfac`](../math.lm2#L2481):**

```lm2
math\fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `c.lmx_numeric_extra_cminpack_readonly_int_ea10642047` | — |
| `diag` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `qtb` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa` | `@double` | — |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Call shape [`qrsolv`](../math.lm2#L2577):**

```lm2
math\fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `v` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `w` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Call shape [`r1mpyq`](../math.lm2#L2431):**

```lm2
math\fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `s` | `@double` | — |
| `ls` | `int` | — |
| `u` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `v` | `@double` | — |
| `w` | `@double` | — |
| `sing` | `@int` | — |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Call shape [`r1updt`](../math.lm2#L2454):**

```lm2
math\fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `w` | `c.lmx_numeric_extra_cminpack_readonly_double_4d0578473b` | — |
| `b` | `@double` | — |
| `alpha` | `@double` | — |
| `cos` | `@double` | — |
| `sin` | `@double` | — |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Call shape [`rwupdt`](../math.lm2#L2521):**

```lm2
math\fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
