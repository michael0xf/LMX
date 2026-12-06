# numeric_extra:softfloat — method reference

Pinned source version: `3e (2018-01-20)`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_94277bf8aba65950"></a>
## `extF80M_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg3` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_add ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_add(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db92bdb30b64849a"></a>
## `extF80M_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg3` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_div ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_div(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c10f0333a91d9a1"></a>
## `extF80M_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_eq ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e22a675c48404dea"></a>
## `extF80M_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_eq_signaling ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53f0887eb8142be3"></a>
## `extF80M_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_isSignalingNaN ( const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4cb8d3c3b0a5f3cd"></a>
## `extF80M_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_le ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca16ee433bf305b2"></a>
## `extF80M_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_le_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a69c627293310b0b"></a>
## `extF80M_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_lt ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e24a37a703d0176"></a>
## `extF80M_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
bool extF80M_lt_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56152a505740c0f5"></a>
## `extF80M_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg3` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_mul ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_mul(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60d73e88105d0653"></a>
## `extF80M_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg3` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_rem ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_rem(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1002d6d4221d7474"></a>
## `extF80M_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |
| `arg4` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_roundToInt ( const extFloat80_t * , uint_fast8_t , bool , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e187ecc809b35af"></a>
## `extF80M_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_sqrt ( const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_sqrt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4e8658ddc100e61"></a>
## `extF80M_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg3` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void extF80M_sub ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_sub(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f856cf795768cc3"></a>
## `extF80M_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void extF80M_to_f128M ( const extFloat80_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fddd1b965fde99e8"></a>
## `extF80M_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
float16_t extF80M_to_f16 ( const extFloat80_t * )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f73e8cd9ef67150f"></a>
## `extF80M_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
float32_t extF80M_to_f32 ( const extFloat80_t * )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3a52bcc6461a1d6"></a>
## `extF80M_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |

```c
float64_t extF80M_to_f64 ( const extFloat80_t * )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f2b0b61dd1bb3d5"></a>
## `extF80M_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t extF80M_to_i32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_479160f805fe7565"></a>
## `extF80M_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t extF80M_to_i32_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3494e5a8f4002ac5"></a>
## `extF80M_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t extF80M_to_i64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fbbe1d1c470c333"></a>
## `extF80M_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t extF80M_to_i64_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc14c34e1eedc9d0"></a>
## `extF80M_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t extF80M_to_ui32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3bdf9cfce9935cb"></a>
## `extF80M_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t extF80M_to_ui32_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f610bb96bf8609d0"></a>
## `extF80M_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t extF80M_to_ui64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_951a27482d72f6be"></a>
## `extF80M_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const extFloat80_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t extF80M_to_ui64_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80M_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c57de8a60a96b38"></a>
## `extF80_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_add ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02c7fee9df80acbe"></a>
## `extF80_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_div ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_div(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4927f978f652b68d"></a>
## `extF80_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_eq ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2c93a4c8c3dc3b9"></a>
## `extF80_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_eq_signaling ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7f3d13c0dab62a7"></a>
## `extF80_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_isSignalingNaN ( extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fb942029a90981d"></a>
## `extF80_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_le ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bf2f94eeb71d1c3"></a>
## `extF80_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_le_quiet ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d67e2002221dfbe5"></a>
## `extF80_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_lt ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_938ef553ab52c13d"></a>
## `extF80_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
bool extF80_lt_quiet ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\extF80_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbdda61bdb64d6aa"></a>
## `extF80_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_mul ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_mul(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32b5b9b54c923e1c"></a>
## `extF80_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_rem ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_rem(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b12329295901522"></a>
## `extF80_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_roundToInt ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60b84e9cfac9b587"></a>
## `extF80_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_sqrt ( extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_sqrt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e45a72ced8c7af0f"></a>
## `extF80_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t` | Parameter of the source C declaration. |

```c
extFloat80_t extF80_sub ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_sub(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e3c8db0562c27d1"></a>
## `extF80_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
float128_t extF80_to_f128 ( extFloat80_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee6225fb6690d562"></a>
## `extF80_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
float16_t extF80_to_f16 ( extFloat80_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74c51d8a56a4db89"></a>
## `extF80_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
float32_t extF80_to_f32 ( extFloat80_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b34b4a89521e94b1"></a>
## `extF80_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |

```c
float64_t extF80_to_f64 ( extFloat80_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e49cbd5044ea73e"></a>
## `extF80_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t extF80_to_i32 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f9363ccebc9918d"></a>
## `extF80_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t extF80_to_i32_r_minMag ( extFloat80_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4af99881e5570623"></a>
## `extF80_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t extF80_to_i64 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55a2c4313a72ae71"></a>
## `extF80_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t extF80_to_i64_r_minMag ( extFloat80_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7be9f46360556049"></a>
## `extF80_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t extF80_to_ui32 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9dcfba27417bd69a"></a>
## `extF80_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t extF80_to_ui32_r_minMag ( extFloat80_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c42ca9c97b4b34e"></a>
## `extF80_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t extF80_to_ui64 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_444b15c67f4f881e"></a>
## `extF80_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t extF80_to_ui64_r_minMag ( extFloat80_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\extF80_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a5d22ceae5fac7e"></a>
## `f128M_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_add ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_add(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27187426189e1c3d"></a>
## `f128M_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_div ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_div(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_367e49654803618c"></a>
## `f128M_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_eq ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ffe5a187fec92f8"></a>
## `f128M_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_eq_signaling ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e30659d2e11738f"></a>
## `f128M_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_isSignalingNaN ( const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16e05efc015b3bbf"></a>
## `f128M_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_le ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_78b28f0b8494876f"></a>
## `f128M_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_le_quiet ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75a53630764a7267"></a>
## `f128M_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_lt ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1165404494c28f93"></a>
## `f128M_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |

```c
bool f128M_lt_quiet ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128M_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_388180e5480360b7"></a>
## `f128M_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_mul ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_mul(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64d66187fe2ef2b8"></a>
## `f128M_mulAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `const float128_t *` | Parameter of the source C declaration. |
| `arg4` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_mulAdd ( const float128_t * , const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_mulAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd5109b49ce58b90"></a>
## `f128M_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_rem ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_rem(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf3c9892d0592494"></a>
## `f128M_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |
| `arg4` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_roundToInt ( const float128_t * , uint_fast8_t , bool , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9458016fc81db43"></a>
## `f128M_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_sqrt ( const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_sqrt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e028c130dffa245"></a>
## `f128M_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `const float128_t *` | Parameter of the source C declaration. |
| `arg3` | `float128_t *` | Parameter of the source C declaration. |

```c
void f128M_sub ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_sub(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4dce6287b99599c"></a>
## `f128M_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void f128M_to_extF80M ( const float128_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe112ec86e2f1854"></a>
## `f128M_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |

```c
float16_t f128M_to_f16 ( const float128_t * )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63eb14305637199b"></a>
## `f128M_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |

```c
float32_t f128M_to_f32 ( const float128_t * )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_615a7a184f1fcd3c"></a>
## `f128M_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |

```c
float64_t f128M_to_f64 ( const float128_t * )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b40a4221f0c1f748"></a>
## `f128M_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f128M_to_i32 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56869a0fb2313354"></a>
## `f128M_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f128M_to_i32_r_minMag ( const float128_t * , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea172e43efc039f4"></a>
## `f128M_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f128M_to_i64 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eeadbaa9f5e38b21"></a>
## `f128M_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f128M_to_i64_r_minMag ( const float128_t * , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_114faffd429aa6bd"></a>
## `f128M_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f128M_to_ui32 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0de0a220ec2b84f8"></a>
## `f128M_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f128M_to_ui32_r_minMag ( const float128_t * , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9db65facb3c89e48"></a>
## `f128M_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f128M_to_ui64 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fda389957813416"></a>
## `f128M_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const float128_t *` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f128M_to_ui64_r_minMag ( const float128_t * , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128M_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e70e656bfc1fd2cc"></a>
## `f128_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_add ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1157ef3729ce03f4"></a>
## `f128_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_div ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_div(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21bab0c7a628db79"></a>
## `f128_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_eq ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4eae39389ab0bdc"></a>
## `f128_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_eq_signaling ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28cd63699e3b2710"></a>
## `f128_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_isSignalingNaN ( float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e03647c6046b8b6b"></a>
## `f128_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_le ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c034cf49c61de0ba"></a>
## `f128_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_le_quiet ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4a88891c2ff3da4"></a>
## `f128_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_lt ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f57d8d5e6c976a2"></a>
## `f128_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
bool f128_lt_quiet ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f128_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf405d39bea7a8d2"></a>
## `f128_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_mul ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_mul(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73c59907436a802e"></a>
## `f128_mulAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |
| `arg3` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_mulAdd ( float128_t , float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_mulAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38b5224be755b261"></a>
## `f128_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_rem ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_rem(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4b78dec8c708a76"></a>
## `f128_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
float128_t f128_roundToInt ( float128_t , uint_fast8_t , bool )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ff6f7af24468277"></a>
## `f128_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_sqrt ( float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_sqrt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49b20d79936d47eb"></a>
## `f128_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t` | Parameter of the source C declaration. |

```c
float128_t f128_sub ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_sub(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75099c018224a30c"></a>
## `f128_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
extFloat80_t f128_to_extF80 ( float128_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cba2a4a0bb6c817"></a>
## `f128_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
float16_t f128_to_f16 ( float128_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_538a348f4e11022f"></a>
## `f128_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
float32_t f128_to_f32 ( float128_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bca971257a2f4c7"></a>
## `f128_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |

```c
float64_t f128_to_f64 ( float128_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c26d786613038bba"></a>
## `f128_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f128_to_i32 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82c6dfae1e837a3b"></a>
## `f128_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f128_to_i32_r_minMag ( float128_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c51bbf6ac76cfb0d"></a>
## `f128_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f128_to_i64 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03015f5808cacba7"></a>
## `f128_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f128_to_i64_r_minMag ( float128_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be678feda884549a"></a>
## `f128_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f128_to_ui32 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff7fd6ecdfdfdff5"></a>
## `f128_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f128_to_ui32_r_minMag ( float128_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eeeabac9cea86602"></a>
## `f128_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f128_to_ui64 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_166b74eb3ea18aa4"></a>
## `f128_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f128_to_ui64_r_minMag ( float128_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f128_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5480714c999883ca"></a>
## `f16_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_add ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d3c905956ae4dcc"></a>
## `f16_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_div ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_div(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e5ece3dd9a6085b"></a>
## `f16_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_eq ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cedf6ac2fef4200"></a>
## `f16_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_eq_signaling ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eeb4e8e65c25d83e"></a>
## `f16_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_isSignalingNaN ( float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53f4e66b4d14c5ec"></a>
## `f16_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_le ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c38367ae37aafbb7"></a>
## `f16_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_le_quiet ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b33be2445b6e9bdc"></a>
## `f16_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_lt ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a47e8520825d2af"></a>
## `f16_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
bool f16_lt_quiet ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f16_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_840d3e110aae4c0b"></a>
## `f16_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_mul ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_mul(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_644e0c15c30540a4"></a>
## `f16_mulAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |
| `arg3` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_mulAdd ( float16_t , float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_mulAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_432477f7a1b7ed24"></a>
## `f16_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_rem ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_rem(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_febe3b1bfaf41f4f"></a>
## `f16_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
float16_t f16_roundToInt ( float16_t , uint_fast8_t , bool )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c9d879d129b7849"></a>
## `f16_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_sqrt ( float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_sqrt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eedc30f6086699d9"></a>
## `f16_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float16_t` | Parameter of the source C declaration. |

```c
float16_t f16_sub ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_sub(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfc4ff11c45061d1"></a>
## `f16_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
extFloat80_t f16_to_extF80 ( float16_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f7e94b216025de0"></a>
## `f16_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void f16_to_extF80M ( float16_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3aed9e2361e75396"></a>
## `f16_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
float128_t f16_to_f128 ( float16_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_addf765250d37a86"></a>
## `f16_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void f16_to_f128M ( float16_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37a8588cd062157d"></a>
## `f16_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
float32_t f16_to_f32 ( float16_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cf6d280930e7ffd"></a>
## `f16_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |

```c
float64_t f16_to_f64 ( float16_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e47e41f55af57379"></a>
## `f16_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f16_to_i32 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aafbfef62f72b831"></a>
## `f16_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f16_to_i32_r_minMag ( float16_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_652e1bb744d6692f"></a>
## `f16_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f16_to_i64 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eec5038a3ae861d2"></a>
## `f16_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f16_to_i64_r_minMag ( float16_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a798365d89d4c60"></a>
## `f16_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f16_to_ui32 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18fc02fb3415981c"></a>
## `f16_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f16_to_ui32_r_minMag ( float16_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_056677fc1f126126"></a>
## `f16_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f16_to_ui64 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a84325ff4a13c28"></a>
## `f16_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f16_to_ui64_r_minMag ( float16_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f16_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c243ee297004c7e"></a>
## `f32_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_add ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_906bc918952e7d7c"></a>
## `f32_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_div ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_div(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd52152f1afd7d6e"></a>
## `f32_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_eq ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0de97c8e36c23621"></a>
## `f32_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_eq_signaling ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85f75ff6579b686d"></a>
## `f32_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_isSignalingNaN ( float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f0c90ad9c95c5e7"></a>
## `f32_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_le ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b381e09c412785d5"></a>
## `f32_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_le_quiet ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_514e1c00bc14146b"></a>
## `f32_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_lt ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_afcb79a64d31dccf"></a>
## `f32_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
bool f32_lt_quiet ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f32_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6610eaaa4e6c7374"></a>
## `f32_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_mul ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_mul(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_134c0c119f596a27"></a>
## `f32_mulAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |
| `arg3` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_mulAdd ( float32_t , float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_mulAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38a8e6fe8acdfb48"></a>
## `f32_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_rem ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_rem(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4994121b4e3246b2"></a>
## `f32_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
float32_t f32_roundToInt ( float32_t , uint_fast8_t , bool )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da15f789be9e1d22"></a>
## `f32_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_sqrt ( float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_sqrt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59569f001979613b"></a>
## `f32_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float32_t` | Parameter of the source C declaration. |

```c
float32_t f32_sub ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_sub(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_849c49e7bb0fc719"></a>
## `f32_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
extFloat80_t f32_to_extF80 ( float32_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_66e23123cc04b97a"></a>
## `f32_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void f32_to_extF80M ( float32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e1627ba868a04fc"></a>
## `f32_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
float128_t f32_to_f128 ( float32_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89df8c77abc0ff83"></a>
## `f32_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void f32_to_f128M ( float32_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28aad585384401b0"></a>
## `f32_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
float16_t f32_to_f16 ( float32_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7db3420859b1d046"></a>
## `f32_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |

```c
float64_t f32_to_f64 ( float32_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b828faba2b87286"></a>
## `f32_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f32_to_i32 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63eb69b936060ee4"></a>
## `f32_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f32_to_i32_r_minMag ( float32_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ddb89d6aa8b44a28"></a>
## `f32_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f32_to_i64 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f52f440eb3a21f2"></a>
## `f32_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f32_to_i64_r_minMag ( float32_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2028477b5d6154df"></a>
## `f32_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f32_to_ui32 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98a289244468c645"></a>
## `f32_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f32_to_ui32_r_minMag ( float32_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8aa5f118dccb1ad"></a>
## `f32_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f32_to_ui64 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_236609e67e664ff8"></a>
## `f32_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f32_to_ui64_r_minMag ( float32_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f32_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6be15be8fda95332"></a>
## `f64_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_add ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_add(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4957181f28596f8"></a>
## `f64_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_div ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_div(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_313bcb4f4ad97903"></a>
## `f64_eq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_eq ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_eq(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74b0c44f609a993c"></a>
## `f64_eq_signaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_eq_signaling ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_eq_signaling(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e35b65da2f7a2ec"></a>
## `f64_isSignalingNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_isSignalingNaN ( float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_isSignalingNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f724c59f96d68642"></a>
## `f64_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_le ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_le(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7989ee3a62904c78"></a>
## `f64_le_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_le_quiet ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_le_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3fa1483a4dbf58de"></a>
## `f64_lt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_lt ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_lt(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e42d57607521465"></a>
## `f64_lt_quiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
bool f64_lt_quiet ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape:**

```lm2
number\float\softfloat\f64_lt_quiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9420b1b8c354b179"></a>
## `f64_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_mul ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_mul(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1e7aa96cf23a65d"></a>
## `f64_mulAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |
| `arg3` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_mulAdd ( float64_t , float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_mulAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8aa8e33ed3f113fd"></a>
## `f64_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_rem ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_rem(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4819eb8bf0337227"></a>
## `f64_roundToInt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
float64_t f64_roundToInt ( float64_t , uint_fast8_t , bool )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_roundToInt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f43747a304a4ec1f"></a>
## `f64_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_sqrt ( float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_sqrt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b5a96a2a6076c40"></a>
## `f64_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float64_t` | Parameter of the source C declaration. |

```c
float64_t f64_sub ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_sub(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38eafd6b6a8d08af"></a>
## `f64_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
extFloat80_t f64_to_extF80 ( float64_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aca2746ce08ddcac"></a>
## `f64_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void f64_to_extF80M ( float64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea491535809c2176"></a>
## `f64_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
float128_t f64_to_f128 ( float64_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3350cba54d40e24a"></a>
## `f64_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void f64_to_f128M ( float64_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_daba76c8b437021a"></a>
## `f64_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
float16_t f64_to_f16 ( float64_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2469eaac1af29340"></a>
## `f64_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |

```c
float32_t f64_to_f32 ( float64_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b39fc24050b99e8f"></a>
## `f64_to_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f64_to_i32 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_i32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c7ece6c702a4992"></a>
## `f64_to_i32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast32_t f64_to_i32_r_minMag ( float64_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_i32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54311251a136ed87"></a>
## `f64_to_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f64_to_i64 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_i64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0970eaa65dfa1645"></a>
## `f64_to_i64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
int_fast64_t f64_to_i64_r_minMag ( float64_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_i64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47df121659794e20"></a>
## `f64_to_ui32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f64_to_ui32 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_ui32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb35110b97238306"></a>
## `f64_to_ui32_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast32_t f64_to_ui32_r_minMag ( float64_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_ui32_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dff10b9188e7a36"></a>
## `f64_to_ui64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `uint_fast8_t` | Parameter of the source C declaration. |
| `arg3` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f64_to_ui64 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_ui64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a3ff5f38ab3dadf"></a>
## `f64_to_ui64_r_minMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | Parameter of the source C declaration. |
| `arg2` | `bool` | Parameter of the source C declaration. |

```c
uint_fast64_t f64_to_ui64_r_minMag ( float64_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape:**

```lm2
number\float\softfloat\f64_to_ui64_r_minMag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10b19992bd17699f"></a>
## `i32_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |

```c
extFloat80_t i32_to_extF80 ( int32_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fcb4719d2ce6005d"></a>
## `i32_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void i32_to_extF80M ( int32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5af0a93eec380674"></a>
## `i32_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |

```c
float128_t i32_to_f128 ( int32_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df25cf787b40def7"></a>
## `i32_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void i32_to_f128M ( int32_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22bda176c9691dbc"></a>
## `i32_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |

```c
float16_t i32_to_f16 ( int32_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ed3a4857704fb89"></a>
## `i32_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |

```c
float32_t i32_to_f32 ( int32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a08f820bca338b0"></a>
## `i32_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | Parameter of the source C declaration. |

```c
float64_t i32_to_f64 ( int32_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\i32_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f78e2183c87fc9ea"></a>
## `i64_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |

```c
extFloat80_t i64_to_extF80 ( int64_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5863428645b2266f"></a>
## `i64_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void i64_to_extF80M ( int64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c4d4013721787be"></a>
## `i64_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |

```c
float128_t i64_to_f128 ( int64_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42151f4d9d1e3575"></a>
## `i64_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void i64_to_f128M ( int64_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_032dcfbe10dfe46c"></a>
## `i64_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |

```c
float16_t i64_to_f16 ( int64_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_081060c4cf847de7"></a>
## `i64_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |

```c
float32_t i64_to_f32 ( int64_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a54e23e7563eaa6"></a>
## `i64_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | Parameter of the source C declaration. |

```c
float64_t i64_to_f64 ( int64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\i64_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c03e5dc42ae5b4e"></a>
## `softfloat_raiseFlags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint_fast8_t` | Parameter of the source C declaration. |

```c
void softfloat_raiseFlags ( uint_fast8_t )
```

---------------------------------------------------------------------------- | Raises the exceptions specified by `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\softfloat_raiseFlags(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat_raiseFlags.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L40) · [softfloat.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95)


<a id="method-capi_722ab3432edc31dc"></a>
## `ui32_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |

```c
extFloat80_t ui32_to_extF80 ( uint32_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_282ff5ae017532f1"></a>
## `ui32_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void ui32_to_extF80M ( uint32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2a4324e0d66d0a3"></a>
## `ui32_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |

```c
float128_t ui32_to_f128 ( uint32_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee11b7af19d433fd"></a>
## `ui32_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void ui32_to_f128M ( uint32_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bfbdb6e8f845964"></a>
## `ui32_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |

```c
float16_t ui32_to_f16 ( uint32_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99742a7a9cfc8820"></a>
## `ui32_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |

```c
float32_t ui32_to_f32 ( uint32_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52f05f046b9e3296"></a>
## `ui32_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |

```c
float64_t ui32_to_f64 ( uint32_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\ui32_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8bdc436e2c60340"></a>
## `ui64_to_extF80`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |

```c
extFloat80_t ui64_to_extF80 ( uint64_t )
```

**Native result:** `extFloat80_t`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_extF80(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f3df2b04b59a405"></a>
## `ui64_to_extF80M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |
| `arg2` | `extFloat80_t *` | Parameter of the source C declaration. |

```c
void ui64_to_extF80M ( uint64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_extF80M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e31075d1ac295b39"></a>
## `ui64_to_f128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |

```c
float128_t ui64_to_f128 ( uint64_t )
```

**Native result:** `float128_t`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_f128(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5e816686d88197b"></a>
## `ui64_to_f128M`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |
| `arg2` | `float128_t *` | Parameter of the source C declaration. |

```c
void ui64_to_f128M ( uint64_t , float128_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_f128M(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2eae39082113d72b"></a>
## `ui64_to_f16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |

```c
float16_t ui64_to_f16 ( uint64_t )
```

**Native result:** `float16_t`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_f16(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06912acde5b8bfcf"></a>
## `ui64_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |

```c
float32_t ui64_to_f32 ( uint64_t )
```

**Native result:** `float32_t`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_f32(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3257adc27c9c1541"></a>
## `ui64_to_f64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | Parameter of the source C declaration. |

```c
float64_t ui64_to_f64 ( uint64_t )
```

**Native result:** `float64_t`.

**Call shape:**

```lm2
number\float\softfloat\ui64_to_f64(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [softfloat.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
