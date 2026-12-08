# base:decnumber — method reference

Pinned source version: `3.68`. License: ICU License (ICU 1.8.1 and later).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e168a2c7676bcdcf"></a>
## `decContextClearStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to clear. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextClearStatus ( decContext * , uint32_t )
```

decContext routines

**Native result:** `decContext *`.

**Call shape [`decContextClearStatus`](../number.lm2#L4308):**

```lm2
number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-54)

Source: [decContext.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L236) · [decContext.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L237) · [decContext.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L54) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25d302a4f4d2d32"></a>
## `decContextDefault`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Destination arithmetic context initialized with the selected standard defaults. † |
| `arg2` | `int32_t` | Default context family: DEC_INIT_BASE or DEC_INIT_DECIMAL32, DEC_INIT_DECIMAL64, DEC_INIT_DECIMAL128. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextDefault ( decContext * , int32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextDefault`](../number.lm2#L4295):**

```lm2
number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72)

Source: [decContext.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L238) · [decContext.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L72) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5e2cb9251bf7022"></a>
## `decContextGetRounding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be queried |

**LMX result type:** `enum_rounding`.

```c
extern enum rounding decContextGetRounding ( decContext * )
```

**Native result:** `enum rounding`.

**Call shape [`decContextGetRounding`](../number.lm2#L6357):**

```lm2
number\decimal\decnumber\decContextGetRounding(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-137)

Source: [decContext.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239) · [decContext.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_674e4e21cf941e37"></a>
## `decContextGetStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be queried |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextGetStatus ( decContext * )
```

**Native result:** `uint32_t`.

**Call shape [`decContextGetStatus`](../number.lm2#L6366):**

```lm2
number\decimal\decnumber\decContextGetStatus(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-149)

Source: [decContext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240) · [decContext.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L144)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59fc33ed9502cdf6"></a>
## `decContextRestoreStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Saved condition bits supplying replacement values for the positions selected by mask. † |
| `arg3` | `uint32_t` | Bit mask selecting the decimal condition flags to replace from newstatus. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextRestoreStatus`](../number.lm2#L4351):**

```lm2
number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165)

Source: [decContext.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L241) · [decContext.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L165) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064ff5fc33edb5ac"></a>
## `decContextSaveStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to retain in the returned word. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextSaveStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextSaveStatus`](../number.lm2#L4331):**

```lm2
number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182)

Source: [decContext.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L242) · [decContext.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L182) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6fe45db96b355dd1"></a>
## `decContextSetRounding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `enum_rounding` | is the value which will replace the current mode |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetRounding ( decContext * , enum rounding )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetRounding`](../number.lm2#L4283):**

```lm2
number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-195)

Source: [decContext.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243) · [decContext.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L189) · [decContext.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L190)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91c6a5d7ad010199"></a>
## `decContextSetStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Decimal condition flags ORed into the context status; the nonquiet variant also raises enabled traps. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatus ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatus`](../number.lm2#L4314):**

```lm2
number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

Source: [decContext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244) · [decContext.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L211) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a5387950c4e0e44a"></a>
## `decContextSetStatusFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `const_char_ptr` | is a string exactly equal to one that might be returned by decContextStatusToString |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusFromString ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusFromString`](../number.lm2#L4265):**

```lm2
number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-230)

Source: [decContext.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245) · [decContext.c:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L219) · [decContext.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L220)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d2bb62770d6c37c6"></a>
## `decContextSetStatusFromStringQuiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `const_char_ptr` | is a string exactly equal to one that might be returned by decContextStatusToString |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusFromStringQuiet`](../number.lm2#L4271):**

```lm2
number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-281)

Source: [decContext.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246) · [decContext.c:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L270) · [decContext.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L271)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a94f002b7163f6e"></a>
## `decContextSetStatusQuiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Decimal condition flags ORed into the context status; the nonquiet variant also raises enabled traps. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusQuiet`](../number.lm2#L4320):**

```lm2
number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

Source: [decContext.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247) · [decContext.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L327) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c71bc50fc8d7dca2"></a>
## `decContextStatusToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decContext` | is a context with valid status field |

**LMX result type:** `const_char_ptr`.

```c
extern const char * decContextStatusToString ( const decContext * )
```

**Native result:** `const char *`.

**Call shape [`decContextStatusToString`](../number.lm2#L6037):**

```lm2
number\decimal\decnumber\decContextStatusToString(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-339)

Source: [decContext.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248) · [decContext.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L334)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ccd6f7c45cce979e"></a>
## `decContextTestEndian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint8_t` | Set to 1 to suppress the endianness-mismatch diagnostic; 0 allows it. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decContextTestEndian ( uint8_t )
```

**Native result:** `int32_t`.

**Call shape [`decContextTestEndian`](../number.lm2#L6434):**

```lm2
number\decimal\decnumber\decContextTestEndian(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

Source: [decContext.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249) · [decContext.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L377) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29b390a260c00729"></a>
## `decContextTestSavedStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Saved decimal condition word whose selected bits are tested. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to test in oldstatus. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextTestSavedStatus`](../number.lm2#L6424):**

```lm2
number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407)

Source: [decContext.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L250) · [decContext.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L407) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fe75137035c1e9cb"></a>
## `decContextTestStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to test. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextTestStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextTestStatus`](../number.lm2#L4337):**

```lm2
number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421)

Source: [decContext.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L251) · [decContext.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L421) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8f521121c6d065f1"></a>
## `decContextZeroStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextZeroStatus ( decContext * )
```

**Native result:** `decContext *`.

**Call shape [`decContextZeroStatus`](../number.lm2#L6348):**

```lm2
number\decimal\decnumber\decContextZeroStatus(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decContext.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-433)

Source: [decContext.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L252) · [decContext.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L428)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_884790423f84e797"></a>
## `decDoubleAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized df with sign 0 |
| `arg2` | `@const_decDouble` | is the decFloat to abs |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )
```

Computational (result is a decDouble)

**Native result:** `decDouble *`.

**Call shape [`decDoubleAbs`](../number.lm2#L4710):**

```lm2
number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

Source: [decDouble.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L82) · [decDouble.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83) · [decBasic.c:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1058) · [decDouble.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L69) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1059) · [decBasic.c:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1060)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36a4f31cea9c97bd"></a>
## `decDoubleAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the rounded sum of dfl and dfr. † |
| `arg2` | `@const_decDouble` | Left (dfl) or right (dfr) decimal addend. † |
| `arg3` | `@const_decDouble` | Left (dfl) or right (dfr) decimal addend. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleAdd`](../number.lm2#L4534):**

```lm2
number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

Source: [decDouble.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84) · [decBasic.c:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1102) · [decDouble.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L72) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_357b00c9585bd4e7"></a>
## `decDoubleAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of ANDing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleAnd`](../number.lm2#L4542):**

```lm2
number\decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

Source: [decDouble.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L85) · [decBasic.c:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1573) · [decDouble.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L73) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1574) · [decBasic.c:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1575) · [decBasic.c:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2eca16938b6c5ecc"></a>
## `decDoubleCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized df |
| `arg2` | `@const_decDouble` | is the decFloat to copy and make canonical |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )
```

Copies

**Native result:** `decDouble *`.

**Call shape [`decDoubleCanonical`](../number.lm2#L4454):**

```lm2
number\decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

Source: [decDouble.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L120) · [decDouble.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L121) · [decBasic.c:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1605) · [decDouble.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L107) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac31d07fe619328e"></a>
## `decDoubleClass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat to test |

**LMX result type:** `enum_decClass`.

```c
extern enum decClass decDoubleClass ( const decDouble * )
```

Non-computational

**Native result:** `enum decClass`.

**Call shape [`decDoubleClass`](../number.lm2#L6068):**

```lm2
number\decimal\decnumber\decDoubleClass(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

Source: [decDouble.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L127) · [decDouble.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L128) · [decBasic.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1618) · [decDouble.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L114) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_58a8fdece990688d"></a>
## `decDoubleClassString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat to test |

**LMX result type:** `const_char_ptr`.

```c
extern const char * decDoubleClassString ( const decDouble * )
```

**Native result:** `const char *`.

**Call shape [`decDoubleClassString`](../number.lm2#L6058):**

```lm2
number\decimal\decnumber\decDoubleClassString(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

Source: [decDouble.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129) · [decBasic.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1650) · [decDouble.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L117) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e80856618a2dc53b"></a>
## `decDoubleCompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

Comparisons

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompare`](../number.lm2#L4551):**

```lm2
number\decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

Source: [decDouble.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L114) · [decDouble.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L115) · [decBasic.c:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1671) · [decDouble.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L101) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1672) · [decBasic.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1673) · [decBasic.c:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1674)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e4a024fb58323a1a"></a>
## `decDoubleCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareSignal`](../number.lm2#L4559):**

```lm2
number\decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

Source: [decDouble.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L116) · [decBasic.c:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1695) · [decDouble.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L104) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1696) · [decBasic.c:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1697) · [decBasic.c:1698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1698)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df373fc79bf7b89b"></a>
## `decDoubleCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareTotal`](../number.lm2#L4486):**

```lm2
number\decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

Source: [decDouble.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L117) · [decBasic.c:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1722) · [decDouble.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L105) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1723) · [decBasic.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43585de139fb4697"></a>
## `decDoubleCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing abs(dfl) and abs(dfr) |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareTotalMag`](../number.lm2#L4493):**

```lm2
number\decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

Source: [decDouble.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L118) · [decBasic.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1788) · [decDouble.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L106) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1789) · [decBasic.c:1790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1790)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_62b186fcc3abcae4"></a>
## `decDoubleCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl |
| `arg2` | `@const_decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopy`](../number.lm2#L4460):**

```lm2
number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

Source: [decDouble.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L122) · [decBasic.c:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1811) · [decDouble.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L110) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1812)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29bc7fb87f8142ad"></a>
## `decDoubleCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl with sign bit 0 |
| `arg2` | `@const_decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopyAbs`](../number.lm2#L4466):**

```lm2
number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

Source: [decDouble.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L123) · [decBasic.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1825) · [decDouble.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L111) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1826)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7bf8ed02a46de527"></a>
## `decDoubleCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl with sign bit inverted |
| `arg2` | `@const_decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopyNegate`](../number.lm2#L4472):**

```lm2
number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

Source: [decDouble.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L124) · [decBasic.c:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1840) · [decDouble.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L112) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1841)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0506323f97833766"></a>
## `decDoubleCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of copying dfl with the sign of dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopySign`](../number.lm2#L4500):**

```lm2
number\decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

Source: [decDouble.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L125) · [decBasic.c:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1855) · [decDouble.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L113) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1856) · [decBasic.c:1857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1857)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d69e9d849e87b9c"></a>
## `decDoubleDigits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal value whose coefficient digit count is returned. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleDigits ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleDigits`](../number.lm2#L6086):**

```lm2
number\decimal\decnumber\decDoubleDigits(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

Source: [decDouble.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L130) · [decBasic.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1891)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f4ddd7d78ce7947"></a>
## `decDoubleDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of dividing dfl by dfr: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleDivide`](../number.lm2#L4567):**

```lm2
number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

Source: [decDouble.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86) · [decBasic.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1955) · [decDouble.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L74) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1956) · [decBasic.c:1957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1957) · [decBasic.c:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5db588c0dbc6f3d9"></a>
## `decDoubleDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of dividing dfl by dfr: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleDivideInteger`](../number.lm2#L4575):**

```lm2
number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

Source: [decDouble.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87) · [decBasic.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1972) · [decDouble.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L75) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1973) · [decBasic.c:1974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1974) · [decBasic.c:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1975)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12b474623e05e9f9"></a>
## `decDoubleFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of (dfl*dfr)+dff with a single rounding |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@const_decDouble` | is the final decFloat (fhs) |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFMA`](../number.lm2#L4518):**

```lm2
number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

Source: [decDouble.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88) · [decBasic.c:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1988) · [decDouble.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L76) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1989) · [decBasic.c:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1990) · [decBasic.c:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1991) · [decBasic.c:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1992)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_524743201b16b06f"></a>
## `decDoubleFromBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )
```

Utilities and conversions, extractors, etc.)

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromBCD`](../number.lm2#L4441):**

```lm2
number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decDouble.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L58) · [decDouble.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59) · [decCommon.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L565) · [decDouble.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L45) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L566) · [decCommon.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L568) · [decCommon.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36cf41fa25818e0f"></a>
## `decDoubleFromInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromInt32`](../number.lm2#L4393):**

```lm2
number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

Source: [decDouble.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60) · [decBasic.c:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2274) · [decDouble.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L48) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_af51c4a249ca3684"></a>
## `decDoubleFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromPacked`](../number.lm2#L4411):**

```lm2
number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decDouble.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651) · [decDouble.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L49) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L652) · [decCommon.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_26f5079771c4c267"></a>
## `decDoubleFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromPackedChecked`](../number.lm2#L4421):**

```lm2
number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decDouble.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693) · [decDouble.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L50) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L694) · [decCommon.c:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d435912bf867284d"></a>
## `decDoubleFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const_char_ptr` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromString`](../number.lm2#L4366):**

```lm2
number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decDouble.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757) · [decDouble.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L51) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L759) · [decCommon.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5119b9490698e524"></a>
## `decDoubleFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromUInt32`](../number.lm2#L4822):**

```lm2
number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

Source: [decDouble.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64) · [decBasic.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2309) · [decDouble.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L52) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3616e30f80687432"></a>
## `decDoubleFromWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@const_decQuad` | is the decFloatWider format number which will be narrowed |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromWider`](../number.lm2#L4796):**

```lm2
number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

Source: [decDouble.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65) · [decCommon.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1007) · [decDouble.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L53) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1009) · [decCommon.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1010)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8cc4a09f027a89d9"></a>
## `decDoubleGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleGetCoefficient`](../number.lm2#L3896):**

```lm2
number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decDouble.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047) · [decDouble.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L54) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e3e66e0357ed90f"></a>
## `decDoubleGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleGetExponent ( const decDouble * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleGetExponent`](../number.lm2#L6077):**

```lm2
number\decimal\decnumber\decDoubleGetExponent(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decDouble.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070) · [decDouble.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L55) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_89b6ac35ada267f0"></a>
## `decDoubleInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of INVERTing df |
| `arg2` | `@const_decDouble` | is the decFloat to invert |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleInvert`](../number.lm2#L4717):**

```lm2
number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

Source: [decDouble.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89) · [decBasic.c:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2331) · [decDouble.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L77) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2332) · [decBasic.c:2333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4a7f56397e24ee6d"></a>
## `decDoubleIsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for canonical encoding. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsCanonical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsCanonical`](../number.lm2#L6091):**

```lm2
number\decimal\decnumber\decDoubleIsCanonical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

Source: [decDouble.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L131) · [decBasic.c:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2367) · [decDouble.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L119) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_398a2b6688534158"></a>
## `decDoubleIsFinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for finiteness. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsFinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsFinite`](../number.lm2#L6096):**

```lm2
number\decimal\decnumber\decDoubleIsFinite(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

Source: [decDouble.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L132) · [decBasic.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2409) · [decDouble.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L120) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ca5b3ed73203a21"></a>
## `decDoubleIsInfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for infinity. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsInfinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsInfinite`](../number.lm2#L6101):**

```lm2
number\decimal\decnumber\decDoubleIsInfinite(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

Source: [decDouble.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L133) · [decBasic.c:2412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2412) · [decDouble.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L121) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5cc161ad10837f8b"></a>
## `decDoubleIsInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for integral numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsInteger ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsInteger`](../number.lm2#L6106):**

```lm2
number\decimal\decnumber\decDoubleIsInteger(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

Source: [decDouble.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L134) · [decBasic.c:2415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2415) · [decDouble.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L122) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12a28dbd936a32bc"></a>
## `decDoubleIsLogical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for nonnegative exponent-zero value containing only coefficient digits 0 and 1. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsLogical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsLogical`](../number.lm2#L6111):**

```lm2
number\decimal\decnumber\decDoubleIsLogical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

Source: [decDouble.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L135) · [decBasic.c:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2418) · [decDouble.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L123) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_44a72f80968ce10c"></a>
## `decDoubleIsNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNaN ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNaN`](../number.lm2#L6116):**

```lm2
number\decimal\decnumber\decDoubleIsNaN(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

Source: [decDouble.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L136) · [decBasic.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2421) · [decDouble.c:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L124) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_daa6dc5e7999144d"></a>
## `decDoubleIsNegative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for negative numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNegative ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNegative`](../number.lm2#L6121):**

```lm2
number\decimal\decnumber\decDoubleIsNegative(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

Source: [decDouble.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L137) · [decBasic.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2424) · [decDouble.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L125) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc33c931d917a987"></a>
## `decDoubleIsNormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for normal finite classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNormal`](../number.lm2#L6126):**

```lm2
number\decimal\decnumber\decDoubleIsNormal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

Source: [decDouble.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L138) · [decBasic.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2427) · [decDouble.c:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L126) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a56cc3076209d46"></a>
## `decDoubleIsPositive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for positive numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsPositive ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsPositive`](../number.lm2#L6131):**

```lm2
number\decimal\decnumber\decDoubleIsPositive(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

Source: [decDouble.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L139) · [decBasic.c:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2436) · [decDouble.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L127) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8eaa789ff815b49e"></a>
## `decDoubleIsSignaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignaling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSignaling`](../number.lm2#L6136):**

```lm2
number\decimal\decnumber\decDoubleIsSignaling(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

Source: [decDouble.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L140) · [decBasic.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2439) · [decDouble.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L128) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc4730646dcaa3da"></a>
## `decDoubleIsSignalling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignalling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSignalling`](../number.lm2#L6141):**

```lm2
number\decimal\decnumber\decDoubleIsSignalling(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

Source: [decDouble.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L141) · [decBasic.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2442) · [decDouble.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L129) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df97131449046316"></a>
## `decDoubleIsSigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for set sign bit, including signed zero or NaN. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSigned ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSigned`](../number.lm2#L6146):**

```lm2
number\decimal\decnumber\decDoubleIsSigned(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

Source: [decDouble.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L142) · [decBasic.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2445) · [decDouble.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L130) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d1b531edc0266d5"></a>
## `decDoubleIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for subnormal classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSubnormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSubnormal`](../number.lm2#L6151):**

```lm2
number\decimal\decnumber\decDoubleIsSubnormal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

Source: [decDouble.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L143) · [decBasic.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2448) · [decDouble.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L131) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7546796e9f90586a"></a>
## `decDoubleIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand tested for zero numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsZero ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsZero`](../number.lm2#L6156):**

```lm2
number\decimal\decnumber\decDoubleIsZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

Source: [decDouble.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L144) · [decBasic.c:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2456) · [decDouble.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L132) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_73e65a55969413d8"></a>
## `decDoubleLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the adjusted exponent as an integer, or a NaN etc. |
| `arg2` | `@const_decDouble` | is the decFloat to be examined |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleLogB`](../number.lm2#L4724):**

```lm2
number\decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

Source: [decDouble.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L90) · [decBasic.c:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2463) · [decDouble.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L78) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2464) · [decBasic.c:2465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2465)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2ce065a21db61d3a"></a>
## `decDoubleMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMax`](../number.lm2#L4583):**

```lm2
number\decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

Source: [decDouble.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L91) · [decBasic.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2511) · [decDouble.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L79) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2512) · [decBasic.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2513) · [decBasic.c:2514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2514)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa1213c6f40e529e"></a>
## `decDoubleMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMaxMag`](../number.lm2#L4591):**

```lm2
number\decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

Source: [decDouble.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L92) · [decBasic.c:2543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2543) · [decDouble.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L80) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2544) · [decBasic.c:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2545) · [decBasic.c:2546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2546)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_10439ad64401696e"></a>
## `decDoubleMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMin`](../number.lm2#L4599):**

```lm2
number\decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

Source: [decDouble.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L93) · [decBasic.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2570) · [decDouble.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L81) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2571) · [decBasic.c:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2572) · [decBasic.c:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b6bfe87e5664498"></a>
## `decDoubleMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMinMag`](../number.lm2#L4607):**

```lm2
number\decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

Source: [decDouble.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L94) · [decBasic.c:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2602) · [decDouble.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L82) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2603) · [decBasic.c:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2604) · [decBasic.c:2605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2605)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b6b96432816e3d0a"></a>
## `decDoubleMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized 0-df |
| `arg2` | `@const_decDouble` | is the decFloat to minus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMinus`](../number.lm2#L4731):**

```lm2
number\decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

Source: [decDouble.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L95) · [decBasic.c:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2629) · [decDouble.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L83) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2630) · [decBasic.c:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2631)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a4ee95e031186d8"></a>
## `decDoubleMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of multiplying dfl and dfr: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMultiply`](../number.lm2#L4615):**

```lm2
number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

Source: [decDouble.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96) · [decBasic.c:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2652) · [decDouble.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L84) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2653) · [decBasic.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2654) · [decBasic.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2655)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6824f6a902c4f1c3"></a>
## `decDoubleNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next lesser decFloat |
| `arg2` | `@const_decDouble` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextMinus`](../number.lm2#L4738):**

```lm2
number\decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

Source: [decDouble.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L97) · [decBasic.c:2684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2684) · [decDouble.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L85) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2685) · [decBasic.c:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2686)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1e0dd0d195ca26cc"></a>
## `decDoubleNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next larger decFloat |
| `arg2` | `@const_decDouble` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextPlus`](../number.lm2#L4745):**

```lm2
number\decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

Source: [decDouble.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L98) · [decBasic.c:2727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2727) · [decDouble.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L86) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2728) · [decBasic.c:2729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2729)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9fbfde0fb537516"></a>
## `decDoubleNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next decFloat |
| `arg2` | `@const_decDouble` | is the decFloat to start with |
| `arg3` | `@const_decDouble` | is the decFloat to move toward |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextToward`](../number.lm2#L4623):**

```lm2
number\decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

Source: [decDouble.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L99) · [decBasic.c:2771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2771) · [decDouble.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L87) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2772) · [decBasic.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2773) · [decBasic.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2774)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_be3fc3537f6277f1"></a>
## `decDoubleOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of ORing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleOr`](../number.lm2#L4631):**

```lm2
number\decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

Source: [decDouble.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L100) · [decBasic.c:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2836) · [decDouble.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L88) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2837) · [decBasic.c:2838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2838) · [decBasic.c:2839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_738b98cc0c1c4be7"></a>
## `decDoublePlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized 0+df |
| `arg2` | `@const_decDouble` | is the decFloat to plus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoublePlus`](../number.lm2#L4752):**

```lm2
number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

Source: [decDouble.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101) · [decBasic.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2868) · [decDouble.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L89) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2869) · [decBasic.c:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2870)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22f2977754e1214a"></a>
## `decDoubleQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of quantizing dfl to match dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs), which sets the exponent |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleQuantize`](../number.lm2#L4639):**

```lm2
number\decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

Source: [decDouble.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L102) · [decBasic.c:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2890) · [decDouble.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L90) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2891) · [decBasic.c:2892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2892) · [decBasic.c:2893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2893)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_20fbfc867f74baea"></a>
## `decDoubleRadix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleRadix ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleRadix`](../number.lm2#L6161):**

```lm2
number\decimal\decnumber\decDoubleRadix(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decDouble.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L145) · [decCommon.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1140) · [decDouble.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L133) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a934efc247633d3"></a>
## `decDoubleReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the reduced decFloat |
| `arg2` | `@const_decDouble` | is the source decFloat |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleReduce`](../number.lm2#L4759):**

```lm2
number\decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

Source: [decDouble.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L103) · [decBasic.c:3179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3179) · [decDouble.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L91) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3180) · [decBasic.c:3181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_378253727df59869"></a>
## `decDoubleRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRemainder`](../number.lm2#L4647):**

```lm2
number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

Source: [decDouble.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104) · [decBasic.c:3219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3219) · [decDouble.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L92) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3220) · [decBasic.c:3221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3221) · [decBasic.c:3222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3222)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e086ad74fbd2ba29"></a>
## `decDoubleRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRemainderNear`](../number.lm2#L4655):**

```lm2
number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

Source: [decDouble.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105) · [decBasic.c:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3235) · [decDouble.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L93) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3236) · [decBasic.c:3237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3237) · [decBasic.c:3238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3238)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_09d907b2cee53d4b"></a>
## `decDoubleRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination receiving the decimal value with its coefficient rotated. † |
| `arg2` | `@const_decDouble` | Decimal value whose coefficient digits are rotated; its sign and exponent are preserved. † |
| `arg3` | `@const_decDouble` | Integer decimal digit count: positive rotates left and negative rotates right. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRotate`](../number.lm2#L4663):**

```lm2
number\decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

Source: [decDouble.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L106) · [decBasic.c:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3268) · [decDouble.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L94) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_de9c8b8a5f57a236"></a>
## `decDoubleSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg2` | `@const_decDouble` | is the second decFloat (rhs) |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleSameQuantum`](../number.lm2#L6049):**

```lm2
number\decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

Source: [decDouble.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L146) · [decBasic.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3322) · [decDouble.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L134) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3323)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df6405f224787ee0"></a>
## `decDoubleScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving dfl times ten to the power dfr. † |
| `arg2` | `@const_decDouble` | Decimal value multiplied by a power of ten. † |
| `arg3` | `@const_decDouble` | Integer decimal exponent of the power of ten multiplying dfl. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleScaleB`](../number.lm2#L4671):**

```lm2
number\decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

Source: [decDouble.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L107) · [decBasic.c:3353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3353) · [decDouble.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L95) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_021b94c1761dfde4"></a>
## `decDoubleSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSetCoefficient`](../number.lm2#L4381):**

```lm2
number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decDouble.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086) · [decDouble.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L56) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1087) · [decCommon.c:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e40b02f1737c3cf6"></a>
## `decDoubleSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSetExponent`](../number.lm2#L4810):**

```lm2
number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decDouble.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115) · [decDouble.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L57) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1116) · [decCommon.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf71b2fc203e3324"></a>
## `decDoubleShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of shifting dfl |
| `arg2` | `@const_decDouble` | is the source decFloat to shift |
| `arg3` | `@const_decDouble` | is the count of digits to shift, an integer (with q=0) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleShift`](../number.lm2#L4679):**

```lm2
number\decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

Source: [decDouble.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L108) · [decBasic.c:3383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3383) · [decDouble.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L96) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3384) · [decBasic.c:3385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3385) · [decBasic.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3386)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_109c66eb999af4c4"></a>
## `decDoubleShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat to show |
| `arg2` | `const_char_ptr` | is a tag string displayed with the number |

```c
extern void decDoubleShow ( const decDouble * , const char * )
```

**Native result:** `void`.

**Call shape [`decDoubleShow`](../number.lm2#L3786):**

```lm2
number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decDouble.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151) · [decDouble.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L58) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f2a555bf957fcad1"></a>
## `decDoubleSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of subtracting dfr from dfl: |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSubtract`](../number.lm2#L4687):**

```lm2
number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

Source: [decDouble.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109) · [decBasic.c:3450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3450) · [decDouble.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L97) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3451) · [decBasic.c:3452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3452) · [decBasic.c:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3453)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_290e0a6c1e585755"></a>
## `decDoubleToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToBCD`](../number.lm2#L3873):**

```lm2
number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decDouble.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180) · [decDouble.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L59) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1181) · [decCommon.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a82adc9ec62aa01"></a>
## `decDoubleToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decDoubleToEngString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape [`decDoubleToEngString`](../number.lm2#L3798):**

```lm2
number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decDouble.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212) · [decDouble.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L60) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2fb30dd9fa691868"></a>
## `decDoubleToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToInt32`](../number.lm2#L3818):**

```lm2
number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

Source: [decDouble.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73) · [decBasic.c:3488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3488) · [decDouble.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L61) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cde5c427736c1c1b"></a>
## `decDoubleToInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToInt32Exact`](../number.lm2#L3825):**

```lm2
number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

Source: [decDouble.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74) · [decBasic.c:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3492) · [decDouble.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L62) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cfc16077f99843a7"></a>
## `decDoubleToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object for the integral rounded value. † |
| `arg2` | `@const_decDouble` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleToIntegralExact`](../number.lm2#L4766):**

```lm2
number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

Source: [decDouble.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111) · [decBasic.c:3512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3512) · [decDouble.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L99) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_233eabadce4a6f8e"></a>
## `decDoubleToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object for the integral rounded value. † |
| `arg2` | `@const_decDouble` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg4` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleToIntegralValue`](../number.lm2#L4782):**

```lm2
number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

Source: [decDouble.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110) · [decBasic.c:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3508) · [decDouble.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L98) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_61af29be22baee9a"></a>
## `decDoubleToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToPacked`](../number.lm2#L3883):**

```lm2
number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decDouble.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443) · [decDouble.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L63) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1444) · [decCommon.c:1446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e935c1108fb259f"></a>
## `decDoubleToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decDoubleToString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape [`decDoubleToString`](../number.lm2#L3804):**

```lm2
number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decDouble.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491) · [decDouble.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L64) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b4240de2602d6544"></a>
## `decDoubleToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleToUInt32`](../number.lm2#L3838):**

```lm2
number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

Source: [decDouble.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77) · [decBasic.c:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3480) · [decDouble.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L65) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c92702c116dc820c"></a>
## `decDoubleToUInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleToUInt32Exact`](../number.lm2#L3845):**

```lm2
number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

Source: [decDouble.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78) · [decBasic.c:3484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3484) · [decDouble.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L66) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91b2d0614845c9f9"></a>
## `decDoubleToWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@decQuad` | is the decFloatWider format number which will be narrowed |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decDoubleToWider`](../number.lm2#L3857):**

```lm2
number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

Source: [decDouble.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79) · [decCommon.c:1703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1703) · [decDouble.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L67) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1705)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4f60a11ef1901a7d"></a>
## `decDoubleVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
extern const char * decDoubleVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decDoubleVersion`](../number.lm2#L6012):**

```lm2
number\decimal\decnumber\decDoubleVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decDouble.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_999abc65b468d894"></a>
## `decDoubleXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of XORing dfl and dfr |
| `arg2` | `@const_decDouble` | is the first decFloat (lhs) |
| `arg3` | `@const_decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleXor`](../number.lm2#L4695):**

```lm2
number\decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

Source: [decDouble.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L112) · [decBasic.c:3519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3519) · [decDouble.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L100) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3520) · [decBasic.c:3521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3521) · [decBasic.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c75196c69b78055a"></a>
## `decDoubleZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleZero ( decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleZero`](../number.lm2#L6376):**

```lm2
number\decimal\decnumber\decDoubleZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decDouble.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755) · [decDouble.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.c#L68) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e79e3cdf0f5aa609"></a>
## `decNumberAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = abs(A). |
| `arg2` | `@const_decNumber` | is A. This computes C = abs(A). |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )
```

Operators and elementary functions

**Native result:** `decNumber *`.

**Call shape [`decNumberAbs`](../number.lm2#L5184):**

```lm2
number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-727)

Source: [decNumber.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L109) · [decNumber.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110) · [decNumber.c:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L717) · [decNumber.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L718) · [decNumber.c:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L719)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e1fc3233e6498ba"></a>
## `decNumberAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X+X). This computes C = A + B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A + B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A + B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

This just calls the routine shared with Subtract

**Native result:** `decNumber *`.

**Call shape [`decNumberAdd`](../number.lm2#L4946):**

```lm2
number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-759)

Source: [decNumber.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L758) · [decNumber.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111) · [decNumber.c:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L751) · [decNumber.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L752) · [decNumber.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L753) · [decNumber.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L754)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e6cb7f0575570e1"></a>
## `decNumberAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X&X). This computes C = A & B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A & B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A & B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberAnd`](../number.lm2#L4954):**

```lm2
number\decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-785)

Source: [decNumber.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L112) · [decNumber.c:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L775) · [decNumber.c:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L776) · [decNumber.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L777) · [decNumber.c:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_975d5892d3a7c2ba"></a>
## `decNumberClass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | the decNumber to test |
| `arg2` | `@decContext` | the context to use for Emin |

**LMX result type:** `enum_decClass`.

```c
enum decClass decNumberClass ( const decNumber * , decContext * )
```

Utilities

**Native result:** `enum decClass`.

**Call shape [`decNumberClass`](../number.lm2#L3927):**

```lm2
number\decimal\decnumber\decNumberClass(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3297)

Source: [decNumber.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L150) · [decNumber.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L151) · [decNumber.c:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3293) · [decNumber.c:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3294)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bd038f274daf88e"></a>
## `decNumberClassToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enum_decClass` | is a valid decClass |

**LMX result type:** `const_char_ptr`.

```c
const char * decNumberClassToString ( enum decClass )
```

**Native result:** `const char *`.

**Call shape [`decNumberClassToString`](../number.lm2#L3737):**

```lm2
number\decimal\decnumber\decNumberClassToString(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3325)

Source: [decNumber.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152) · [decNumber.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3322)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_48a8fb30259da612"></a>
## `decNumberCompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompare`](../number.lm2#L4962):**

```lm2
number\decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-853)

Source: [decNumber.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L113) · [decNumber.c:846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L846) · [decNumber.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L847) · [decNumber.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L848) · [decNumber.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L849)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dcc5568685397e91"></a>
## `decNumberCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareSignal`](../number.lm2#L4970):**

```lm2
number\decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-873)

Source: [decNumber.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L114) · [decNumber.c:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L866) · [decNumber.c:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L867) · [decNumber.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L868) · [decNumber.c:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L869)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9d9d1561aa80c83d"></a>
## `decNumberCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, under total ordering. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B, under total ordering. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B, under total ordering. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareTotal`](../number.lm2#L4979):**

```lm2
number\decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-894)

Source: [decNumber.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L115) · [decNumber.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L886) · [decNumber.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L887) · [decNumber.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L888) · [decNumber.c:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L889)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_295b071c8af3b68f"></a>
## `decNumberCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg2` | `@const_decNumber` | is A. This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg3` | `@const_decNumber` | is B. This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareTotalMag`](../number.lm2#L4988):**

```lm2
number\decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-915)

Source: [decNumber.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L116) · [decNumber.c:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L907) · [decNumber.c:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L908) · [decNumber.c:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L909) · [decNumber.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L910)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_567ad1de010d57de"></a>
## `decNumberCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the target decNumber |
| `arg2` | `@const_decNumber` | is the source decNumber |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopy ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopy`](../number.lm2#L4877):**

```lm2
number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3350)

Source: [decNumber.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L153) · [decNumber.c:3342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3342) · [decNumber.c:3343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a86896751c0e88c"></a>
## `decNumberCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `@const_decNumber` | is A |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopyAbs`](../number.lm2#L4883):**

```lm2
number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3390)

Source: [decNumber.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L154) · [decNumber.c:3383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3383) · [decNumber.c:3384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3384)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3b45f7cde7459643"></a>
## `decNumberCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `@const_decNumber` | is A |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopyNegate`](../number.lm2#L4889):**

```lm2
number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3411)

Source: [decNumber.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L155) · [decNumber.c:3404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3404) · [decNumber.c:3405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3405)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_240244022eaff9d4"></a>
## `decNumberCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `@const_decNumber` | is A |
| `arg3` | `@const_decNumber` | is B |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopySign`](../number.lm2#L4903):**

```lm2
number\decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3432)

Source: [decNumber.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L156) · [decNumber.c:3425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3425) · [decNumber.c:3426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3426) · [decNumber.c:3427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3427)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f48797d23663d75"></a>
## `decNumberDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X/X). This computes C = A / B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A / B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A / B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberDivide`](../number.lm2#L4996):**

```lm2
number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-980)

Source: [decNumber.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117) · [decNumber.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L973) · [decNumber.c:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L974) · [decNumber.c:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L975) · [decNumber.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L976)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_52429a8c0d43bf1f"></a>
## `decNumberDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X#X). This computes C = A # B, where # is the integer divide operator. |
| `arg2` | `@const_decNumber` | is A. This computes C = A # B, where # is the integer divide operator. |
| `arg3` | `@const_decNumber` | is B. This computes C = A # B, where # is the integer divide operator. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberDivideInteger`](../number.lm2#L5005):**

```lm2
number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1003)

Source: [decNumber.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118) · [decNumber.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L996) · [decNumber.c:997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L997) · [decNumber.c:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L998) · [decNumber.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L999)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05d2a931888bce6a"></a>
## `decNumberExp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = exp(A). |
| `arg2` | `@const_decNumber` | is A. This computes C = exp(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberExp`](../number.lm2#L5191):**

```lm2
number\decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1036)

Source: [decNumber.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L119) · [decNumber.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1016) · [decNumber.c:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1017) · [decNumber.c:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1018)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a640bd3db377046c"></a>
## `decNumberFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is D, the result. D may be A or B or C (e.g., X=FMA(X,X,X)). This computes D = (A * B) + C with only one rounding. |
| `arg2` | `@const_decNumber` | is A. This computes D = (A * B) + C with only one rounding. |
| `arg3` | `@const_decNumber` | is B. This computes D = (A * B) + C with only one rounding. |
| `arg4` | `@const_decNumber` | is C [far hand side]. This computes D = (A * B) + C with only one rounding. |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFMA`](../number.lm2#L4929):**

```lm2
number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1092)

Source: [decNumber.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120) · [decNumber.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1081) · [decNumber.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1082) · [decNumber.c:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1083) · [decNumber.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1084) · [decNumber.c:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1085)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a11de71ff6110661"></a>
## `decNumberFromInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromInt32 ( decNumber * , int32_t )
```

Conversions

**Native result:** `decNumber *`.

**Call shape [`decNumberFromInt32`](../number.lm2#L4865):**

```lm2
number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-334)

Source: [decNumber.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L98) · [decNumber.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99) · [decNumber.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L334) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cd925b4b9fb536c1"></a>
## `decNumberFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | the number structure to fill |
| `arg2` | `const_char_ptr` | the string to convert ('\0' terminated) |
| `arg3` | `@decContext` | the context used for processing any error, determining the maximum precision available (set.digits), determining the maximum and minimum exponent (set.emax and set.emin), determining if extended values are allowed, and checking the rounding mode if overflow occurs or rounding is needed. |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromString ( decNumber * , const char * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFromString`](../number.lm2#L4838):**

```lm2
number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-478)

Source: [decNumber.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101) · [decNumber.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L462) · [decNumber.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L463) · [decNumber.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L464)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_085f6cd256db992e"></a>
## `decNumberFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFromUInt32`](../number.lm2#L5297):**

```lm2
number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

Source: [decNumber.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100) · [decNumber.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L347) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59ebd4d203e4d590"></a>
## `decNumberGetBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | Decimal value whose coefficient is exported as one digit per byte. † |
| `arg2` | `@uint8_t` | Output array for dn->digits decimal digits, most significant first, one digit per byte. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )
```

**Native result:** `uint8_t *`.

**Call shape [`decNumberGetBCD`](../number.lm2#L3974):**

```lm2
number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

Source: [decNumber.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106) · [decNumber.c:3455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3455) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6326a713faa602d5"></a>
## `decNumberInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A (e.g., X=~X). This computes C = ~A. |
| `arg2` | `@const_decNumber` | is A. This computes C = ~A. |
| `arg3` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberInvert`](../number.lm2#L5198):**

```lm2
number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1183)

Source: [decNumber.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121) · [decNumber.c:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1174) · [decNumber.c:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1175) · [decNumber.c:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_406b3dd40005bc77"></a>
## `decNumberIsNormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | is the decNumber to test |
| `arg2` | `@decContext` | is the context to use for Emin |

**LMX result type:** `int32_t`.

```c
int32_t decNumberIsNormal ( const decNumber * , decContext * )
```

Functions for testing decNumbers (normality depends on context)

**Native result:** `int32_t`.

**Call shape [`decNumberIsNormal`](../number.lm2#L3939):**

```lm2
number\decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3514)

Source: [decNumber.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L164) · [decNumber.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L165) · [decNumber.c:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3510) · [decNumber.c:3511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3511)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_64b5c74b6749fbcd"></a>
## `decNumberIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | is the decNumber to test |
| `arg2` | `@decContext` | is the context to use for Emin |

**LMX result type:** `int32_t`.

```c
int32_t decNumberIsSubnormal ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape [`decNumberIsSubnormal`](../number.lm2#L3945):**

```lm2
number\decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3534)

Source: [decNumber.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L166) · [decNumber.c:3530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3530) · [decNumber.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3531)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_60bfa78e4ccbcbfe"></a>
## `decNumberLn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = ln(A). |
| `arg2` | `@const_decNumber` | is A. This computes C = ln(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLn`](../number.lm2#L5205):**

```lm2
number\decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1256)

Source: [decNumber.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L122) · [decNumber.c:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1233) · [decNumber.c:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1234) · [decNumber.c:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_97204599a58ce902"></a>
## `decNumberLog10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = log10(A). |
| `arg2` | `@const_decNumber` | is A. This computes C = log10(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLog10`](../number.lm2#L5212):**

```lm2
number\decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1384)

Source: [decNumber.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L124) · [decNumber.c:1358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1358) · [decNumber.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1359) · [decNumber.c:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1360)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_35f30280f8353aee"></a>
## `decNumberLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the adjusted base-ten exponent of rhs. † |
| `arg2` | `@const_decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLogB`](../number.lm2#L5219):**

```lm2
number\decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1322)

Source: [decNumber.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L123) · [decNumber.c:1322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1322) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_99f1effb978a4964"></a>
## `decNumberMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the maximum by 754 rules. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMax`](../number.lm2#L5014):**

```lm2
number\decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1532)

Source: [decNumber.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L125) · [decNumber.c:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1525) · [decNumber.c:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1526) · [decNumber.c:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1527) · [decNumber.c:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1528)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f3d8c1a3fb1c5518"></a>
## `decNumberMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the maximum by 754 rules. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMaxMag`](../number.lm2#L5023):**

```lm2
number\decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1555)

Source: [decNumber.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L126) · [decNumber.c:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1548) · [decNumber.c:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1549) · [decNumber.c:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1550) · [decNumber.c:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1551)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064f0f7cdf65754d"></a>
## `decNumberMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the minimum by 754 rules. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMin`](../number.lm2#L5032):**

```lm2
number\decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1578)

Source: [decNumber.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L127) · [decNumber.c:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1571) · [decNumber.c:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1572) · [decNumber.c:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1573) · [decNumber.c:1574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1574)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b36e0c0f89b2ffe"></a>
## `decNumberMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the minimum by 754 rules. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMinMag`](../number.lm2#L5041):**

```lm2
number\decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1601)

Source: [decNumber.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L128) · [decNumber.c:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1594) · [decNumber.c:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1595) · [decNumber.c:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1596) · [decNumber.c:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e1df28337a7e007f"></a>
## `decNumberMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = 0 - A. |
| `arg2` | `@const_decNumber` | is A. This computes C = 0 - A. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMinus`](../number.lm2#L5226):**

```lm2
number\decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1626)

Source: [decNumber.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L129) · [decNumber.c:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1617) · [decNumber.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1618) · [decNumber.c:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1619)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a8588dcde5585a0"></a>
## `decNumberMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X+X). This computes C = A x B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A x B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A x B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMultiply`](../number.lm2#L5049):**

```lm2
number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1900)

Source: [decNumber.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130) · [decNumber.c:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1893) · [decNumber.c:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1894) · [decNumber.c:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1895) · [decNumber.c:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1896)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_082948a9eee0edb2"></a>
## `decNumberNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = A - infinitesimal, rounded towards -Infinity. |
| `arg2` | `@const_decNumber` | is A. This computes C = A - infinitesimal, rounded towards -Infinity. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextMinus`](../number.lm2#L5234):**

```lm2
number\decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1656)

Source: [decNumber.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L157) · [decNumber.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1650) · [decNumber.c:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1651) · [decNumber.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1652)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c1ee9b1ddce4b60e"></a>
## `decNumberNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = A + infinitesimal, rounded towards +Infinity. |
| `arg2` | `@const_decNumber` | is A. This computes C = A + infinitesimal, rounded towards +Infinity. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextPlus`](../number.lm2#L5242):**

```lm2
number\decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1692)

Source: [decNumber.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L158) · [decNumber.c:1686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1686) · [decNumber.c:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1687) · [decNumber.c:1688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1688)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ba5712361e6082b"></a>
## `decNumberNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B.. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg2` | `@const_decNumber` | is A. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg3` | `@const_decNumber` | is B. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextToward`](../number.lm2#L5061):**

```lm2
number\decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1732)

Source: [decNumber.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L159) · [decNumber.c:1725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1725) · [decNumber.c:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1726) · [decNumber.c:1727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1727) · [decNumber.c:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1728)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_54acd2e1c82beea8"></a>
## `decNumberNormalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the rhs rounded to context and stripped of trailing coefficient zeros. † |
| `arg2` | `@const_decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )
```

Previously known as Normalize

**Native result:** `decNumber *`.

**Call shape [`decNumberNormalize`](../number.lm2#L5250):**

```lm2
number\decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2302)

Source: [decNumber.c:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2301) · [decNumber.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L131) · [decNumber.c:2302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2302) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bfb4210f117dca8"></a>
## `decNumberOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X\|X). This computes C = A \| B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A \| B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A \| B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberOr`](../number.lm2#L5069):**

```lm2
number\decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1800)

Source: [decNumber.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L132) · [decNumber.c:1790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1790) · [decNumber.c:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1791) · [decNumber.c:1792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1792) · [decNumber.c:1793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1793)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9f7849a6b5e5aafa"></a>
## `decNumberPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = 0 + A. |
| `arg2` | `@const_decNumber` | is A. This computes C = 0 + A. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberPlus`](../number.lm2#L5257):**

```lm2
number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1870)

Source: [decNumber.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133) · [decNumber.c:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1859) · [decNumber.c:1860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1860) · [decNumber.c:1861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1861)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22b499bf6aa46b1b"></a>
## `decNumberPower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X**X). This computes C = A ** B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ** B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ** B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberPower`](../number.lm2#L5077):**

```lm2
number\decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1937)

Source: [decNumber.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L134) · [decNumber.c:1916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1916) · [decNumber.c:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1917) · [decNumber.c:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1918) · [decNumber.c:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L1919)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2cbc4fecf54d0ce8"></a>
## `decNumberQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg2` | `@const_decNumber` | is A, the number to adjust. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg3` | `@const_decNumber` | is B, the number with exponent to match. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberQuantize`](../number.lm2#L5091):**

```lm2
number\decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2282)

Source: [decNumber.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L135) · [decNumber.c:2272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2272) · [decNumber.c:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2273) · [decNumber.c:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2274) · [decNumber.c:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2275)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15cb34d884e11f88"></a>
## `decNumberReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the rhs rounded to context and stripped of trailing coefficient zeros. † |
| `arg2` | `@const_decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberReduce`](../number.lm2#L5264):**

```lm2
number\decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2307)

Source: [decNumber.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L136) · [decNumber.c:2307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2307) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a84f88b7919600b"></a>
## `decNumberRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X%X). This computes C = A % B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A % B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A % B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRemainder`](../number.lm2#L5099):**

```lm2
number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2391)

Source: [decNumber.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137) · [decNumber.c:2384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2384) · [decNumber.c:2385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2385) · [decNumber.c:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2386) · [decNumber.c:2387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2387)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e94fca15ee372726"></a>
## `decNumberRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X%X). This computes C = A % B, where % is the IEEE remainder operator. |
| `arg2` | `@const_decNumber` | is A. This computes C = A % B, where % is the IEEE remainder operator. |
| `arg3` | `@const_decNumber` | is B. This computes C = A % B, where % is the IEEE remainder operator. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRemainderNear`](../number.lm2#L5108):**

```lm2
number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2414)

Source: [decNumber.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138) · [decNumber.c:2407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2407) · [decNumber.c:2408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2408) · [decNumber.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2409) · [decNumber.c:2410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2410)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_676b03d3dc53c651"></a>
## `decNumberRescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg2` | `@const_decNumber` | is A, the number to adjust. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg3` | `@const_decNumber` | is B, the requested exponent. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRescale`](../number.lm2#L5122):**

```lm2
number\decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2371)

Source: [decNumber.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L139) · [decNumber.c:2361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2361) · [decNumber.c:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2362) · [decNumber.c:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2363) · [decNumber.c:2364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2364)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc5de99d11fa0720"></a>
## `decNumberRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=XrotX). This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg2` | `@const_decNumber` | is A. This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg3` | `@const_decNumber` | is B, the number of digits to rotate (-ve to right). This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRotate`](../number.lm2#L5132):**

```lm2
number\decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2450)

Source: [decNumber.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L140) · [decNumber.c:2431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2431) · [decNumber.c:2432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2432) · [decNumber.c:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2433) · [decNumber.c:2434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2434)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e19b2e669755bdc0"></a>
## `decNumberSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the result number, which will contain either 0 or 1 |
| `arg2` | `@const_decNumber` | is a number to test |
| `arg3` | `@const_decNumber` | is the second (usually a pattern) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSameQuantum`](../number.lm2#L4910):**

```lm2
number\decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2571)

Source: [decNumber.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L141) · [decNumber.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2565) · [decNumber.c:2566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2566) · [decNumber.c:2567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3243e96508d10282"></a>
## `decNumberScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg2` | `@const_decNumber` | is A, the number to adjust. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg3` | `@const_decNumber` | is B, the requested power of ten to use. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberScaleB`](../number.lm2#L5143):**

```lm2
number\decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2606)

Source: [decNumber.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L142) · [decNumber.c:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2597) · [decNumber.c:2598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2598) · [decNumber.c:2599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2599) · [decNumber.c:2600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2600)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7618bd67b05fd75a"></a>
## `decNumberSetBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Decimal object whose coefficient is replaced from the supplied unpacked decimal digits. † |
| `arg2` | `const_uint8_t_ptr` | Input decimal digits, most significant first, one digit per byte. † |
| `arg3` | `uint32_t` | Number of decimal digits in the bcd input array. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSetBCD`](../number.lm2#L4852):**

```lm2
number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

Source: [decNumber.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107) · [decNumber.c:3489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3489) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_739abe9e8a50b74a"></a>
## `decNumberShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X<<X). This computes C = A << B or C = A >> -B (in base ten). |
| `arg2` | `@const_decNumber` | is A. This computes C = A << B or C = A >> -B (in base ten). |
| `arg3` | `@const_decNumber` | is B, the number of digits to shift (-ve to right). This computes C = A << B or C = A >> -B (in base ten). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberShift`](../number.lm2#L5153):**

```lm2
number\decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2672)

Source: [decNumber.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L143) · [decNumber.c:2656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2656) · [decNumber.c:2657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2657) · [decNumber.c:2658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2658) · [decNumber.c:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2659)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82e239f1c8b7471b"></a>
## `decNumberSquareRoot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = squareroot(A). |
| `arg2` | `@const_decNumber` | is A. This computes C = squareroot(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSquareRoot`](../number.lm2#L5271):**

```lm2
number\decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2801)

Source: [decNumber.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L144) · [decNumber.c:2734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2734) · [decNumber.c:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2735) · [decNumber.c:2736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2736)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_174a33509817b343"></a>
## `decNumberSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X-X). This computes C = A - B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A - B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A - B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSubtract`](../number.lm2#L5161):**

```lm2
number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3143)

Source: [decNumber.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145) · [decNumber.c:3136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3136) · [decNumber.c:3137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3137) · [decNumber.c:3138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3138) · [decNumber.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3139)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_808fa7a4ed45747b"></a>
## `decNumberToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decNumberToEngString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape [`decNumberToEngString`](../number.lm2#L3908):**

```lm2
number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

Source: [decNumber.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103) · [decNumber.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L453) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_950d09c9247538d6"></a>
## `decNumberToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `int32_t`.

```c
int32_t decNumberToInt32 ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape [`decNumberToInt32`](../number.lm2#L3951):**

```lm2
number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

Source: [decNumber.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105) · [decNumber.c:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L369) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b2f0ce86c8ecfa2"></a>
## `decNumberToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the result |
| `arg2` | `@const_decNumber` | is input number |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberToIntegralExact`](../number.lm2#L5278):**

```lm2
number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3176)

Source: [decNumber.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146) · [decNumber.c:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3159) · [decNumber.c:3160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3160) · [decNumber.c:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7baff53195532044"></a>
## `decNumberToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object for the integral rounded value. † |
| `arg2` | `@const_decNumber` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberToIntegralValue`](../number.lm2#L5285):**

```lm2
number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

Source: [decNumber.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147) · [decNumber.c:3206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3206) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e6d2118bf042bb2e"></a>
## `decNumberToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decNumberToString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape [`decNumberToString`](../number.lm2#L3914):**

```lm2
number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

Source: [decNumber.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102) · [decNumber.c:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L448) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25980f4583e47c0"></a>
## `decNumberToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decNumber` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `uint32_t`.

```c
uint32_t decNumberToUInt32 ( const decNumber * , decContext * )
```

**Native result:** `uint32_t`.

**Call shape [`decNumberToUInt32`](../number.lm2#L3962):**

```lm2
number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

Source: [decNumber.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104) · [decNumber.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L405) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b489eb12714725c3"></a>
## `decNumberTrim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the number to trim |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberTrim ( decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberTrim`](../number.lm2#L6386):**

```lm2
number\decimal\decnumber\decNumberTrim(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3558)

Source: [decNumber.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L160) · [decNumber.c:3551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3551)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3ce24317240c3f25"></a>
## `decNumberVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * decNumberVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decNumberVersion`](../number.lm2#L6017):**

```lm2
number\decimal\decnumber\decNumberVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [decNumber.c:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3573)

Source: [decNumber.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf919a920a6d31c"></a>
## `decNumberXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X^X). This computes C = A ^ B. |
| `arg2` | `@const_decNumber` | is A. This computes C = A ^ B. |
| `arg3` | `@const_decNumber` | is B. This computes C = A ^ B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberXor`](../number.lm2#L5169):**

```lm2
number\decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3232)

Source: [decNumber.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L148) · [decNumber.c:3222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3222) · [decNumber.c:3223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3223) · [decNumber.c:3224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3224) · [decNumber.c:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3225)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_77e9bdf974669374"></a>
## `decNumberZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the number to set, with space for one digit |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberZero ( decNumber * )
```

Memset is not used as it is much slower in some environments.

**Native result:** `decNumber *`.

**Call shape [`decNumberZero`](../number.lm2#L6392):**

```lm2
number\decimal\decnumber\decNumberZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decNumber.c:3586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3586)

Source: [decNumber.c:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3585) · [decNumber.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162) · [decNumber.c:3580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3580)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_695c0b8d0368871a"></a>
## `decPackedFromNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint8_t` | Destination packed-decimal byte array, right aligned, with a trailing sign nibble. † |
| `arg2` | `int32_t` | Length of the packed-decimal bcd array in bytes. † |
| `arg3` | `@int32_t` | Output scale, equal to the negated decimal exponent of dn. † |
| `arg4` | `@const_decNumber` | Source decimal value encoded as packed decimal digits and a sign nibble. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )
```

Conversions

**Native result:** `uint8_t *`.

**Call shape [`decPackedFromNumber`](../number.lm2#L6003):**

```lm2
number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decPacked.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-59)

Source: [decPacked.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L46) · [decPacked.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47) · [decPacked.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.c#L59) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f60686a060749105"></a>
## `decPackedToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_uint8_t_ptr` | Input packed-decimal bytes containing two digits per byte except for the final sign nibble. † |
| `arg2` | `int32_t` | Length of the packed-decimal bcd array in bytes. † |
| `arg3` | `const_int32_t_ptr` | Input scale; its negation becomes the decimal exponent. † |
| `arg4` | `@decNumber` | Destination decimal object decoded from the packed bytes and scale. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decPackedToNumber`](../number.lm2#L3763):**

```lm2
number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decPacked.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

Source: [decPacked.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49) · [decPacked.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.c#L147) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5262ae8b8c671a1c"></a>
## `decQuadAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized df with sign 0 |
| `arg2` | `@const_decQuad` | is the decFloat to abs |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )
```

Computational (result is a decQuad)

**Native result:** `decQuad *`.

**Call shape [`decQuadAbs`](../number.lm2#L5656):**

```lm2
number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

Source: [decQuad.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L104) · [decQuad.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105) · [decBasic.c:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1058) · [decQuad.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L61) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1059) · [decBasic.c:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1060)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_379eb11a7e629a62"></a>
## `decQuadAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the rounded sum of dfl and dfr. † |
| `arg2` | `@const_decQuad` | Left (dfl) or right (dfr) decimal addend. † |
| `arg3` | `@const_decQuad` | Left (dfl) or right (dfr) decimal addend. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadAdd`](../number.lm2#L5480):**

```lm2
number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

Source: [decQuad.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106) · [decBasic.c:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1102) · [decQuad.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L64) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa5d03c11c12a315"></a>
## `decQuadAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of ANDing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadAnd`](../number.lm2#L5488):**

```lm2
number\decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

Source: [decQuad.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L107) · [decBasic.c:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1573) · [decQuad.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L65) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1574) · [decBasic.c:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1575) · [decBasic.c:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15e59e89f85bcd92"></a>
## `decQuadCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized df |
| `arg2` | `@const_decQuad` | is the decFloat to copy and make canonical |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )
```

Copies

**Native result:** `decQuad *`.

**Call shape [`decQuadCanonical`](../number.lm2#L5400):**

```lm2
number\decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

Source: [decQuad.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L142) · [decQuad.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L143) · [decBasic.c:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1605) · [decQuad.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L99) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7c6b18ee2f4851bf"></a>
## `decQuadClass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat to test |

**LMX result type:** `enum_decClass`.

```c
extern enum decClass decQuadClass ( const decQuad * )
```

Non-computational

**Native result:** `enum decClass`.

**Call shape [`decQuadClass`](../number.lm2#L6192):**

```lm2
number\decimal\decnumber\decQuadClass(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

Source: [decQuad.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L149) · [decQuad.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L150) · [decBasic.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1618) · [decQuad.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L106) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_922396eebd770d02"></a>
## `decQuadClassString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat to test |

**LMX result type:** `const_char_ptr`.

```c
extern const char * decQuadClassString ( const decQuad * )
```

**Native result:** `const char *`.

**Call shape [`decQuadClassString`](../number.lm2#L6182):**

```lm2
number\decimal\decnumber\decQuadClassString(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

Source: [decQuad.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151) · [decBasic.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1650) · [decQuad.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L109) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bfa83fae26e60a31"></a>
## `decQuadCompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

Comparisons

**Native result:** `decQuad *`.

**Call shape [`decQuadCompare`](../number.lm2#L5497):**

```lm2
number\decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

Source: [decQuad.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L136) · [decQuad.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L137) · [decBasic.c:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1671) · [decQuad.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L93) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1672) · [decBasic.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1673) · [decBasic.c:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1674)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a6707d8706aa3ac"></a>
## `decQuadCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareSignal`](../number.lm2#L5505):**

```lm2
number\decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

Source: [decQuad.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L138) · [decBasic.c:1695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1695) · [decQuad.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L96) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1696) · [decBasic.c:1697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1697) · [decBasic.c:1698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1698)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_53fcd9b15eaddb46"></a>
## `decQuadCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareTotal`](../number.lm2#L5432):**

```lm2
number\decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

Source: [decQuad.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L139) · [decBasic.c:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1722) · [decQuad.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L97) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1723) · [decBasic.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5171d1b1856921dc"></a>
## `decQuadCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing abs(dfl) and abs(dfr) |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareTotalMag`](../number.lm2#L5439):**

```lm2
number\decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

Source: [decQuad.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L140) · [decBasic.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1788) · [decQuad.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L98) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1789) · [decBasic.c:1790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1790)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_311a1f9e2d2060e7"></a>
## `decQuadCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl |
| `arg2` | `@const_decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopy ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopy`](../number.lm2#L5406):**

```lm2
number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

Source: [decQuad.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L144) · [decBasic.c:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1811) · [decQuad.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L102) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1812)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43990465891fc55e"></a>
## `decQuadCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl with sign bit 0 |
| `arg2` | `@const_decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopyAbs`](../number.lm2#L5412):**

```lm2
number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

Source: [decQuad.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L145) · [decBasic.c:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1825) · [decQuad.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L103) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1826)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c4d90fb21ebffe82"></a>
## `decQuadCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl with sign bit inverted |
| `arg2` | `@const_decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopyNegate`](../number.lm2#L5418):**

```lm2
number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

Source: [decQuad.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L146) · [decBasic.c:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1840) · [decQuad.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L104) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1841)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15f94310d8d06b44"></a>
## `decQuadCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of copying dfl with the sign of dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopySign`](../number.lm2#L5446):**

```lm2
number\decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

Source: [decQuad.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L147) · [decBasic.c:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1855) · [decQuad.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L105) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1856) · [decBasic.c:1857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1857)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1614b84cbfc18272"></a>
## `decQuadDigits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal value whose coefficient digit count is returned. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadDigits ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadDigits`](../number.lm2#L6210):**

```lm2
number\decimal\decnumber\decQuadDigits(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

Source: [decQuad.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L152) · [decBasic.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1891)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_16bd22f7721edda2"></a>
## `decQuadDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of dividing dfl by dfr: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadDivide`](../number.lm2#L5513):**

```lm2
number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

Source: [decQuad.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108) · [decBasic.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1955) · [decQuad.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L66) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1956) · [decBasic.c:1957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1957) · [decBasic.c:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dd0e1c78b59106cb"></a>
## `decQuadDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of dividing dfl by dfr: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadDivideInteger`](../number.lm2#L5521):**

```lm2
number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

Source: [decQuad.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109) · [decBasic.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1972) · [decQuad.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L67) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1973) · [decBasic.c:1974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1974) · [decBasic.c:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1975)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c15c8f260089248b"></a>
## `decQuadFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of (dfl*dfr)+dff with a single rounding |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@const_decQuad` | is the final decFloat (fhs) |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFMA`](../number.lm2#L5464):**

```lm2
number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

Source: [decQuad.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110) · [decBasic.c:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1988) · [decQuad.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L68) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1989) · [decBasic.c:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1990) · [decBasic.c:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1991) · [decBasic.c:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1992)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_72816b36f55f256d"></a>
## `decQuadFromBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )
```

Utilities and conversions, extractors, etc.)

**Native result:** `decQuad *`.

**Call shape [`decQuadFromBCD`](../number.lm2#L5387):**

```lm2
number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decQuad.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L82) · [decQuad.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83) · [decCommon.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L565) · [decQuad.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L37) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L566) · [decCommon.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L568) · [decCommon.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d384c570acc8ebe3"></a>
## `decQuadFromInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromInt32`](../number.lm2#L5339):**

```lm2
number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

Source: [decQuad.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84) · [decBasic.c:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2274) · [decQuad.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L40) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dc732c1322a4da4c"></a>
## `decQuadFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromPacked`](../number.lm2#L5357):**

```lm2
number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decQuad.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651) · [decQuad.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L41) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L652) · [decCommon.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_49daef7eacc123c6"></a>
## `decQuadFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromPackedChecked`](../number.lm2#L5367):**

```lm2
number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decQuad.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693) · [decQuad.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L42) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L694) · [decCommon.c:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05207857cfaa479e"></a>
## `decQuadFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const_char_ptr` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromString`](../number.lm2#L5312):**

```lm2
number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decQuad.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757) · [decQuad.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L43) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L759) · [decCommon.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a1c7d2bb66cd75c5"></a>
## `decQuadFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromUInt32`](../number.lm2#L5754):**

```lm2
number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

Source: [decQuad.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88) · [decBasic.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2309) · [decQuad.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L44) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6832a3cedc6ae7c0"></a>
## `decQuadGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadGetCoefficient`](../number.lm2#L4083):**

```lm2
number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decQuad.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047) · [decQuad.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L46) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3d485108e85aacfe"></a>
## `decQuadGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadGetExponent ( const decQuad * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadGetExponent`](../number.lm2#L6201):**

```lm2
number\decimal\decnumber\decQuadGetExponent(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decQuad.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070) · [decQuad.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L47) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a57cd15b133a59f5"></a>
## `decQuadInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of INVERTing df |
| `arg2` | `@const_decQuad` | is the decFloat to invert |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadInvert`](../number.lm2#L5663):**

```lm2
number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

Source: [decQuad.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111) · [decBasic.c:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2331) · [decQuad.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L69) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2332) · [decBasic.c:2333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19c15d4329b203dc"></a>
## `decQuadIsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for canonical encoding. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsCanonical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsCanonical`](../number.lm2#L6215):**

```lm2
number\decimal\decnumber\decQuadIsCanonical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

Source: [decQuad.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L153) · [decBasic.c:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2367) · [decQuad.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L111) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b6a6db9be4c643b"></a>
## `decQuadIsFinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for finiteness. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsFinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsFinite`](../number.lm2#L6220):**

```lm2
number\decimal\decnumber\decQuadIsFinite(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

Source: [decQuad.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L154) · [decBasic.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2409) · [decQuad.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L112) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_374ed0348890e16a"></a>
## `decQuadIsInfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for infinity. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsInfinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsInfinite`](../number.lm2#L6225):**

```lm2
number\decimal\decnumber\decQuadIsInfinite(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

Source: [decQuad.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L157) · [decBasic.c:2412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2412) · [decQuad.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L113) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2b75e21bd76bca36"></a>
## `decQuadIsInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for integral numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsInteger ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsInteger`](../number.lm2#L6230):**

```lm2
number\decimal\decnumber\decQuadIsInteger(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

Source: [decQuad.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L155) · [decBasic.c:2415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2415) · [decQuad.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L114) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9aa9d19ac65da2bd"></a>
## `decQuadIsLogical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for nonnegative exponent-zero value containing only coefficient digits 0 and 1. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsLogical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsLogical`](../number.lm2#L6235):**

```lm2
number\decimal\decnumber\decQuadIsLogical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

Source: [decQuad.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L156) · [decBasic.c:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2418) · [decQuad.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L115) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0a5680cbcf8b3601"></a>
## `decQuadIsNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNaN ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNaN`](../number.lm2#L6240):**

```lm2
number\decimal\decnumber\decQuadIsNaN(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

Source: [decQuad.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L158) · [decBasic.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2421) · [decQuad.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L116) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c0cd1e990ad4996c"></a>
## `decQuadIsNegative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for negative numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNegative ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNegative`](../number.lm2#L6245):**

```lm2
number\decimal\decnumber\decQuadIsNegative(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

Source: [decQuad.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L159) · [decBasic.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2424) · [decQuad.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L117) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_545ff471fdaa6145"></a>
## `decQuadIsNormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for normal finite classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNormal`](../number.lm2#L6250):**

```lm2
number\decimal\decnumber\decQuadIsNormal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

Source: [decQuad.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L160) · [decBasic.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2427) · [decQuad.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L118) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e619483da43eae93"></a>
## `decQuadIsPositive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for positive numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsPositive ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsPositive`](../number.lm2#L6255):**

```lm2
number\decimal\decnumber\decQuadIsPositive(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

Source: [decQuad.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L161) · [decBasic.c:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2436) · [decQuad.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L119) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7f62b4e285bd603f"></a>
## `decQuadIsSignaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSignaling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSignaling`](../number.lm2#L6260):**

```lm2
number\decimal\decnumber\decQuadIsSignaling(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

Source: [decQuad.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L162) · [decBasic.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2439) · [decQuad.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L120) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b2e8103fca5dfb4a"></a>
## `decQuadIsSignalling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSignalling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSignalling`](../number.lm2#L6265):**

```lm2
number\decimal\decnumber\decQuadIsSignalling(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

Source: [decQuad.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L163) · [decBasic.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2442) · [decQuad.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L121) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_478e792455e47f00"></a>
## `decQuadIsSigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for set sign bit, including signed zero or NaN. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSigned ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSigned`](../number.lm2#L6270):**

```lm2
number\decimal\decnumber\decQuadIsSigned(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

Source: [decQuad.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L164) · [decBasic.c:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2445) · [decQuad.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L122) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_46b4d449801064a2"></a>
## `decQuadIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for subnormal classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSubnormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSubnormal`](../number.lm2#L6275):**

```lm2
number\decimal\decnumber\decQuadIsSubnormal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

Source: [decQuad.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L165) · [decBasic.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2448) · [decQuad.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L123) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_482b7ae5b6eb98b4"></a>
## `decQuadIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand tested for zero numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsZero ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsZero`](../number.lm2#L6280):**

```lm2
number\decimal\decnumber\decQuadIsZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

Source: [decQuad.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L166) · [decBasic.c:2456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2456) · [decQuad.c:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L124) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3fcdfeb0e19a5415"></a>
## `decQuadLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the adjusted exponent as an integer, or a NaN etc. |
| `arg2` | `@const_decQuad` | is the decFloat to be examined |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadLogB`](../number.lm2#L5670):**

```lm2
number\decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

Source: [decQuad.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L112) · [decBasic.c:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2463) · [decQuad.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L70) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2464) · [decBasic.c:2465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2465)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9f1bf633cf763ce"></a>
## `decQuadMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMax`](../number.lm2#L5529):**

```lm2
number\decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

Source: [decQuad.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L113) · [decBasic.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2511) · [decQuad.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L71) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2512) · [decBasic.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2513) · [decBasic.c:2514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2514)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f87f10d2dd7114db"></a>
## `decQuadMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMaxMag`](../number.lm2#L5537):**

```lm2
number\decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

Source: [decQuad.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L114) · [decBasic.c:2543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2543) · [decQuad.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L72) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2544) · [decBasic.c:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2545) · [decBasic.c:2546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2546)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_06fe49c682046e35"></a>
## `decQuadMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMin`](../number.lm2#L5545):**

```lm2
number\decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

Source: [decQuad.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L115) · [decBasic.c:2570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2570) · [decQuad.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L73) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2571) · [decBasic.c:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2572) · [decBasic.c:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4da224abc3359f56"></a>
## `decQuadMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMinMag`](../number.lm2#L5553):**

```lm2
number\decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

Source: [decQuad.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L116) · [decBasic.c:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2602) · [decQuad.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L74) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2603) · [decBasic.c:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2604) · [decBasic.c:2605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2605)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_18fe58ef3ee48548"></a>
## `decQuadMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized 0-df |
| `arg2` | `@const_decQuad` | is the decFloat to minus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMinus`](../number.lm2#L5677):**

```lm2
number\decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

Source: [decQuad.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L117) · [decBasic.c:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2629) · [decQuad.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L75) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2630) · [decBasic.c:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2631)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ff474e1d2976eccc"></a>
## `decQuadMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of multiplying dfl and dfr: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMultiply`](../number.lm2#L5561):**

```lm2
number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

Source: [decQuad.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118) · [decBasic.c:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2652) · [decQuad.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L76) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2653) · [decBasic.c:2654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2654) · [decBasic.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2655)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a7f79c395216d5bf"></a>
## `decQuadNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next lesser decFloat |
| `arg2` | `@const_decQuad` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextMinus`](../number.lm2#L5684):**

```lm2
number\decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

Source: [decQuad.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L119) · [decBasic.c:2684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2684) · [decQuad.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L77) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2685) · [decBasic.c:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2686)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4187075ba1cd819e"></a>
## `decQuadNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next larger decFloat |
| `arg2` | `@const_decQuad` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextPlus`](../number.lm2#L5691):**

```lm2
number\decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

Source: [decQuad.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L120) · [decBasic.c:2727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2727) · [decQuad.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L78) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2728) · [decBasic.c:2729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2729)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b2ff677e0805733"></a>
## `decQuadNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next decFloat |
| `arg2` | `@const_decQuad` | is the decFloat to start with |
| `arg3` | `@const_decQuad` | is the decFloat to move toward |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextToward`](../number.lm2#L5569):**

```lm2
number\decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

Source: [decQuad.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L121) · [decBasic.c:2771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2771) · [decQuad.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L79) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2772) · [decBasic.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2773) · [decBasic.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2774)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6c0bc4e5740f232e"></a>
## `decQuadOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of ORing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadOr`](../number.lm2#L5577):**

```lm2
number\decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

Source: [decQuad.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L122) · [decBasic.c:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2836) · [decQuad.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L80) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2837) · [decBasic.c:2838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2838) · [decBasic.c:2839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_11128a84c094657f"></a>
## `decQuadPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized 0+df |
| `arg2` | `@const_decQuad` | is the decFloat to plus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadPlus`](../number.lm2#L5698):**

```lm2
number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

Source: [decQuad.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123) · [decBasic.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2868) · [decQuad.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L81) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2869) · [decBasic.c:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2870)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a844711870e55c8d"></a>
## `decQuadQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of quantizing dfl to match dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs), which sets the exponent |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadQuantize`](../number.lm2#L5585):**

```lm2
number\decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

Source: [decQuad.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L124) · [decBasic.c:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2890) · [decQuad.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L82) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2891) · [decBasic.c:2892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2892) · [decBasic.c:2893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L2893)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_588137a24a5c4945"></a>
## `decQuadRadix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadRadix ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadRadix`](../number.lm2#L6285):**

```lm2
number\decimal\decnumber\decQuadRadix(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decQuad.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L167) · [decCommon.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1140) · [decQuad.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L125) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_78bfe599f8e24bd5"></a>
## `decQuadReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the reduced decFloat |
| `arg2` | `@const_decQuad` | is the source decFloat |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadReduce`](../number.lm2#L5705):**

```lm2
number\decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

Source: [decQuad.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L125) · [decBasic.c:3179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3179) · [decQuad.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L83) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3180) · [decBasic.c:3181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_41aed78c9356a4bf"></a>
## `decQuadRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRemainder`](../number.lm2#L5593):**

```lm2
number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

Source: [decQuad.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126) · [decBasic.c:3219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3219) · [decQuad.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L84) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3220) · [decBasic.c:3221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3221) · [decBasic.c:3222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3222)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_38902307f5ef3adf"></a>
## `decQuadRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRemainderNear`](../number.lm2#L5601):**

```lm2
number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

Source: [decQuad.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127) · [decBasic.c:3235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3235) · [decQuad.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L85) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3236) · [decBasic.c:3237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3237) · [decBasic.c:3238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3238)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37b0235df8bc1f0f"></a>
## `decQuadRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination receiving the decimal value with its coefficient rotated. † |
| `arg2` | `@const_decQuad` | Decimal value whose coefficient digits are rotated; its sign and exponent are preserved. † |
| `arg3` | `@const_decQuad` | Integer decimal digit count: positive rotates left and negative rotates right. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRotate`](../number.lm2#L5609):**

```lm2
number\decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

Source: [decQuad.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L128) · [decBasic.c:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3268) · [decQuad.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L86) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7cb9e2645af1a6b7"></a>
## `decQuadSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg2` | `@const_decQuad` | is the second decFloat (rhs) |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadSameQuantum`](../number.lm2#L6173):**

```lm2
number\decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

Source: [decQuad.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L168) · [decBasic.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3322) · [decQuad.c:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L126) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3323)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf6f8a4e3440f72"></a>
## `decQuadScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving dfl times ten to the power dfr. † |
| `arg2` | `@const_decQuad` | Decimal value multiplied by a power of ten. † |
| `arg3` | `@const_decQuad` | Integer decimal exponent of the power of ten multiplying dfl. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadScaleB`](../number.lm2#L5617):**

```lm2
number\decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

Source: [decQuad.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L129) · [decBasic.c:3353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3353) · [decQuad.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L87) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e873aac6e620efdd"></a>
## `decQuadSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSetCoefficient`](../number.lm2#L5327):**

```lm2
number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decQuad.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086) · [decQuad.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L48) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1087) · [decCommon.c:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4d4ee9961f2b3304"></a>
## `decQuadSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSetExponent`](../number.lm2#L5742):**

```lm2
number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decQuad.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115) · [decQuad.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L49) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1116) · [decCommon.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ae02991fab6799dc"></a>
## `decQuadShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of shifting dfl |
| `arg2` | `@const_decQuad` | is the source decFloat to shift |
| `arg3` | `@const_decQuad` | is the count of digits to shift, an integer (with q=0) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadShift`](../number.lm2#L5625):**

```lm2
number\decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

Source: [decQuad.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L130) · [decBasic.c:3383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3383) · [decQuad.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L88) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3384) · [decBasic.c:3385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3385) · [decBasic.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3386)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_33473a4a5ecaf158"></a>
## `decQuadShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat to show |
| `arg2` | `const_char_ptr` | is a tag string displayed with the number |

```c
extern void decQuadShow ( const decQuad * , const char * )
```

**Native result:** `void`.

**Call shape [`decQuadShow`](../number.lm2#L3985):**

```lm2
number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decQuad.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151) · [decQuad.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L50) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8ce9940bce1ae040"></a>
## `decQuadSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of subtracting dfr from dfl: |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSubtract`](../number.lm2#L5633):**

```lm2
number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

Source: [decQuad.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131) · [decBasic.c:3450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3450) · [decQuad.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L89) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3451) · [decBasic.c:3452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3452) · [decBasic.c:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3453)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d4aabec026564d22"></a>
## `decQuadToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToBCD`](../number.lm2#L4060):**

```lm2
number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decQuad.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180) · [decQuad.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L51) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1181) · [decCommon.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37dde2db560afc79"></a>
## `decQuadToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decQuadToEngString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape [`decQuadToEngString`](../number.lm2#L3997):**

```lm2
number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decQuad.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212) · [decQuad.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L52) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b5dc7f8c8dc8a87"></a>
## `decQuadToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToInt32`](../number.lm2#L4017):**

```lm2
number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

Source: [decQuad.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96) · [decBasic.c:3488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3488) · [decQuad.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L53) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac8274b712698ae7"></a>
## `decQuadToInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToInt32Exact`](../number.lm2#L4024):**

```lm2
number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

Source: [decQuad.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97) · [decBasic.c:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3492) · [decQuad.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L54) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bba5e66210bf5b1c"></a>
## `decQuadToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object for the integral rounded value. † |
| `arg2` | `@const_decQuad` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadToIntegralExact`](../number.lm2#L5712):**

```lm2
number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

Source: [decQuad.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133) · [decBasic.c:3512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3512) · [decQuad.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L91) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7a3af058ae375a9d"></a>
## `decQuadToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object for the integral rounded value. † |
| `arg2` | `@const_decQuad` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg4` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadToIntegralValue`](../number.lm2#L5728):**

```lm2
number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

Source: [decQuad.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132) · [decBasic.c:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3508) · [decQuad.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L90) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_575d78feb4daf59f"></a>
## `decQuadToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToPacked`](../number.lm2#L4070):**

```lm2
number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decQuad.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443) · [decQuad.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L55) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1444) · [decCommon.c:1446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_418ecba25574ac32"></a>
## `decQuadToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decQuadToString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape [`decQuadToString`](../number.lm2#L4003):**

```lm2
number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decQuad.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491) · [decQuad.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L56) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82b8da62336bfa72"></a>
## `decQuadToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadToUInt32`](../number.lm2#L4037):**

```lm2
number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

Source: [decQuad.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100) · [decBasic.c:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3480) · [decQuad.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L57) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b7a12e2de3a5afd1"></a>
## `decQuadToUInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadToUInt32Exact`](../number.lm2#L4044):**

```lm2
number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

Source: [decQuad.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101) · [decBasic.c:3484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3484) · [decQuad.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L58) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_711a0c6df7239916"></a>
## `decQuadVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
extern const char * decQuadVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decQuadVersion`](../number.lm2#L6022):**

```lm2
number\decimal\decnumber\decQuadVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decQuad.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_461056df52e78387"></a>
## `decQuadXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of XORing dfl and dfr |
| `arg2` | `@const_decQuad` | is the first decFloat (lhs) |
| `arg3` | `@const_decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadXor`](../number.lm2#L5641):**

```lm2
number\decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

Source: [decQuad.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L134) · [decBasic.c:3519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3519) · [decQuad.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L92) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decBasic.c:3520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3520) · [decBasic.c:3521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3521) · [decBasic.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L3522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_eff61ca56b0e4818"></a>
## `decQuadZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadZero ( decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadZero`](../number.lm2#L6402):**

```lm2
number\decimal\decnumber\decQuadZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decQuad.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755) · [decQuad.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.c#L60) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_39c38906bbbe35dd"></a>
## `decShowNum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_bcdnum` | is the bcdnum to display |
| `arg2` | `const_char_ptr` | is a string to label the display |

```c
extern void decShowNum ( const bcdnum * , const char * )
```

Private generic (utility) routine

**Native result:** `void`.

**Call shape [`decShowNum`](../number.lm2#L3775):**

```lm2
number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1784)

Source: [decNumberLocal.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L352) · [decNumberLocal.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354) · [decCommon.c:1781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1781) · [decCommon.c:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1782)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf976dca26a472ef"></a>
## `decSingleFromBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )
```

Utilities (binary argument(s) or result, extractors, etc.)

**Native result:** `decSingle *`.

**Call shape [`decSingleFromBCD`](../number.lm2#L5832):**

```lm2
number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decSingle.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L56) · [decSingle.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57) · [decCommon.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L565) · [decSingle.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L45) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L566) · [decCommon.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L568) · [decCommon.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bcdf1cfccd7c656"></a>
## `decSingleFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromPacked`](../number.lm2#L5802):**

```lm2
number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decSingle.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651) · [decSingle.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L48) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L652) · [decCommon.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_602b65b8b50cf3a9"></a>
## `decSingleFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const_uint8_t_ptr` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromPackedChecked`](../number.lm2#L5812):**

```lm2
number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decSingle.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693) · [decSingle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L49) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L694) · [decCommon.c:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ad0fd95341f5dd91"></a>
## `decSingleFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const_char_ptr` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromString`](../number.lm2#L5769):**

```lm2
number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decSingle.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757) · [decSingle.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L50) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L759) · [decCommon.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_03a60060eb3b26b2"></a>
## `decSingleFromWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@const_decDouble` | is the decFloatWider format number which will be narrowed |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromWider`](../number.lm2#L5846):**

```lm2
number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

Source: [decSingle.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61) · [decCommon.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1007) · [decSingle.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L51) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1009) · [decCommon.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1010)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f93ff981eb41c900"></a>
## `decSingleGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleGetCoefficient`](../number.lm2#L4163):**

```lm2
number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decSingle.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047) · [decSingle.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L52) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8520f675cf5f8b55"></a>
## `decSingleGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleGetExponent ( const decSingle * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleGetExponent`](../number.lm2#L6295):**

```lm2
number\decimal\decnumber\decSingleGetExponent(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decSingle.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070) · [decSingle.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L53) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_795af580c465a8b8"></a>
## `decSingleRadix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decSingleRadix ( const decSingle * )
```

Non-computational

**Native result:** `uint32_t`.

**Call shape [`decSingleRadix`](../number.lm2#L6305):**

```lm2
number\decimal\decnumber\decSingleRadix(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decSingle.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L76) · [decSingle.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L77) · [decCommon.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1140) · [decSingle.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L63) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc20bf1a11dcc32e"></a>
## `decSingleSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const_uint8_t_ptr` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleSetCoefficient`](../number.lm2#L5784):**

```lm2
number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decSingle.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086) · [decSingle.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L54) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1087) · [decCommon.c:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19b6ab2c1f7a875d"></a>
## `decSingleSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleSetExponent`](../number.lm2#L5860):**

```lm2
number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decSingle.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115) · [decSingle.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L55) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1116) · [decCommon.c:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0eb08595f8565dbe"></a>
## `decSingleShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat to show |
| `arg2` | `const_char_ptr` | is a tag string displayed with the number |

```c
extern void decSingleShow ( const decSingle * , const char * )
```

**Native result:** `void`.

**Call shape [`decSingleShow`](../number.lm2#L4094):**

```lm2
number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decSingle.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151) · [decSingle.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L56) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0113dadab6370ce3"></a>
## `decSingleToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleToBCD`](../number.lm2#L4140):**

```lm2
number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decSingle.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180) · [decSingle.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L57) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1181) · [decCommon.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9559c02dfa211e84"></a>
## `decSingleToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decSingleToEngString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape [`decSingleToEngString`](../number.lm2#L4106):**

```lm2
number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decSingle.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212) · [decSingle.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L58) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_079be26c5df97cb1"></a>
## `decSingleToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleToPacked`](../number.lm2#L4150):**

```lm2
number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decSingle.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443) · [decSingle.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L59) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1444) · [decCommon.c:1446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2263f3ddd7255a59"></a>
## `decSingleToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decSingleToString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape [`decSingleToString`](../number.lm2#L4112):**

```lm2
number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decSingle.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491) · [decSingle.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L60) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a112334e94791ebc"></a>
## `decSingleToWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@decDouble` | is the decFloatWider format number which will be narrowed |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decSingleToWider ( const decSingle * , decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decSingleToWider`](../number.lm2#L4124):**

```lm2
number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

Source: [decSingle.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71) · [decCommon.c:1703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1703) · [decSingle.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L61) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decCommon.c:1705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1705)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d3220ab9fa421e28"></a>
## `decSingleVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
extern const char * decSingleVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decSingleVersion`](../number.lm2#L6027):**

```lm2
number\decimal\decnumber\decSingleVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decSingle.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_db5a651b988da88e"></a>
## `decSingleZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleZero ( decSingle * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleZero`](../number.lm2#L6412):**

```lm2
number\decimal\decnumber\decSingleZero(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decSingle.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72) · [decCommon.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1755) · [decSingle.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.c#L62) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b334bb507d58e49"></a>
## `decimal128Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | is the target (may be the same decimal128) |
| `arg2` | `@const_decimal128` | is the source decimal128 |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )
```

**Native result:** `decimal128 *`.

**Call shape [`decimal128Canonical`](../number.lm2#L5902):**

```lm2
number\decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-490)

Source: [decimal128.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L79) · [decimal128.c:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L486) · [decimal128.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L485)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_95431fe9de508da7"></a>
## `decimal128FromNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `@const_decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal128 *`.

**Call shape [`decimal128FromNumber`](../number.lm2#L5890):**

```lm2
number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-74)

Source: [decimal128.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L72) · [decimal128.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73) · [decimal128.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L74) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decimal128.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L61) · [decimal128.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L62)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c38a5d3b10539a7b"></a>
## `decimal128FromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const_char_ptr` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal128 *`.

**Call shape [`decimal128FromString`](../number.lm2#L5875):**

```lm2
number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-451)

Source: [decimal128.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L67) · [decimal128.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68) · [decimal128.c:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L451) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_adc44cfb9b739ddd"></a>
## `decimal128IsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal128` | is the source decimal128 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal128IsCanonical ( const decimal128 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape [`decimal128IsCanonical`](../number.lm2#L6316):**

```lm2
number\decimal\decnumber\decimal128IsCanonical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-473)

Source: [decimal128.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L77) · [decimal128.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L78) · [decimal128.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b9586f949d78839a"></a>
## `decimal128ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal128` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal128ToEngString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal128ToEngString`](../number.lm2#L4175):**

```lm2
number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

Source: [decimal128.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70) · [decimal128.c:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L269) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91a0d1217b142049"></a>
## `decimal128ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal128` | is the source decimal128 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal128ToNumber`](../number.lm2#L4193):**

```lm2
number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-189)

Source: [decimal128.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75) · [decimal128.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L185) · [decimal128.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L186)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e2f2e264928b8e15"></a>
## `decimal128ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal128` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal128ToString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal128ToString`](../number.lm2#L4181):**

```lm2
number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal128.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

Source: [decimal128.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69) · [decimal128.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L276) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_541414a139afa667"></a>
## `decimal32Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | is the target (may be the same decimal32) |
| `arg2` | `@const_decimal32` | is the source decimal32 |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )
```

**Native result:** `decimal32 *`.

**Call shape [`decimal32Canonical`](../number.lm2#L5944):**

```lm2
number\decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-417)

Source: [decimal32.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L79) · [decimal32.c:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L413) · [decimal32.c:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L412)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0efa4c72367f9cdb"></a>
## `decimal32FromNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `@const_decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal32 *`.

**Call shape [`decimal32FromNumber`](../number.lm2#L5932):**

```lm2
number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-74)

Source: [decimal32.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L72) · [decimal32.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73) · [decimal32.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L74) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decimal32.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L61) · [decimal32.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L62)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5a7e94343a976f3"></a>
## `decimal32FromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const_char_ptr` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal32 *`.

**Call shape [`decimal32FromString`](../number.lm2#L5917):**

```lm2
number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-378)

Source: [decimal32.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L67) · [decimal32.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68) · [decimal32.c:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L378) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a5b88abb3794986"></a>
## `decimal32IsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal32` | is the source decimal32 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal32IsCanonical ( const decimal32 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape [`decimal32IsCanonical`](../number.lm2#L6327):**

```lm2
number\decimal\decnumber\decimal32IsCanonical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-400)

Source: [decimal32.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L77) · [decimal32.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L78) · [decimal32.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L396)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a14a53fe85953cb"></a>
## `decimal32ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal32` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal32ToEngString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal32ToEngString`](../number.lm2#L4205):**

```lm2
number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

Source: [decimal32.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70) · [decimal32.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L240) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8efa091a8ee2e453"></a>
## `decimal32ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal32` | is the source decimal32 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal32ToNumber`](../number.lm2#L4223):**

```lm2
number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-179)

Source: [decimal32.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75) · [decimal32.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L175) · [decimal32.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c2831c7d932e9b11"></a>
## `decimal32ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal32` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal32ToString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal32ToString`](../number.lm2#L4211):**

```lm2
number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal32.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

Source: [decimal32.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69) · [decimal32.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L247) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f744584c0028e24c"></a>
## `decimal64Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | is the target (may be the same decimal64) |
| `arg2` | `@const_decimal64` | is the source decimal64 |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )
```

**Native result:** `decimal64 *`.

**Call shape [`decimal64Canonical`](../number.lm2#L5986):**

```lm2
number\decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-479)

Source: [decimal64.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L81) · [decimal64.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L475) · [decimal64.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L474)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4aafd1953b532f3b"></a>
## `decimal64FromNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `@const_decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )
```

decNumber conversions

**Native result:** `decimal64 *`.

**Call shape [`decimal64FromNumber`](../number.lm2#L5974):**

```lm2
number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-80)

Source: [decimal64.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L74) · [decimal64.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75) · [decimal64.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L80) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1) · [decimal64.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L67) · [decimal64.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L68)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9dbe4699655c028c"></a>
## `decimal64FromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const_char_ptr` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )
```

String conversions

**Native result:** `decimal64 *`.

**Call shape [`decimal64FromString`](../number.lm2#L5959):**

```lm2
number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-439)

Source: [decimal64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L69) · [decimal64.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70) · [decimal64.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L439) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9c772766a00cc46f"></a>
## `decimal64IsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal64` | is the source decimal64 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal64IsCanonical ( const decimal64 * )
```

Format-dependent utilities

**Native result:** `uint32_t`.

**Call shape [`decimal64IsCanonical`](../number.lm2#L6338):**

```lm2
number\decimal\decnumber\decimal64IsCanonical(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-462)

Source: [decimal64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L79) · [decimal64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L80) · [decimal64.c:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L458)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bcceacd8f4e689f9"></a>
## `decimal64ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal64` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal64ToEngString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal64ToEngString`](../number.lm2#L4235):**

```lm2
number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

Source: [decimal64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72) · [decimal64.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L285) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2a15a16da9f5038a"></a>
## `decimal64ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal64` | is the source decimal64 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal64ToNumber`](../number.lm2#L4253):**

```lm2
number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-206)

Source: [decimal64.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77) · [decimal64.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L202) · [decimal64.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f18520962ce3fbbc"></a>
## `decimal64ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_decimal64` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal64ToString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal64ToString`](../number.lm2#L4241):**

```lm2
number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decimal64.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

Source: [decimal64.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71) · [decimal64.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L292) · [decNumberLocal.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)
