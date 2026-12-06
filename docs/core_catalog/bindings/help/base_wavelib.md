# base:wavelib — method reference

Pinned source version: `snapshot 2025-12-12`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `N` | `int` | Parameter of the source C declaration. |
| `L` | `int` | Parameter of the source C declaration. |

```c
conv_object conv_init ( int N , int L )
```

**Native result:** `conv_object`.

**Call shape:**

```lm2
math\transform\wavelib\conv_init(N := input_N; L := input_L)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\cwt(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `cwt_object` | Parameter of the source C declaration. |

```c
void cwt_free ( cwt_object object )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\cwt_free(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wave` | `const char *` | Parameter of the source C declaration. |
| `param` | `double` | Parameter of the source C declaration. |
| `siglength` | `int` | Parameter of the source C declaration. |
| `dt` | `double` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Native result:** `cwt_object`.

**Call shape:**

```lm2
math\transform\wavelib\cwt_init(wave := input_wave; param := input_param; siglength := input_siglength; dt := input_dt; J := input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |

```c
void cwt_summary ( cwt_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\cwt_summary(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Parameter of the source C declaration. |
| `signal` | `double *` | Parameter of the source C declaration. |
| `denoised` | `double *` | Parameter of the source C declaration. |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `denoise_object` | Parameter of the source C declaration. |

```c
void denoise_free ( denoise_object object )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `length` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `wname` | `const char *` | Parameter of the source C declaration. |

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Native result:** `denoise_object`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `A` | `double *` | Parameter of the source C declaration. |
| `row` | `int` | Parameter of the source C declaration. |
| `col` | `int` | Parameter of the source C declaration. |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\dispWT2Coeffs(A := input_A; row := input_row; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\dwpt(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void dwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\dwt(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `inp` | `double *` | Parameter of the source C declaration. |

```c
double * dwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\dwt2(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `N` | `int` | Parameter of the source C declaration. |
| `sgn` | `int` | Parameter of the source C declaration. |

```c
fft_object fft_init ( int N , int sgn )
```

hsfft.c

Created on: Apr 14, 2013
Author: Rafat Hussain

**Native result:** `fft_object`.

**Call shape:**

```lm2
math\transform\wavelib\fft_init(N := input_N; sgn := input_sgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `N` | `int` | Parameter of the source C declaration. |
| `sgn` | `int` | Parameter of the source C declaration. |

```c
fft_real_object fft_real_init ( int N , int sgn )
```

real.c

Created on: Apr 20, 2013
Author: Rafat Hussain

**Native result:** `fft_real_object`.

**Call shape:**

```lm2
math\transform\wavelib\fft_real_init(N := input_N; sgn := input_sgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `N` | `int` | Parameter of the source C declaration. |

```c
int getCWTScaleLength ( int N )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\transform\wavelib\getCWTScaleLength(8)
```

Source-grounded example from the component help. Expected result: 4. Execution: NOT_RUN.

**Call shape:**

```lm2
math\transform\wavelib\getCWTScaleLength(N := input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `X` | `int` | Parameter of the source C declaration. |
| `Y` | `int` | Parameter of the source C declaration. |
| `coeffs` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\getDWPTCoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `X` | `int` | Parameter of the source C declaration. |

```c
int getDWPTNodelength ( wpt_object wt , int X )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\transform\wavelib\getDWPTNodelength(wt := input_wt; X := input_X)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `coeff` | `double *` | Parameter of the source C declaration. |
| `length` | `int *` | Parameter of the source C declaration. |
| `ctype` | `const char *` | Parameter of the source C declaration. |
| `ext` | `const char *` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `lpr` | `double *` | Parameter of the source C declaration. |
| `hpr` | `double *` | Parameter of the source C declaration. |
| `lf` | `int` | Parameter of the source C declaration. |
| `siglength` | `int` | Parameter of the source C declaration. |
| `reccoeff` | `double *` | Parameter of the source C declaration. |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `wavecoeffs` | `double *` | Parameter of the source C declaration. |

```c
double * getDWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\getDWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `wavecoeffs` | `double *` | Parameter of the source C declaration. |

```c
double * getMODWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\getMODWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `wavecoeffs` | `double *` | Parameter of the source C declaration. |

```c
double * getSWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\getSWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `wcoeffs` | `double *` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `type` | `char *` | Parameter of the source C declaration. |
| `rows` | `int *` | Parameter of the source C declaration. |
| `cols` | `int *` | Parameter of the source C declaration. |

```c
double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\getWT2Coeffs(wt := input_wt; wcoeffs := input_wcoeffs; level := input_level; type := input_type; rows := input_rows; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Parameter of the source C declaration. |
| `X` | `int` | Parameter of the source C declaration. |
| `Y` | `int` | Parameter of the source C declaration. |
| `coeffs` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\getWTREECoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Parameter of the source C declaration. |
| `X` | `int` | Parameter of the source C declaration. |

```c
int getWTREENodelength ( wtree_object wt , int X )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\transform\wavelib\getWTREENodelength(wt := input_wt; X := input_X)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |
| `cwtop` | `double *` | Parameter of the source C declaration. |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\icwt(wt := input_wt; cwtop := input_cwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `dwtop` | `double *` | Parameter of the source C declaration. |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\idwpt(wt := input_wt; dwtop := input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `dwtop` | `double *` | Parameter of the source C declaration. |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\idwt(wt := input_wt; dwtop := input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `wavecoeff` | `double *` | Parameter of the source C declaration. |
| `oup` | `double *` | Parameter of the source C declaration. |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\idwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `dwtop` | `double *` | Parameter of the source C declaration. |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\imodwt(wt := input_wt; dwtop := input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `wavecoeff` | `double *` | Parameter of the source C declaration. |
| `oup` | `double *` | Parameter of the source C declaration. |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\imodwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `swtop` | `double *` | Parameter of the source C declaration. |

```c
void iswt ( wt_object wt , double * swtop )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\iswt(wt := input_wt; swtop := input_swtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `wavecoeffs` | `double *` | Parameter of the source C declaration. |
| `oup` | `double *` | Parameter of the source C declaration. |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\iswt2(wt := input_wt; wavecoeffs := input_wavecoeffs; oup := input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |

```c
double mad ( double * x , int N )
```

**Native result:** `double`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void modwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\modwt(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `inp` | `double *` | Parameter of the source C declaration. |

```c
double * modwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\modwt2(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `signal` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `wname` | `const char *` | Parameter of the source C declaration. |
| `cmethod` | `const char *` | Parameter of the source C declaration. |
| `ext` | `const char *` | Parameter of the source C declaration. |
| `thresh` | `const char *` | Parameter of the source C declaration. |
| `denoised` | `double *` | Parameter of the source C declaration. |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |
| `pad` | `int` | Parameter of the source C declaration. |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setCWTPadding(wt := input_wt; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |
| `scale` | `const double *` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `s0` | `double` | Parameter of the source C declaration. |
| `dj` | `double` | Parameter of the source C declaration. |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setCWTScaleVector(wt := input_wt; scale := input_scale; J := input_J; s0 := input_s0; dj := input_dj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Parameter of the source C declaration. |
| `s0` | `double` | Parameter of the source C declaration. |
| `dj` | `double` | Parameter of the source C declaration. |
| `type` | `const char *` | Parameter of the source C declaration. |
| `power` | `int` | Parameter of the source C declaration. |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setCWTScales(wt := input_wt; s0 := input_s0; dj := input_dj; type := input_type; power := input_power)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `entropy` | `const char *` | Parameter of the source C declaration. |
| `eparam` | `double` | Parameter of the source C declaration. |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setDWPTEntropy(wt := input_wt; entropy := input_entropy; eparam := input_eparam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |
| `extension` | `const char *` | Parameter of the source C declaration. |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setDWPTExtension(wt := input_wt; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `extension` | `const char *` | Parameter of the source C declaration. |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setDWT2Extension(wt := input_wt; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `extension` | `const char *` | Parameter of the source C declaration. |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setDWTExtension(wt := input_wt; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Parameter of the source C declaration. |
| `dmethod` | `const char *` | Parameter of the source C declaration. |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Parameter of the source C declaration. |
| `thresh` | `const char *` | Parameter of the source C declaration. |
| `level` | `const char *` | Parameter of the source C declaration. |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Parameter of the source C declaration. |
| `extension` | `const char *` | Parameter of the source C declaration. |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Parameter of the source C declaration. |
| `wmethod` | `const char *` | Parameter of the source C declaration. |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `cmethod` | `const char *` | Parameter of the source C declaration. |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setWTConv(wt := input_wt; cmethod := input_cmethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Parameter of the source C declaration. |
| `extension` | `const char *` | Parameter of the source C declaration. |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\setWTREEExtension(wt := input_wt; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `signal` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `wname` | `const char *` | Parameter of the source C declaration. |
| `method` | `const char *` | Parameter of the source C declaration. |
| `ext` | `const char *` | Parameter of the source C declaration. |
| `thresh` | `const char *` | Parameter of the source C declaration. |
| `level` | `const char *` | Parameter of the source C declaration. |
| `denoised` | `double *` | Parameter of the source C declaration. |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void swt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\swt(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |
| `inp` | `double *` | Parameter of the source C declaration. |

```c
double * swt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape:**

```lm2
math\transform\wavelib\swt2(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `signal` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |
| `wname` | `const char *` | Parameter of the source C declaration. |
| `method` | `const char *` | Parameter of the source C declaration. |
| `ext` | `const char *` | Parameter of the source C declaration. |
| `thresh` | `const char *` | Parameter of the source C declaration. |
| `level` | `const char *` | Parameter of the source C declaration. |
| `denoised` | `double *` | Parameter of the source C declaration. |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `wave_object` | Parameter of the source C declaration. |

```c
void wave_free ( wave_object object )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wave_free(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wname` | `const char *` | Parameter of the source C declaration. |

```c
wave_object wave_init ( const char * wname )
```

**Native result:** `wave_object`.

**Call shape:**

```lm2
math\transform\wavelib\wave_init(wname := input_wname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `wave_object` | Parameter of the source C declaration. |

```c
void wave_summary ( wave_object obj )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wave_summary(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `wpt_object` | Parameter of the source C declaration. |

```c
void wpt_free ( wpt_object object )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wpt_free(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Parameter of the source C declaration. |
| `siglength` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |

```c
wpt_object wpt_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wpt_object`.

**Call shape:**

```lm2
math\transform\wavelib\wpt_init(wave := input_wave; siglength := input_siglength; J := input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Parameter of the source C declaration. |

```c
void wpt_summary ( wpt_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wpt_summary(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |

```c
void wt2_free ( wt2_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wt2_free(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Parameter of the source C declaration. |
| `method` | `const char *` | Parameter of the source C declaration. |
| `rows` | `int` | Parameter of the source C declaration. |
| `cols` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Native result:** `wt2_object`.

**Call shape:**

```lm2
math\transform\wavelib\wt2_init(wave := input_wave; method := input_method; rows := input_rows; cols := input_cols; J := input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Parameter of the source C declaration. |

```c
void wt2_summary ( wt2_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wt2_summary(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `wt_object` | Parameter of the source C declaration. |

```c
void wt_free ( wt_object object )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wt_free(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Parameter of the source C declaration. |
| `method` | `const char *` | Parameter of the source C declaration. |
| `siglength` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Native result:** `wt_object`.

**Call shape:**

```lm2
math\transform\wavelib\wt_init(wave := input_wave; method := input_method; siglength := input_siglength; J := input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wt_object` | Parameter of the source C declaration. |

```c
void wt_summary ( wt_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wt_summary(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Parameter of the source C declaration. |
| `inp` | `const double *` | Parameter of the source C declaration. |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wtree(wt := input_wt; inp := input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `wtree_object` | Parameter of the source C declaration. |

```c
void wtree_free ( wtree_object object )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wtree_free(object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Parameter of the source C declaration. |
| `siglength` | `int` | Parameter of the source C declaration. |
| `J` | `int` | Parameter of the source C declaration. |

```c
wtree_object wtree_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wtree_object`.

**Call shape:**

```lm2
math\transform\wavelib\wtree_init(wave := input_wave; siglength := input_siglength; J := input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Parameter of the source C declaration. |

```c
void wtree_summary ( wtree_object wt )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\transform\wavelib\wtree_summary(wt := input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
