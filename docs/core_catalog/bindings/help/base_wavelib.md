# base:wavelib — method reference

Pinned source version: `snapshot 2025-12-12`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |
| `L` | `int` | — |

**LMX result type:** `conv_object`.

```c
conv_object conv_init ( int N , int L )
```

**Native result:** `conv_object`.

**Call shape [`conv_init`](../math.lm2#L41391):**

```lm2
math\transform\wavelib\conv_init(input_N input_L)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: conv_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`cwt`](../math.lm2#L41444):**

```lm2
math\transform\wavelib\cwt(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cwt_object` | — |

```c
void cwt_free ( cwt_object object )
```

**Native result:** `void`.

**Call shape [`cwt_free`](../math.lm2#L41332):**

```lm2
math\transform\wavelib\cwt_free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `const_char_ptr` | — |
| `param` | `double` | — |
| `siglength` | `int` | — |
| `dt` | `double` | — |
| `J` | `int` | — |

**LMX result type:** `cwt_object`.

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Native result:** `cwt_object`.

**Call shape [`cwt_init`](../math.lm2#L41433):**

```lm2
math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |

```c
void cwt_summary ( cwt_object wt )
```

**Native result:** `void`.

**Call shape [`cwt_summary`](../math.lm2#L41340):**

```lm2
math\transform\wavelib\cwt_summary(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | — |
| `signal` | `@double` | — |
| `denoised` | `@double` | — |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Native result:** `void`.

**Call form `denoise`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `denoise_object` | — |

```c
void denoise_free ( denoise_object object )
```

**Native result:** `void`.

**Call form `denoise_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |

**LMX result type:** `denoise_object`.

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Native result:** `denoise_object`.

**Call form `denoise_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `@double` | — |
| `row` | `int` | — |
| `col` | `int` | — |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Native result:** `void`.

**Call shape [`dispWT2Coeffs`](../math.lm2#L41513):**

```lm2
math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dispWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`dwpt`](../math.lm2#L41609):**

```lm2
math\transform\wavelib\dwpt(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void dwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`dwt`](../math.lm2#L41768):**

```lm2
math\transform\wavelib\dwt(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

**LMX result type:** `@double`.

```c
double * dwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`dwt2`](../math.lm2#L41672):**

```lm2
math\transform\wavelib\dwt2(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |
| `sgn` | `int` | — |

**LMX result type:** `fft_object`.

```c
fft_object fft_init ( int N , int sgn )
```

hsfft.c

Created on: Apr 14, 2013
Author: Rafat Hussain

**Native result:** `fft_object`.

**Call shape [`fft_init`](../math.lm2#L41403):**

```lm2
math\transform\wavelib\fft_init(input_N input_sgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: fft_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |
| `sgn` | `int` | — |

**LMX result type:** `fft_real_object`.

```c
fft_real_object fft_real_init ( int N , int sgn )
```

real.c

Created on: Apr 20, 2013
Author: Rafat Hussain

**Native result:** `fft_real_object`.

**Call shape [`fft_real_init`](../math.lm2#L41415):**

```lm2
math\transform\wavelib\fft_real_init(input_N input_sgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: fft_real_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |

**LMX result type:** `int`.

```c
int getCWTScaleLength ( int N )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\transform\wavelib\getCWTScaleLength(8)
```

Source-grounded example from the component help. Expected result: 4. Execution: NOT_RUN.

**Call shape [`getCWTScaleLength`](../math.lm2#L41380):**

```lm2
math\transform\wavelib\getCWTScaleLength(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getCWTScaleLength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `X` | `int` | — |
| `Y` | `int` | — |
| `coeffs` | `@double` | — |
| `N` | `int` | — |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape [`getDWPTCoeffs`](../math.lm2#L41638):**

```lm2
math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWPTCoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `X` | `int` | — |

**LMX result type:** `int`.

```c
int getDWPTNodelength ( wpt_object wt , int X )
```

**Native result:** `int`.

**Call shape [`getDWPTNodelength`](../math.lm2#L41621):**

```lm2
math\transform\wavelib\getDWPTNodelength(input_wt input_X)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWPTNodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coeff` | `@double` | — |
| `length` | `@int` | — |
| `ctype` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `level` | `int` | — |
| `J` | `int` | — |
| `lpr` | `@double` | — |
| `hpr` | `@double` | — |
| `lf` | `int` | — |
| `siglength` | `int` | — |
| `reccoeff` | `@double` | — |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Native result:** `void`.

**Call form `getDWTRecCoeff`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

**LMX result type:** `@double`.

```c
double * getDWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getDWTmra`](../math.lm2#L41818):**

```lm2
math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

**LMX result type:** `@double`.

```c
double * getMODWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getMODWTmra`](../math.lm2#L41824):**

```lm2
math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getMODWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `wavecoeffs` | `@double` | — |

**LMX result type:** `@double`.

```c
double * getSWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getSWTmra`](../math.lm2#L41830):**

```lm2
math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getSWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wcoeffs` | `@double` | — |
| `level` | `int` | — |
| `type` | `@char` | — |
| `rows` | `@int` | — |
| `cols` | `@int` | — |

**LMX result type:** `@double`.

```c
double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )
```

**Native result:** `double *`.

**Call shape [`getWT2Coeffs`](../math.lm2#L41704):**

```lm2
math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | — |
| `X` | `int` | — |
| `Y` | `int` | — |
| `coeffs` | `@double` | — |
| `N` | `int` | — |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape [`getWTREECoeffs`](../math.lm2#L41881):**

```lm2
math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWTREECoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | — |
| `X` | `int` | — |

**LMX result type:** `int`.

```c
int getWTREENodelength ( wtree_object wt , int X )
```

**Native result:** `int`.

**Call shape [`getWTREENodelength`](../math.lm2#L41864):**

```lm2
math\transform\wavelib\getWTREENodelength(input_wt input_X)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWTREENodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |
| `cwtop` | `@double` | — |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Native result:** `void`.

**Call shape [`icwt`](../math.lm2#L41500):**

```lm2
math\transform\wavelib\icwt(input_wt input_cwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: icwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `dwtop` | `@double` | — |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`idwpt`](../math.lm2#L41649):**

```lm2
math\transform\wavelib\idwpt(input_wt input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `dwtop` | `@double` | — |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`idwt`](../math.lm2#L41791):**

```lm2
math\transform\wavelib\idwt(input_wt input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeff` | `@double` | — |
| `oup` | `@double` | — |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape [`idwt2`](../math.lm2#L41717):**

```lm2
math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `dwtop` | `@double` | — |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`imodwt`](../math.lm2#L41797):**

```lm2
math\transform\wavelib\imodwt(input_wt input_dwtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: imodwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeff` | `@double` | — |
| `oup` | `@double` | — |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape [`imodwt2`](../math.lm2#L41724):**

```lm2
math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: imodwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `swtop` | `@double` | — |

```c
void iswt ( wt_object wt , double * swtop )
```

**Native result:** `void`.

**Call shape [`iswt`](../math.lm2#L41807):**

```lm2
math\transform\wavelib\iswt(input_wt input_swtop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: iswt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `wavecoeffs` | `@double` | — |
| `oup` | `@double` | — |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Native result:** `void`.

**Call shape [`iswt2`](../math.lm2#L41736):**

```lm2
math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: iswt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@double` | — |
| `N` | `int` | — |

**LMX result type:** `double`.

```c
double mad ( double * x , int N )
```

**Native result:** `double`.

**Call form `mad`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void modwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`modwt`](../math.lm2#L41774):**

```lm2
math\transform\wavelib\modwt(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: modwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

**LMX result type:** `@double`.

```c
double * modwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`modwt2`](../math.lm2#L41678):**

```lm2
math\transform\wavelib\modwt2(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: modwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `cmethod` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Native result:** `void`.

**Call form `modwtshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |
| `pad` | `int` | — |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Native result:** `void`.

**Call shape [`setCWTPadding`](../math.lm2#L41489):**

```lm2
math\transform\wavelib\setCWTPadding(input_wt input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTPadding](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |
| `scale` | `const_double_ptr` | — |
| `J` | `int` | — |
| `s0` | `double` | — |
| `dj` | `double` | — |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Native result:** `void`.

**Call shape [`setCWTScaleVector`](../math.lm2#L41461):**

```lm2
math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTScaleVector](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | — |
| `s0` | `double` | — |
| `dj` | `double` | — |
| `type` | `const_char_ptr` | — |
| `power` | `int` | — |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Native result:** `void`.

**Call shape [`setCWTScales`](../math.lm2#L41478):**

```lm2
math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTScales](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `entropy` | `const_char_ptr` | — |
| `eparam` | `double` | — |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Native result:** `void`.

**Call shape [`setDWPTEntropy`](../math.lm2#L41598):**

```lm2
math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWPTEntropy](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWPTExtension`](../math.lm2#L41585):**

```lm2
math\transform\wavelib\setDWPTExtension(input_wt input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWPTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWT2Extension`](../math.lm2#L41660):**

```lm2
math\transform\wavelib\setDWT2Extension(input_wt input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWT2Extension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWTExtension`](../math.lm2#L41757):**

```lm2
math\transform\wavelib\setDWTExtension(input_wt input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | — |
| `dmethod` | `const_char_ptr` | — |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Native result:** `void`.

**Call form `setDenoiseMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Native result:** `void`.

**Call form `setDenoiseParameters`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Native result:** `void`.

**Call form `setDenoiseWTExtension`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | — |
| `wmethod` | `const_char_ptr` | — |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Native result:** `void`.

**Call form `setDenoiseWTMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `cmethod` | `const_char_ptr` | — |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Native result:** `void`.

**Call shape [`setWTConv`](../math.lm2#L41747):**

```lm2
math\transform\wavelib\setWTConv(input_wt input_cmethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setWTConv](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | — |
| `extension` | `const_char_ptr` | — |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setWTREEExtension`](../math.lm2#L41841):**

```lm2
math\transform\wavelib\setWTREEExtension(input_wt input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setWTREEExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `method` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form `sureshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void swt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`swt`](../math.lm2#L41780):**

```lm2
math\transform\wavelib\swt(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: swt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |
| `inp` | `@double` | — |

**LMX result type:** `@double`.

```c
double * swt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`swt2`](../math.lm2#L41684):**

```lm2
math\transform\wavelib\swt2(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: swt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | — |
| `N` | `int` | — |
| `J` | `int` | — |
| `wname` | `const_char_ptr` | — |
| `method` | `const_char_ptr` | — |
| `ext` | `const_char_ptr` | — |
| `thresh` | `const_char_ptr` | — |
| `level` | `const_char_ptr` | — |
| `denoised` | `@double` | — |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form `visushrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wave_object` | — |

```c
void wave_free ( wave_object object )
```

**Native result:** `void`.

**Call shape [`wave_free`](../math.lm2#L41908):**

```lm2
math\transform\wavelib\wave_free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wname` | `const_char_ptr` | — |

**LMX result type:** `wave_object`.

```c
wave_object wave_init ( const char * wname )
```

**Native result:** `wave_object`.

**Call shape [`wave_init`](../math.lm2#L41303):**

```lm2
math\transform\wavelib\wave_init(input_wname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `wave_object` | — |

```c
void wave_summary ( wave_object obj )
```

**Native result:** `void`.

**Call shape [`wave_summary`](../math.lm2#L41900):**

```lm2
math\transform\wavelib\wave_summary(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wpt_object` | — |

```c
void wpt_free ( wpt_object object )
```

**Native result:** `void`.

**Call shape [`wpt_free`](../math.lm2#L41927):**

```lm2
math\transform\wavelib\wpt_free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

**LMX result type:** `wpt_object`.

```c
wpt_object wpt_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wpt_object`.

**Call shape [`wpt_init`](../math.lm2#L41561):**

```lm2
math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | — |

```c
void wpt_summary ( wpt_object wt )
```

**Native result:** `void`.

**Call shape [`wpt_summary`](../math.lm2#L41935):**

```lm2
math\transform\wavelib\wpt_summary(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |

```c
void wt2_free ( wt2_object wt )
```

**Native result:** `void`.

**Call shape [`wt2_free`](../math.lm2#L41954):**

```lm2
math\transform\wavelib\wt2_free(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | — |
| `method` | `const_char_ptr` | — |
| `rows` | `int` | — |
| `cols` | `int` | — |
| `J` | `int` | — |

**LMX result type:** `wt2_object`.

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Native result:** `wt2_object`.

**Call shape [`wt2_init`](../math.lm2#L41547):**

```lm2
math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | — |

```c
void wt2_summary ( wt2_object wt )
```

**Native result:** `void`.

**Call shape [`wt2_summary`](../math.lm2#L41959):**

```lm2
math\transform\wavelib\wt2_summary(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wt_object` | — |

```c
void wt_free ( wt_object object )
```

**Native result:** `void`.

**Call shape [`wt_free`](../math.lm2#L41978):**

```lm2
math\transform\wavelib\wt_free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | — |
| `method` | `const_char_ptr` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

**LMX result type:** `wt_object`.

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Native result:** `wt_object`.

**Call shape [`wt_init`](../math.lm2#L41529):**

```lm2
math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | — |

```c
void wt_summary ( wt_object wt )
```

**Native result:** `void`.

**Call shape [`wt_summary`](../math.lm2#L41986):**

```lm2
math\transform\wavelib\wt_summary(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | — |
| `inp` | `const_double_ptr` | — |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`wtree`](../math.lm2#L41852):**

```lm2
math\transform\wavelib\wtree(input_wt input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wtree_object` | — |

```c
void wtree_free ( wtree_object object )
```

**Native result:** `void`.

**Call shape [`wtree_free`](../math.lm2#L42005):**

```lm2
math\transform\wavelib\wtree_free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | — |
| `siglength` | `int` | — |
| `J` | `int` | — |

**LMX result type:** `wtree_object`.

```c
wtree_object wtree_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wtree_object`.

**Call shape [`wtree_init`](../math.lm2#L41574):**

```lm2
math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | — |

```c
void wtree_summary ( wtree_object wt )
```

**Native result:** `void`.

**Call shape [`wtree_summary`](../math.lm2#L42013):**

```lm2
math\transform\wavelib\wtree_summary(input_wt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)
