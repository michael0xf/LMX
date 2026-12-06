# base:cephes — method reference

Pinned source version: `Netlib Cephes double suite (release 2.8-era sources; primary archives verified 2026-11-25)`. License: LicenseRef-Cephes-Netlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_d0f76abc823ccaa5"></a>
## `lmx_cephes_acos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_acos ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\acos(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35a9f3429093c77c"></a>
## `lmx_cephes_acosh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_acosh ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\acosh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4471672649e43562"></a>
## `lmx_cephes_airy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `ai` | `double *` | Parameter of the source C declaration. |
| `aip` | `double *` | Parameter of the source C declaration. |
| `bi` | `double *` | Parameter of the source C declaration. |
| `bip` | `double *` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_airy ( double x , double * ai , double * aip , double * bi , double * bip )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\airy(x := input_x; ai := input_ai; aip := input_aip; bi := input_bi; bip := input_bip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23f162730a07fe23"></a>
## `lmx_cephes_asin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_asin ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\asin(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4145cc15c4127cb7"></a>
## `lmx_cephes_asinh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xx` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_asinh ( double xx )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\asinh(xx := input_xx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a40fe436376db8ab"></a>
## `lmx_cephes_atan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_atan ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\atan(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24adec162d878b0d"></a>
## `lmx_cephes_atan2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `y` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_atan2 ( double y , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\atan2(y := input_y; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_978f960de1e59f21"></a>
## `lmx_cephes_atanh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_atanh ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\atanh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_944098d887a1b712"></a>
## `lmx_cephes_bdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_bdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\bdtr(k := input_k; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cade60fb8ada0294"></a>
## `lmx_cephes_bdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_bdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\bdtrc(k := input_k; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b89a6ce7ab3a785c"></a>
## `lmx_cephes_bdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_bdtri ( int k , int n , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\bdtri(k := input_k; n := input_n; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d4cb6851988156f"></a>
## `lmx_cephes_beta`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_beta ( double a , double b )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\beta(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97ca91320d4524d0"></a>
## `lmx_cephes_btdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_btdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\btdtr(a := input_a; b := input_b; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c97bb84f7b8a882e"></a>
## `lmx_cephes_cabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cabs ( lmx_cephes_complex * z )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cabs(z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b1dc55e36f737b4"></a>
## `lmx_cephes_cacos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cacos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cacos(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_039f19eaace562ba"></a>
## `lmx_cephes_cacosh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cacosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cacosh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1891ff982e551417"></a>
## `lmx_cephes_cadd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `b` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `c` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cadd ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cadd(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4023a9b571e4acf"></a>
## `lmx_cephes_casin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_casin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\casin(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8db993ade65f90c8"></a>
## `lmx_cephes_casinh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_casinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\casinh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_780145de0f7f77a2"></a>
## `lmx_cephes_catan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_catan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\catan(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d6ff6c332ef7299"></a>
## `lmx_cephes_catanh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_catanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\catanh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86d2aa733a3ead84"></a>
## `lmx_cephes_cbrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cbrt ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cbrt(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f23fa66d705619d"></a>
## `lmx_cephes_ccos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_ccos ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\ccos(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4edcf6aa4e1abbb"></a>
## `lmx_cephes_ccosh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_ccosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\ccosh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21d837b2e725e75e"></a>
## `lmx_cephes_ccot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_ccot ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\ccot(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_849cbfc54ee1a1ad"></a>
## `lmx_cephes_cdiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `b` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `c` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cdiv ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cdiv(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33f193c05b17ea37"></a>
## `lmx_cephes_ceil`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_ceil ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\ceil(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64ce623adcbb719c"></a>
## `lmx_cephes_cexp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cexp ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cexp(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_66074631b0733a60"></a>
## `lmx_cephes_chbevl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `array` | `double *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_chbevl ( double x , double * array , int n )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\chbevl(x := input_x; array := input_array; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b624741c193ecc4"></a>
## `lmx_cephes_chdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `df` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_chdtr ( double df , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\chdtr(df := input_df; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7bd4717bd33137aa"></a>
## `lmx_cephes_chdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `df` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_chdtrc ( double df , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\chdtrc(df := input_df; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_604d86165337f9ca"></a>
## `lmx_cephes_chdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `df` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_chdtri ( double df , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\chdtri(df := input_df; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bd2a7b9cb6cd14d"></a>
## `lmx_cephes_clog`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_clog ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\clog(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0d7f99d1ecf9620"></a>
## `lmx_cephes_cmov`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `b` | `void *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cmov ( void * a , void * b )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cmov(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a7215282768c204"></a>
## `lmx_cephes_cmul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `b` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `c` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cmul ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cmul(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38193f032414c977"></a>
## `lmx_cephes_cneg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cneg ( lmx_cephes_complex * a )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cneg(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_103ea02e017b27e8"></a>
## `lmx_cephes_cos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cos ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cos(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b1a44b875dcf302"></a>
## `lmx_cephes_cosdg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cosdg ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cosdg(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_762e6f1f1531a4a1"></a>
## `lmx_cephes_cosh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cosh ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cosh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_800edf20ab65f556"></a>
## `lmx_cephes_cosm1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cosm1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cosm1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20613088699937fa"></a>
## `lmx_cephes_cot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cot ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cot(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac1e6f999e920703"></a>
## `lmx_cephes_cotdg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_cotdg ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\cotdg(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cdb10261f5d1854"></a>
## `lmx_cephes_cpow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_cpow ( lmx_cephes_complex * a , lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\cpow(a := input_a; z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27e9f2e9c2935760"></a>
## `lmx_cephes_csin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_csin ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\csin(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87b33880182eb270"></a>
## `lmx_cephes_csinh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_csinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\csinh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa5883bd46bf232c"></a>
## `lmx_cephes_csqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_csqrt ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\csqrt(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_476aee6ffab92ca6"></a>
## `lmx_cephes_csub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `b` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `c` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_csub ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\csub(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0e696bf7526bb41"></a>
## `lmx_cephes_ctan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_ctan ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\ctan(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d851703cf6a9eb23"></a>
## `lmx_cephes_ctanh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `lmx_cephes_complex *` | Parameter of the source C declaration. |
| `w` | `lmx_cephes_complex *` | Parameter of the source C declaration. |

```c
extern void lmx_cephes_ctanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\cephes\ctanh(z := input_z; w := input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abc34594e0e81356"></a>
## `lmx_cephes_drand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double *` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_drand ( double * a )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\drand(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24f08cafb8396540"></a>
## `lmx_cephes_erf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_erf ( double x )
```

**Native result:** `double`.

**LMX example:**

```lm2
math\cephes\erf(0.0)
```

Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

**Call shape:**

```lm2
math\cephes\erf(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2244a9b566f386bc"></a>
## `lmx_cephes_erfc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_erfc ( double a )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\erfc(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a27dd670e4aa6a9"></a>
## `lmx_cephes_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_exp ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\exp(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97202826a3bde671"></a>
## `lmx_cephes_exp10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_exp10 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\exp10(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c88e9af4ff5e26f6"></a>
## `lmx_cephes_exp2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_exp2 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\exp2(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_967acf6696dc27a8"></a>
## `lmx_cephes_expm1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_expm1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\expm1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bbde0c5eb7d50c6"></a>
## `lmx_cephes_expx2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `sign` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_expx2 ( double x , int sign )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\expx2(x := input_x; sign := input_sign)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2603c5b1ed9f2fc2"></a>
## `lmx_cephes_fabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_fabs ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\fabs(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c453e31f54c0feda"></a>
## `lmx_cephes_fdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ia` | `int` | Parameter of the source C declaration. |
| `ib` | `int` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_fdtr ( int ia , int ib , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\fdtr(ia := input_ia; ib := input_ib; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_996fbef5919c8956"></a>
## `lmx_cephes_fdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ia` | `int` | Parameter of the source C declaration. |
| `ib` | `int` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_fdtrc ( int ia , int ib , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\fdtrc(ia := input_ia; ib := input_ib; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcae7805832092b5"></a>
## `lmx_cephes_fdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ia` | `int` | Parameter of the source C declaration. |
| `ib` | `int` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_fdtri ( int ia , int ib , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\fdtri(ia := input_ia; ib := input_ib; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4865d2fab3cdfd57"></a>
## `lmx_cephes_floor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_floor ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\floor(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fe0ddce9b8a55e6"></a>
## `lmx_cephes_frexp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `pw2` | `int *` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_frexp ( double x , int * pw2 )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\frexp(x := input_x; pw2 := input_pw2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6bf54a6c5d8fab87"></a>
## `lmx_cephes_gamma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_gamma ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\gamma(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41ebe945bc9f9968"></a>
## `lmx_cephes_gdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_gdtr ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\gdtr(a := input_a; b := input_b; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_566a23eb87d7595d"></a>
## `lmx_cephes_gdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_gdtrc ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\gdtrc(a := input_a; b := input_b; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c15fae9fbbe95bd2"></a>
## `lmx_cephes_hyp2f0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `err` | `double *` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_hyp2f0 ( double a , double b , double x , int type , double * err )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\hyp2f0(a := input_a; b := input_b; x := input_x; type := input_type; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50287f84c7eb321c"></a>
## `lmx_cephes_hyp2f1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_hyp2f1 ( double a , double b , double c , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\hyp2f1(a := input_a; b := input_b; c := input_c; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ab82dd99bb7d232"></a>
## `lmx_cephes_hyperg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_hyperg ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\hyperg(a := input_a; b := input_b; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20a89ab2d387434d"></a>
## `lmx_cephes_hypot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_hypot ( double x , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\hypot(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b69cf027ab912fc"></a>
## `lmx_cephes_i0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_i0 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\i0(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59ef14d2fa826279"></a>
## `lmx_cephes_i0e`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_i0e ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\i0e(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b394033154b56874"></a>
## `lmx_cephes_i1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_i1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\i1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f40f329e00ddff66"></a>
## `lmx_cephes_i1e`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_i1e ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\i1e(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed9f71827176b4eb"></a>
## `lmx_cephes_igam`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_igam ( double a , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\igam(a := input_a; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff5664c65ac90418"></a>
## `lmx_cephes_igamc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_igamc ( double a , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\igamc(a := input_a; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_30214e8682b4a6d1"></a>
## `lmx_cephes_igami`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `y0` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_igami ( double a , double y0 )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\igami(a := input_a; y0 := input_y0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be93f7badc87f7dd"></a>
## `lmx_cephes_incbet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `aa` | `double` | Parameter of the source C declaration. |
| `bb` | `double` | Parameter of the source C declaration. |
| `xx` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_incbet ( double aa , double bb , double xx )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\incbet(aa := input_aa; bb := input_bb; xx := input_xx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_58112c544d8114ce"></a>
## `lmx_cephes_incbi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `aa` | `double` | Parameter of the source C declaration. |
| `bb` | `double` | Parameter of the source C declaration. |
| `yy0` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_incbi ( double aa , double bb , double yy0 )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\incbi(aa := input_aa; bb := input_bb; yy0 := input_yy0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df723c3806466f09"></a>
## `lmx_cephes_isfinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_isfinite ( double x )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\isfinite(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb1d2f31c3d08586"></a>
## `lmx_cephes_isnan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_isnan ( double x )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\isnan(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c2d3f6dc47dd96f"></a>
## `lmx_cephes_iv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_iv ( double v , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\iv(v := input_v; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_616cc384f435c862"></a>
## `lmx_cephes_j0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_j0 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\j0(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fde57f70be327a65"></a>
## `lmx_cephes_j1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_j1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\j1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_017328047092df67"></a>
## `lmx_cephes_jn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_jn ( int n , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\jn(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fbe34eb57b8fec77"></a>
## `lmx_cephes_jv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_jv ( double n , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\jv(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a8f219dc59e0f23"></a>
## `lmx_cephes_k0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_k0 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\k0(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7783b2f99901ada6"></a>
## `lmx_cephes_k0e`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_k0e ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\k0e(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_082329147ff27dab"></a>
## `lmx_cephes_k1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_k1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\k1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe3606bfbf803200"></a>
## `lmx_cephes_k1e`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_k1e ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\k1e(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f8627eb51453e62"></a>
## `lmx_cephes_kn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nn` | `int` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_kn ( int nn , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\kn(nn := input_nn; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d0c572c6f8a0a5f"></a>
## `lmx_cephes_kolmogi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_kolmogi ( double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\kolmogi(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_352d21b2df962a7b"></a>
## `lmx_cephes_kolmogorov`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_kolmogorov ( double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\kolmogorov(y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9fb036b4deff8fa"></a>
## `lmx_cephes_lbeta`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_lbeta ( double a , double b )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\lbeta(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a478906bb005183"></a>
## `lmx_cephes_ldexp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `pw2` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_ldexp ( double x , int pw2 )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\ldexp(x := input_x; pw2 := input_pw2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80a79e8e9c782b07"></a>
## `lmx_cephes_lgam`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_lgam ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\lgam(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3a357fa97b30a34"></a>
## `lmx_cephes_log`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_log ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\log(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_edf5bff2e4c2e8d0"></a>
## `lmx_cephes_log10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_log10 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\log10(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac06760dd65e0edb"></a>
## `lmx_cephes_log1p`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_log1p ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\log1p(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e816e1b7f7cfe00"></a>
## `lmx_cephes_log2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_log2 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\log2(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a187df77e099022"></a>
## `lmx_cephes_mtherr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `char *` | Parameter of the source C declaration. |
| `code` | `int` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_mtherr ( char * name , int code )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\mtherr(name := input_name; code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea507ad91d925964"></a>
## `lmx_cephes_nbdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_nbdtr ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\nbdtr(k := input_k; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7807d590b7e6205e"></a>
## `lmx_cephes_nbdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_nbdtrc ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\nbdtrc(k := input_k; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b073c73baa3ee385"></a>
## `lmx_cephes_nbdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_nbdtri ( int k , int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\nbdtri(k := input_k; n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6c2d7ef91645c69"></a>
## `lmx_cephes_ndtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_ndtr ( double a )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\ndtr(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f95e398fdfa64a9a"></a>
## `lmx_cephes_ndtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `y0` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_ndtri ( double y0 )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\ndtri(y0 := input_y0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3887f01ee3306290"></a>
## `lmx_cephes_onef2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `err` | `double *` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_onef2 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\onef2(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a055bd6490b30c33"></a>
## `lmx_cephes_p1evl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `coef` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_p1evl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\p1evl(x := input_x; coef := input_coef; N := input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16fdb4ea79d2f459"></a>
## `lmx_cephes_pdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `m` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_pdtr ( int k , double m )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\pdtr(k := input_k; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_091c70c14424b659"></a>
## `lmx_cephes_pdtrc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `m` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_pdtrc ( int k , double m )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\pdtrc(k := input_k; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5ad1332305dd793"></a>
## `lmx_cephes_pdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_pdtri ( int k , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\pdtri(k := input_k; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36c7d9582c3b9667"></a>
## `lmx_cephes_polevl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `coef` | `double *` | Parameter of the source C declaration. |
| `N` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_polevl ( double x , double * coef , int N )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\polevl(x := input_x; coef := input_coef; N := input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6847b79377ea5d9"></a>
## `lmx_cephes_pow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_pow ( double x , double y )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\pow(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e15da4c096424a9"></a>
## `lmx_cephes_powi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `nn` | `int` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_powi ( double x , int nn )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\powi(x := input_x; nn := input_nn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c1524978f2145f9"></a>
## `lmx_cephes_psi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_psi ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\psi(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b34f901217b6203d"></a>
## `lmx_cephes_radian`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `d` | `double` | Parameter of the source C declaration. |
| `m` | `double` | Parameter of the source C declaration. |
| `s` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_radian ( double d , double m , double s )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\radian(d := input_d; m := input_m; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3290dcc3350c1ec6"></a>
## `lmx_cephes_round`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_round ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\round(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48b8519ef3f82eda"></a>
## `lmx_cephes_signbit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern int lmx_cephes_signbit ( double x )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\cephes\signbit(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_094c01a96c8b3ba0"></a>
## `lmx_cephes_sin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_sin ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\sin(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5fb67267e74e3fb"></a>
## `lmx_cephes_sindg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_sindg ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\sindg(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e158425d03ad201f"></a>
## `lmx_cephes_sinh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_sinh ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\sinh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a81ee6f87fe5c0a3"></a>
## `lmx_cephes_smirnov`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `e` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_smirnov ( int n , double e )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\smirnov(n := input_n; e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63f7fc0bed4fb38b"></a>
## `lmx_cephes_smirnovi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_smirnovi ( int n , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\smirnovi(n := input_n; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea061486af6a4996"></a>
## `lmx_cephes_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_sqrt ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\sqrt(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf6f05ddc57f5e64"></a>
## `lmx_cephes_stdtr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `t` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_stdtr ( int k , double t )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\stdtr(k := input_k; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e26c6f443f5d18d0"></a>
## `lmx_cephes_stdtri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `k` | `int` | Parameter of the source C declaration. |
| `p` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_stdtri ( int k , double p )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\stdtri(k := input_k; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6aa6da07e327a33"></a>
## `lmx_cephes_struve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_struve ( double v , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\struve(v := input_v; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ae68267f3453f3f"></a>
## `lmx_cephes_tan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_tan ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\tan(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7997c922227d0171"></a>
## `lmx_cephes_tandg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_tandg ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\tandg(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f7b99dcac384602"></a>
## `lmx_cephes_tanh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_tanh ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\tanh(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b682b2a0c3c3a97c"></a>
## `lmx_cephes_threef0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `err` | `double *` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_threef0 ( double a , double b , double c , double x , double * err )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\threef0(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85e7ada6e657044e"></a>
## `lmx_cephes_y0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_y0 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\y0(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_978dd0d6fe5fa5f7"></a>
## `lmx_cephes_y1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_y1 ( double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\y1(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8eb03180ce9191b"></a>
## `lmx_cephes_yn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_yn ( int n , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\yn(n := input_n; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c7bbe4f67ddc74f"></a>
## `lmx_cephes_yv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
extern double lmx_cephes_yv ( double v , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\cephes\yv(v := input_v; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_cephes.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
