# base:decnumber — method reference

Pinned source version: `3.68`. License: ICU License (ICU 1.8.1 and later).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e168a2c7676bcdcf"></a>
## `decContextClearStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decContext * decContextClearStatus ( decContext * , uint32_t )
```

decContext routines

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextClearStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L236) · [decContext.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L237)


<a id="method-capi_b25d302a4f4d2d32"></a>
## `decContextDefault`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |

```c
extern decContext * decContextDefault ( decContext * , int32_t )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextDefault(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L238)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5e2cb9251bf7022"></a>
## `decContextGetRounding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |

```c
extern enum rounding decContextGetRounding ( decContext * )
```

**Native result:** `enum rounding`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextGetRounding(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_674e4e21cf941e37"></a>
## `decContextGetStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |

```c
extern uint32_t decContextGetStatus ( decContext * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextGetStatus(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59fc33ed9502cdf6"></a>
## `decContextRestoreStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextRestoreStatus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_064ff5fc33edb5ac"></a>
## `decContextSaveStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint32_t decContextSaveStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSaveStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fe45db96b355dd1"></a>
## `decContextSetRounding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `enum rounding` | Parameter of the source C declaration. |

```c
extern decContext * decContextSetRounding ( decContext * , enum rounding )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSetRounding(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91c6a5d7ad010199"></a>
## `decContextSetStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decContext * decContextSetStatus ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSetStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5387950c4e0e44a"></a>
## `decContextSetStatusFromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern decContext * decContextSetStatusFromString ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSetStatusFromString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2bb62770d6c37c6"></a>
## `decContextSetStatusFromStringQuiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSetStatusFromStringQuiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a94f002b7163f6e"></a>
## `decContextSetStatusQuiet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextSetStatusQuiet(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c71bc50fc8d7dca2"></a>
## `decContextStatusToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decContext *` | Parameter of the source C declaration. |

```c
extern const char * decContextStatusToString ( const decContext * )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextStatusToString(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccd6f7c45cce979e"></a>
## `decContextTestEndian`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint8_t` | Parameter of the source C declaration. |

```c
extern int32_t decContextTestEndian ( uint8_t )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextTestEndian(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29b390a260c00729"></a>
## `decContextTestSavedStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextTestSavedStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe75137035c1e9cb"></a>
## `decContextTestStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint32_t decContextTestStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextTestStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f521121c6d065f1"></a>
## `decContextZeroStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decContext *` | Parameter of the source C declaration. |

```c
extern decContext * decContextZeroStatus ( decContext * )
```

**Native result:** `decContext *`.

**Call shape:**

```lm2
number\decimal\decnumber\decContextZeroStatus(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decContext.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_884790423f84e797"></a>
## `decDoubleAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )
```

Computational (result is a decDouble)

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L82) · [decDouble.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83)


<a id="method-capi_36a4f31cea9c97bd"></a>
## `decDoubleAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_357b00c9585bd4e7"></a>
## `decDoubleAnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2eca16938b6c5ecc"></a>
## `decDoubleCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )
```

Copies

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCanonical(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L120) · [decDouble.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L121)


<a id="method-capi_ac31d07fe619328e"></a>
## `decDoubleClass`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern enum decClass decDoubleClass ( const decDouble * )
```

Non-computational

**Native result:** `enum decClass`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleClass(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L127) · [decDouble.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L128)


<a id="method-capi_58a8fdece990688d"></a>
## `decDoubleClassString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern const char * decDoubleClassString ( const decDouble * )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleClassString(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e80856618a2dc53b"></a>
## `decDoubleCompare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

Comparisons

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L114) · [decDouble.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L115)


<a id="method-capi_e4a024fb58323a1a"></a>
## `decDoubleCompareSignal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df373fc79bf7b89b"></a>
## `decDoubleCompareTotal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43585de139fb4697"></a>
## `decDoubleCompareTotalMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62b186fcc3abcae4"></a>
## `decDoubleCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29bc7fb87f8142ad"></a>
## `decDoubleCopyAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7bf8ed02a46de527"></a>
## `decDoubleCopyNegate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0506323f97833766"></a>
## `decDoubleCopySign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d69e9d849e87b9c"></a>
## `decDoubleDigits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleDigits ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleDigits(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f4ddd7d78ce7947"></a>
## `decDoubleDivide`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5db588c0dbc6f3d9"></a>
## `decDoubleDivideInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12b474623e05e9f9"></a>
## `decDoubleFMA`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `const decDouble *` | Parameter of the source C declaration. |
| `arg5` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_524743201b16b06f"></a>
## `decDoubleFromBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg4` | `int32_t` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )
```

Utilities and conversions, extractors, etc.)

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L58) · [decDouble.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59)


<a id="method-capi_36cf41fa25818e0f"></a>
## `decDoubleFromInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af51c4a249ca3684"></a>
## `decDoubleFromPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26f5079771c4c267"></a>
## `decDoubleFromPackedChecked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d435912bf867284d"></a>
## `decDoubleFromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5119b9490698e524"></a>
## `decDoubleFromUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3616e30f80687432"></a>
## `decDoubleFromWider`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8cc4a09f027a89d9"></a>
## `decDoubleGetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e3e66e0357ed90f"></a>
## `decDoubleGetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleGetExponent ( const decDouble * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleGetExponent(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89b6ac35ada267f0"></a>
## `decDoubleInvert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a7f56397e24ee6d"></a>
## `decDoubleIsCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsCanonical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsCanonical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_398a2b6688534158"></a>
## `decDoubleIsFinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsFinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsFinite(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ca5b3ed73203a21"></a>
## `decDoubleIsInfinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsInfinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsInfinite(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cc161ad10837f8b"></a>
## `decDoubleIsInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsInteger ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsInteger(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12a28dbd936a32bc"></a>
## `decDoubleIsLogical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsLogical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsLogical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44a72f80968ce10c"></a>
## `decDoubleIsNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsNaN ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_daa6dc5e7999144d"></a>
## `decDoubleIsNegative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsNegative ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsNegative(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc33c931d917a987"></a>
## `decDoubleIsNormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsNormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsNormal(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a56cc3076209d46"></a>
## `decDoubleIsPositive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsPositive ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsPositive(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8eaa789ff815b49e"></a>
## `decDoubleIsSignaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsSignaling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsSignaling(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc4730646dcaa3da"></a>
## `decDoubleIsSignalling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsSignalling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsSignalling(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df97131449046316"></a>
## `decDoubleIsSigned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsSigned ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsSigned(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d1b531edc0266d5"></a>
## `decDoubleIsSubnormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsSubnormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsSubnormal(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7546796e9f90586a"></a>
## `decDoubleIsZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleIsZero ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleIsZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73e65a55969413d8"></a>
## `decDoubleLogB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ce065a21db61d3a"></a>
## `decDoubleMax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa1213c6f40e529e"></a>
## `decDoubleMaxMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10439ad64401696e"></a>
## `decDoubleMin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6b6bfe87e5664498"></a>
## `decDoubleMinMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6b96432816e3d0a"></a>
## `decDoubleMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a4ee95e031186d8"></a>
## `decDoubleMultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6824f6a902c4f1c3"></a>
## `decDoubleNextMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e0dd0d195ca26cc"></a>
## `decDoubleNextPlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9fbfde0fb537516"></a>
## `decDoubleNextToward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be3fc3537f6277f1"></a>
## `decDoubleOr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_738b98cc0c1c4be7"></a>
## `decDoublePlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoublePlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22f2977754e1214a"></a>
## `decDoubleQuantize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20fbfc867f74baea"></a>
## `decDoubleRadix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleRadix ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleRadix(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a934efc247633d3"></a>
## `decDoubleReduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_378253727df59869"></a>
## `decDoubleRemainder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e086ad74fbd2ba29"></a>
## `decDoubleRemainderNear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09d907b2cee53d4b"></a>
## `decDoubleRotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de9c8b8a5f57a236"></a>
## `decDoubleSameQuantum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleSameQuantum(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df6405f224787ee0"></a>
## `decDoubleScaleB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_021b94c1761dfde4"></a>
## `decDoubleSetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e40b02f1737c3cf6"></a>
## `decDoubleSetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf71b2fc203e3324"></a>
## `decDoubleShift`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_109c66eb999af4c4"></a>
## `decDoubleShow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern void decDoubleShow ( const decDouble * , const char * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleShow(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2a555bf957fcad1"></a>
## `decDoubleSubtract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_290e0a6c1e585755"></a>
## `decDoubleToBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a82adc9ec62aa01"></a>
## `decDoubleToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decDoubleToEngString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fb30dd9fa691868"></a>
## `decDoubleToInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cde5c427736c1c1b"></a>
## `decDoubleToInt32Exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfc16077f99843a7"></a>
## `decDoubleToIntegralExact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_233eabadce4a6f8e"></a>
## `decDoubleToIntegralValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |
| `arg4` | `enum rounding` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_61af29be22baee9a"></a>
## `decDoubleToPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e935c1108fb259f"></a>
## `decDoubleToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decDoubleToString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4240de2602d6544"></a>
## `decDoubleToUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c92702c116dc820c"></a>
## `decDoubleToUInt32Exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91b2d0614845c9f9"></a>
## `decDoubleToWider`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decDouble *` | Parameter of the source C declaration. |
| `arg2` | `decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleToWider(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f60a11ef1901a7d"></a>
## `decDoubleVersion`

### Arguments

No arguments.

```c
extern const char * decDoubleVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [decDouble.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_999abc65b468d894"></a>
## `decDoubleXor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `const decDouble *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c75196c69b78055a"></a>
## `decDoubleZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decDoubleZero ( decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decDoubleZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decDouble.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e79e3cdf0f5aa609"></a>
## `decNumberAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )
```

Operators and elementary functions

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L109) · [decNumber.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110)


<a id="method-capi_2e1fc3233e6498ba"></a>
## `decNumberAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

This just calls the routine shared with Subtract

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L758) · [decNumber.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111)


<a id="method-capi_2e6cb7f0575570e1"></a>
## `decNumberAnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_975d5892d3a7c2ba"></a>
## `decNumberClass`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |

```c
enum decClass decNumberClass ( const decNumber * , decContext * )
```

Utilities

**Native result:** `enum decClass`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberClass(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L150) · [decNumber.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L151)


<a id="method-capi_2bd038f274daf88e"></a>
## `decNumberClassToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `enum decClass` | Parameter of the source C declaration. |

```c
const char * decNumberClassToString ( enum decClass )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberClassToString(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48a8fb30259da612"></a>
## `decNumberCompare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcc5568685397e91"></a>
## `decNumberCompareSignal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d9d1561aa80c83d"></a>
## `decNumberCompareTotal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_295b071c8af3b68f"></a>
## `decNumberCompareTotalMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_567ad1de010d57de"></a>
## `decNumberCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCopy ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a86896751c0e88c"></a>
## `decNumberCopyAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b45f7cde7459643"></a>
## `decNumberCopyNegate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L155)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_240244022eaff9d4"></a>
## `decNumberCopySign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f48797d23663d75"></a>
## `decNumberDivide`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52429a8c0d43bf1f"></a>
## `decNumberDivideInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05d2a931888bce6a"></a>
## `decNumberExp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberExp(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a640bd3db377046c"></a>
## `decNumberFMA`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `const decNumber *` | Parameter of the source C declaration. |
| `arg5` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a11de71ff6110661"></a>
## `decNumberFromInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |

```c
decNumber * decNumberFromInt32 ( decNumber * , int32_t )
```

Conversions

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L98) · [decNumber.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99)


<a id="method-capi_cd925b4b9fb536c1"></a>
## `decNumberFromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberFromString ( decNumber * , const char * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_085f6cd256db992e"></a>
## `decNumberFromUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59ebd4d203e4d590"></a>
## `decNumberGetBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `uint8_t *` | Parameter of the source C declaration. |

```c
uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )
```

**Native result:** `uint8_t *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberGetBCD(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6326a713faa602d5"></a>
## `decNumberInvert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_406b3dd40005bc77"></a>
## `decNumberIsNormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |

```c
int32_t decNumberIsNormal ( const decNumber * , decContext * )
```

Functions for testing decNumbers (normality depends on context)

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberIsNormal(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L164) · [decNumber.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L165)


<a id="method-capi_64b5c74b6749fbcd"></a>
## `decNumberIsSubnormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |

```c
int32_t decNumberIsSubnormal ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberIsSubnormal(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L166)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60bfa78e4ccbcbfe"></a>
## `decNumberLn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberLn(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97204599a58ce902"></a>
## `decNumberLog10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberLog10(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35f30280f8353aee"></a>
## `decNumberLogB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99f1effb978a4964"></a>
## `decNumberMax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3d8c1a3fb1c5518"></a>
## `decNumberMaxMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_064f0f7cdf65754d"></a>
## `decNumberMin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6b36e0c0f89b2ffe"></a>
## `decNumberMinMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1df28337a7e007f"></a>
## `decNumberMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a8588dcde5585a0"></a>
## `decNumberMultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_082948a9eee0edb2"></a>
## `decNumberNextMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c1ee9b1ddce4b60e"></a>
## `decNumberNextPlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L158)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ba5712361e6082b"></a>
## `decNumberNextToward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54acd2e1c82beea8"></a>
## `decNumberNormalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )
```

Previously known as Normalize

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberNormalize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.c:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2301) · [decNumber.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L131)


<a id="method-capi_2bfb4210f117dca8"></a>
## `decNumberOr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f7849a6b5e5aafa"></a>
## `decNumberPlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22b499bf6aa46b1b"></a>
## `decNumberPower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberPower(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cbc4fecf54d0ce8"></a>
## `decNumberQuantize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15cb34d884e11f88"></a>
## `decNumberReduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a84f88b7919600b"></a>
## `decNumberRemainder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e94fca15ee372726"></a>
## `decNumberRemainderNear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_676b03d3dc53c651"></a>
## `decNumberRescale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberRescale(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc5de99d11fa0720"></a>
## `decNumberRotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e19b2e669755bdc0"></a>
## `decNumberSameQuantum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberSameQuantum(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3243e96508d10282"></a>
## `decNumberScaleB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7618bd67b05fd75a"></a>
## `decNumberSetBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |

```c
decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberSetBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_739abe9e8a50b74a"></a>
## `decNumberShift`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82e239f1c8b7471b"></a>
## `decNumberSquareRoot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberSquareRoot(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_174a33509817b343"></a>
## `decNumberSubtract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_808fa7a4ed45747b"></a>
## `decNumberToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decNumberToEngString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_950d09c9247538d6"></a>
## `decNumberToInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |

```c
int32_t decNumberToInt32 ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b2f0ce86c8ecfa2"></a>
## `decNumberToIntegralExact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7baff53195532044"></a>
## `decNumberToIntegralValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6d2118bf042bb2e"></a>
## `decNumberToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decNumberToString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b25980f4583e47c0"></a>
## `decNumberToUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decNumber *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |

```c
uint32_t decNumberToUInt32 ( const decNumber * , decContext * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberToUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b489eb12714725c3"></a>
## `decNumberTrim`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberTrim ( decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberTrim(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ce24317240c3f25"></a>
## `decNumberVersion`

### Arguments

No arguments.

```c
const char * decNumberVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [decNumber.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acf919a920a6d31c"></a>
## `decNumberXor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `const decNumber *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77e9bdf974669374"></a>
## `decNumberZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decNumberZero ( decNumber * )
```

Memset is not used as it is much slower in some environments.

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decNumberZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumber.c:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3585) · [decNumber.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162)


<a id="method-capi_695c0b8d0368871a"></a>
## `decPackedFromNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint8_t *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `int32_t *` | Parameter of the source C declaration. |
| `arg4` | `const decNumber *` | Parameter of the source C declaration. |

```c
uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )
```

Conversions

**Native result:** `uint8_t *`.

**Call shape:**

```lm2
number\decimal\decnumber\decPackedFromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decPacked.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L46) · [decPacked.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47)


<a id="method-capi_f60686a060749105"></a>
## `decPackedToNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const int32_t *` | Parameter of the source C declaration. |
| `arg4` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decPackedToNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decPacked.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5262ae8b8c671a1c"></a>
## `decQuadAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )
```

Computational (result is a decQuad)

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L104) · [decQuad.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105)


<a id="method-capi_379eb11a7e629a62"></a>
## `decQuadAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa5d03c11c12a315"></a>
## `decQuadAnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15e59e89f85bcd92"></a>
## `decQuadCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )
```

Copies

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCanonical(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L142) · [decQuad.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L143)


<a id="method-capi_7c6b18ee2f4851bf"></a>
## `decQuadClass`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern enum decClass decQuadClass ( const decQuad * )
```

Non-computational

**Native result:** `enum decClass`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadClass(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L149) · [decQuad.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L150)


<a id="method-capi_922396eebd770d02"></a>
## `decQuadClassString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern const char * decQuadClassString ( const decQuad * )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadClassString(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfa83fae26e60a31"></a>
## `decQuadCompare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

Comparisons

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L136) · [decQuad.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L137)


<a id="method-capi_6a6707d8706aa3ac"></a>
## `decQuadCompareSignal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53fcd9b15eaddb46"></a>
## `decQuadCompareTotal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5171d1b1856921dc"></a>
## `decQuadCompareTotalMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_311a1f9e2d2060e7"></a>
## `decQuadCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCopy ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43990465891fc55e"></a>
## `decQuadCopyAbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4d90fb21ebffe82"></a>
## `decQuadCopyNegate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15f94310d8d06b44"></a>
## `decQuadCopySign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1614b84cbfc18272"></a>
## `decQuadDigits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadDigits ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadDigits(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16bd22f7721edda2"></a>
## `decQuadDivide`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd0e1c78b59106cb"></a>
## `decQuadDivideInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c15c8f260089248b"></a>
## `decQuadFMA`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `const decQuad *` | Parameter of the source C declaration. |
| `arg5` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72816b36f55f256d"></a>
## `decQuadFromBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg4` | `int32_t` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )
```

Utilities and conversions, extractors, etc.)

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L82) · [decQuad.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83)


<a id="method-capi_d384c570acc8ebe3"></a>
## `decQuadFromInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc732c1322a4da4c"></a>
## `decQuadFromPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49daef7eacc123c6"></a>
## `decQuadFromPackedChecked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05207857cfaa479e"></a>
## `decQuadFromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1c7d2bb66cd75c5"></a>
## `decQuadFromUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6832a3cedc6ae7c0"></a>
## `decQuadGetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d485108e85aacfe"></a>
## `decQuadGetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern int32_t decQuadGetExponent ( const decQuad * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadGetExponent(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a57cd15b133a59f5"></a>
## `decQuadInvert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19c15d4329b203dc"></a>
## `decQuadIsCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsCanonical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsCanonical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b6a6db9be4c643b"></a>
## `decQuadIsFinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsFinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsFinite(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_374ed0348890e16a"></a>
## `decQuadIsInfinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsInfinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsInfinite(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b75e21bd76bca36"></a>
## `decQuadIsInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsInteger ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsInteger(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L155)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9aa9d19ac65da2bd"></a>
## `decQuadIsLogical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsLogical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsLogical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a5680cbcf8b3601"></a>
## `decQuadIsNaN`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsNaN ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsNaN(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L158)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0cd1e990ad4996c"></a>
## `decQuadIsNegative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsNegative ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsNegative(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_545ff471fdaa6145"></a>
## `decQuadIsNormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsNormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsNormal(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e619483da43eae93"></a>
## `decQuadIsPositive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsPositive ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsPositive(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f62b4e285bd603f"></a>
## `decQuadIsSignaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsSignaling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsSignaling(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L162)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2e8103fca5dfb4a"></a>
## `decQuadIsSignalling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsSignalling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsSignalling(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_478e792455e47f00"></a>
## `decQuadIsSigned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsSigned ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsSigned(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46b4d449801064a2"></a>
## `decQuadIsSubnormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsSubnormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsSubnormal(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_482b7ae5b6eb98b4"></a>
## `decQuadIsZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadIsZero ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadIsZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L166)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3fcdfeb0e19a5415"></a>
## `decQuadLogB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9f1bf633cf763ce"></a>
## `decQuadMax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f87f10d2dd7114db"></a>
## `decQuadMaxMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06fe49c682046e35"></a>
## `decQuadMin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4da224abc3359f56"></a>
## `decQuadMinMag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18fe58ef3ee48548"></a>
## `decQuadMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff474e1d2976eccc"></a>
## `decQuadMultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7f79c395216d5bf"></a>
## `decQuadNextMinus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4187075ba1cd819e"></a>
## `decQuadNextPlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6b2ff677e0805733"></a>
## `decQuadNextToward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c0bc4e5740f232e"></a>
## `decQuadOr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11128a84c094657f"></a>
## `decQuadPlus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a844711870e55c8d"></a>
## `decQuadQuantize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_588137a24a5c4945"></a>
## `decQuadRadix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadRadix ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadRadix(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L167)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_78bfe599f8e24bd5"></a>
## `decQuadReduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41aed78c9356a4bf"></a>
## `decQuadRemainder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38902307f5ef3adf"></a>
## `decQuadRemainderNear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37b0235df8bc1f0f"></a>
## `decQuadRotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cb9e2645af1a6b7"></a>
## `decQuadSameQuantum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadSameQuantum(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acf6f8a4e3440f72"></a>
## `decQuadScaleB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e873aac6e620efdd"></a>
## `decQuadSetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d4ee9961f2b3304"></a>
## `decQuadSetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae02991fab6799dc"></a>
## `decQuadShift`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33473a4a5ecaf158"></a>
## `decQuadShow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern void decQuadShow ( const decQuad * , const char * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadShow(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ce9940bce1ae040"></a>
## `decQuadSubtract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4aabec026564d22"></a>
## `decQuadToBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37dde2db560afc79"></a>
## `decQuadToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decQuadToEngString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b5dc7f8c8dc8a87"></a>
## `decQuadToInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac8274b712698ae7"></a>
## `decQuadToInt32Exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bba5e66210bf5b1c"></a>
## `decQuadToIntegralExact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a3af058ae375a9d"></a>
## `decQuadToIntegralValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |
| `arg4` | `enum rounding` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_575d78feb4daf59f"></a>
## `decQuadToPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_418ecba25574ac32"></a>
## `decQuadToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decQuadToString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82b8da62336bfa72"></a>
## `decQuadToUInt32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7a12e2de3a5afd1"></a>
## `decQuadToUInt32Exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decQuad *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `enum rounding` | Parameter of the source C declaration. |

```c
extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_711a0c6df7239916"></a>
## `decQuadVersion`

### Arguments

No arguments.

```c
extern const char * decQuadVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [decQuad.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_461056df52e78387"></a>
## `decQuadXor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |
| `arg2` | `const decQuad *` | Parameter of the source C declaration. |
| `arg3` | `const decQuad *` | Parameter of the source C declaration. |
| `arg4` | `decContext *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eff61ca56b0e4818"></a>
## `decQuadZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decQuad *` | Parameter of the source C declaration. |

```c
extern decQuad * decQuadZero ( decQuad * )
```

**Native result:** `decQuad *`.

**Call shape:**

```lm2
number\decimal\decnumber\decQuadZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decQuad.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39c38906bbbe35dd"></a>
## `decShowNum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const bcdnum *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern void decShowNum ( const bcdnum * , const char * )
```

Private generic (utility) routine

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\decnumber\decShowNum(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decNumberLocal.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L352) · [decNumberLocal.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354)


<a id="method-capi_cf976dca26a472ef"></a>
## `decSingleFromBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg4` | `int32_t` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )
```

Utilities (binary argument(s) or result, extractors, etc.)

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L56) · [decSingle.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57)


<a id="method-capi_2bcdf1cfccd7c656"></a>
## `decSingleFromPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_602b65b8b50cf3a9"></a>
## `decSingleFromPackedChecked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `int32_t` | Parameter of the source C declaration. |
| `arg3` | `const uint8_t *` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad0fd95341f5dd91"></a>
## `decSingleFromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03a60060eb3b26b2"></a>
## `decSingleFromWider`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `const decDouble *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f93ff981eb41c900"></a>
## `decSingleGetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8520f675cf5f8b55"></a>
## `decSingleGetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |

```c
extern int32_t decSingleGetExponent ( const decSingle * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleGetExponent(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_795af580c465a8b8"></a>
## `decSingleRadix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |

```c
extern uint32_t decSingleRadix ( const decSingle * )
```

Non-computational

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleRadix(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L76) · [decSingle.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L77)


<a id="method-capi_bc20bf1a11dcc32e"></a>
## `decSingleSetCoefficient`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `const uint8_t *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19b6ab2c1f7a875d"></a>
## `decSingleSetExponent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |
| `arg2` | `decContext *` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0eb08595f8565dbe"></a>
## `decSingleShow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern void decSingleShow ( const decSingle * , const char * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleShow(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0113dadab6370ce3"></a>
## `decSingleToBCD`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9559c02dfa211e84"></a>
## `decSingleToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decSingleToEngString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_079be26c5df97cb1"></a>
## `decSingleToPacked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `int32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2263f3ddd7255a59"></a>
## `decSingleToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
extern char * decSingleToString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a112334e94791ebc"></a>
## `decSingleToWider`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decSingle *` | Parameter of the source C declaration. |
| `arg2` | `decDouble *` | Parameter of the source C declaration. |

```c
extern decDouble * decSingleToWider ( const decSingle * , decDouble * )
```

**Native result:** `decDouble *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleToWider(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3220ab9fa421e28"></a>
## `decSingleVersion`

### Arguments

No arguments.

```c
extern const char * decSingleVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [decSingle.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db5a651b988da88e"></a>
## `decSingleZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decSingle *` | Parameter of the source C declaration. |

```c
extern decSingle * decSingleZero ( decSingle * )
```

**Native result:** `decSingle *`.

**Call shape:**

```lm2
number\decimal\decnumber\decSingleZero(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decSingle.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b334bb507d58e49"></a>
## `decimal128Canonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `const decimal128 *` | Parameter of the source C declaration. |

```c
decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )
```

**Native result:** `decimal128 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95431fe9de508da7"></a>
## `decimal128FromNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal128 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L72) · [decimal128.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73)


<a id="method-capi_c38a5d3b10539a7b"></a>
## `decimal128FromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal128 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L67) · [decimal128.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68)


<a id="method-capi_adc44cfb9b739ddd"></a>
## `decimal128IsCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal128 *` | Parameter of the source C declaration. |

```c
uint32_t decimal128IsCanonical ( const decimal128 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128IsCanonical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L77) · [decimal128.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L78)


<a id="method-capi_b9586f949d78839a"></a>
## `decimal128ToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal128ToEngString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91a0d1217b142049"></a>
## `decimal128ToNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2f2e264928b8e15"></a>
## `decimal128ToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal128 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal128ToString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal128ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal128.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_541414a139afa667"></a>
## `decimal32Canonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `const decimal32 *` | Parameter of the source C declaration. |

```c
decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )
```

**Native result:** `decimal32 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0efa4c72367f9cdb"></a>
## `decimal32FromNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal32 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L72) · [decimal32.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73)


<a id="method-capi_d5a7e94343a976f3"></a>
## `decimal32FromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal32 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L67) · [decimal32.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68)


<a id="method-capi_6a5b88abb3794986"></a>
## `decimal32IsCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal32 *` | Parameter of the source C declaration. |

```c
uint32_t decimal32IsCanonical ( const decimal32 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32IsCanonical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L77) · [decimal32.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L78)


<a id="method-capi_1a14a53fe85953cb"></a>
## `decimal32ToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal32ToEngString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8efa091a8ee2e453"></a>
## `decimal32ToNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2831c7d932e9b11"></a>
## `decimal32ToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal32 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal32ToString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal32ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal32.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f744584c0028e24c"></a>
## `decimal64Canonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `const decimal64 *` | Parameter of the source C declaration. |

```c
decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )
```

**Native result:** `decimal64 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4aafd1953b532f3b"></a>
## `decimal64FromNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `const decNumber *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal64 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L74) · [decimal64.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75)


<a id="method-capi_9dbe4699655c028c"></a>
## `decimal64FromString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `decContext *` | Parameter of the source C declaration. |

```c
decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal64 *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L69) · [decimal64.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70)


<a id="method-capi_9c772766a00cc46f"></a>
## `decimal64IsCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal64 *` | Parameter of the source C declaration. |

```c
uint32_t decimal64IsCanonical ( const decimal64 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64IsCanonical(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L79) · [decimal64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L80)


<a id="method-capi_bcceacd8f4e689f9"></a>
## `decimal64ToEngString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal64ToEngString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a15a16da9f5038a"></a>
## `decimal64ToNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `decNumber *` | Parameter of the source C declaration. |

```c
decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f18520962ce3fbbc"></a>
## `decimal64ToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const decimal64 *` | Parameter of the source C declaration. |
| `arg2` | `char *` | Parameter of the source C declaration. |

```c
char * decimal64ToString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\decnumber\decimal64ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decimal64.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
