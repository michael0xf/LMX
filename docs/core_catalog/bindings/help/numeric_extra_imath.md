# numeric_extra:imath — method reference

Pinned source version: `snapshot b7271d046214`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_ceb94e7caef29233"></a>
## `MP_ALLOC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
static inline mp_size MP_ALLOC ( mp_int Z )
```

**Native result:** `mp_size`.

**Call shape [`MP_ALLOC`](../number.lm2#L776):**

```lm2
number\bigint\imath\MP_ALLOC(input_Z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67)

Source: [imath.h:67](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_ALLOC](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67)


<a id="method-capi_6c029f92d5d97c0f"></a>
## `MP_DENOM_P`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
static inline mp_int MP_DENOM_P ( mp_rat Q )
```

Return a pointer to the denominator.

**Native result:** `mp_int`.

**Call shape [`MP_DENOM_P`](../number.lm2#L1146):**

```lm2
number\bigint\imath\MP_DENOM_P(input_Q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47)

Source: [imrat.h:46](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L46) · [imrat.h:47](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_DENOM_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)


<a id="method-capi_cf43fab1583f7689"></a>
## `MP_DIGITS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `@mp_digit`.

```c
static inline mp_digit * MP_DIGITS ( mp_int Z )
```

**Native result:** `mp_digit *`.

**Call shape [`MP_DIGITS`](../number.lm2#L790):**

```lm2
number\bigint\imath\MP_DIGITS(input_Z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66)

Source: [imath.h:66](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_DIGITS](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66)


<a id="method-capi_2066ad8a01c5a038"></a>
## `MP_NUMER_P`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
static inline mp_int MP_NUMER_P ( mp_rat Q )
```

Return a pointer to the numerator.

**Native result:** `mp_int`.

**Call shape [`MP_NUMER_P`](../number.lm2#L1152):**

```lm2
number\bigint\imath\MP_NUMER_P(input_Q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44)

Source: [imrat.h:43](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L43) · [imrat.h:44](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_NUMER_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)


<a id="method-capi_0241d12befccdc4d"></a>
## `MP_SIGN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_sign`.

```c
static inline mp_sign MP_SIGN ( mp_int Z )
```

**Native result:** `mp_sign`.

**Call shape [`MP_SIGN`](../number.lm2#L767):**

```lm2
number\bigint\imath\MP_SIGN(input_Z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69)

Source: [imath.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_SIGN](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69)


<a id="method-capi_8259ec6d432ff155"></a>
## `MP_USED`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
static inline mp_size MP_USED ( mp_int Z )
```

**Native result:** `mp_size`.

**Call shape [`MP_USED`](../number.lm2#L781):**

```lm2
number\bigint\imath\MP_USED(input_Z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68)

Source: [imath.h:68](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_USED](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68)


<a id="method-capi_61613ec43d1f13c1"></a>
## `mp_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `mp_result` | Imath result/status code to describe. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mp_error_string ( mp_result res )
```

Returns a pointer to a brief, human-readable, zero-terminated string describing `res`. The returned string is statically allocated and must not be freed by the caller.

**Native result:** `const char *`.

**Call shape [`mp_error_string`](../number.lm2#L1363):**

```lm2
number\bigint\imath\mp_error_string(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1630)

Source: [imath.h:414](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L414) · [imath.h:417](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_error_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)


<a id="method-capi_31a805f6f25f2a2e"></a>
## `mp_int_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_abs ( mp_int a , mp_int c )
```

Sets `c` to the absolute value of `a`.

**Native result:** `mp_result`.

**Call shape [`mp_int_abs`](../number.lm2#L948):**

```lm2
number\bigint\imath\mp_int_abs(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-476)

Source: [imath.h:159](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L159) · [imath.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)


<a id="method-capi_8c73713c543b2e41"></a>
## `mp_int_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_add ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the sum of `a` and `b`.

**Native result:** `mp_result`.

**Call shape [`mp_int_add`](../number.lm2#L843):**

```lm2
number\bigint\imath\mp_int_add(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-497)

Source: [imath.h:165](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L165) · [imath.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)


<a id="method-capi_6c32e66a4cd2e18c"></a>
## `mp_int_add_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer addend. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_add_value ( mp_int a , mp_small value , mp_int c )
```

Sets `c` to the sum of `a` and `value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_add_value`](../number.lm2#L165):**

```lm2
number\bigint\imath\mp_int_add_value(input_a input_value input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-554)

Source: [imath.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L168) · [imath.h:169](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_add_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)


<a id="method-capi_5d2ffadd6783e2b3"></a>
## `mp_int_alloc`

### Arguments

No arguments.

**LMX result type:** `mp_int`.

```c
mp_int mp_int_alloc ( void )
```

Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

**Native result:** `mp_int`.

**Call shape [`mp_int_alloc`](../number.lm2#L1443):**

```lm2
number\bigint\imath\mp_int_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [imath.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-338)

Source: [imath.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L117) · [imath.h:119](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)


<a id="method-capi_4d775b35e5bd191f"></a>
## `mp_int_binary_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_binary_len ( mp_int z )
```

Returns the number of bytes to represent `z` in 2's complement binary.

**Native result:** `mp_size`.

**Call shape [`mp_int_binary_len`](../number.lm2#L1075):**

```lm2
number\bigint\imath\mp_int_binary_len(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1584)

Source: [imath.h:391](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L391) · [imath.h:392](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_binary_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)


<a id="method-capi_f6555e5f00705415"></a>
## `mp_int_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_clear ( mp_int z )
```

Releases the storage used by `z`.

**Native result:** `void`.

**Call shape [`mp_int_clear`](../number.lm2#L1112):**

```lm2
number\bigint\imath\mp_int_clear(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-419)

Source: [imath.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L142) · [imath.h:143](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)


<a id="method-capi_28ef9e3874b200d0"></a>
## `mp_int_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare ( mp_int a , mp_int b )
```

Returns the comparator of `a` and `b`.

**Native result:** `int`.

**Call shape [`mp_int_compare`](../number.lm2#L821):**

```lm2
number\bigint\imath\mp_int_compare(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-939)

Source: [imath.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L232) · [imath.h:233](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)


<a id="method-capi_58741ae668a8c73a"></a>
## `mp_int_compare_unsigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare_unsigned ( mp_int a , mp_int b )
```

Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

**Native result:** `int`.

**Call shape [`mp_int_compare_unsigned`](../number.lm2#L829):**

```lm2
number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-960)

Source: [imath.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L235) · [imath.h:237](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)


<a id="method-capi_ed591dcb02fc1dd1"></a>
## `mp_int_compare_uvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uv` | `mp_usmall` | Native integer compared against the multiprecision value. † |

**LMX result type:** `int`.

```c
int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )
```

Returns the comparator of `z` and the unsigned value `uv`.

**Native result:** `int`.

**Call shape [`mp_int_compare_uvalue`](../number.lm2#L286):**

```lm2
number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-991)

Source: [imath.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L245) · [imath.h:246](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)


<a id="method-capi_49f432690079a7f5"></a>
## `mp_int_compare_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `v` | `mp_small` | Native integer compared against the multiprecision value. † |

**LMX result type:** `int`.

```c
int mp_int_compare_value ( mp_int z , mp_small v )
```

Returns the comparator of `z` and the signed value `v`.

**Native result:** `int`.

**Call shape [`mp_int_compare_value`](../number.lm2#L136):**

```lm2
number\bigint\imath\mp_int_compare_value(input_z input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-978)

Source: [imath.h:242](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L242) · [imath.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)


<a id="method-capi_c005a5e48cc4df6e"></a>
## `mp_int_compare_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare_zero ( mp_int z )
```

Returns the comparator of `z` and zero.

**Native result:** `int`.

**Call shape [`mp_int_compare_zero`](../number.lm2#L1049):**

```lm2
number\bigint\imath\mp_int_compare_zero(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-966)

Source: [imath.h:239](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L239) · [imath.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)


<a id="method-capi_d243b2a5a275e3e0"></a>
## `mp_int_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_copy ( mp_int a , mp_int c )
```

Replaces the value of `c` with a copy of the value of `a`. No new memory is allocated unless `a` has more significant digits than `c` has allocated.

**Native result:** `mp_result`.

**Call shape [`mp_int_copy`](../number.lm2#L956):**

```lm2
number\bigint\imath\mp_int_copy(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-436)

Source: [imath.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L149) · [imath.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)


<a id="method-capi_4035b2b0b90684c3"></a>
## `mp_int_count_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_count_bits ( mp_int z )
```

Returns the number of significant bits in `z`.

**Native result:** `mp_size`.

**Call shape [`mp_int_count_bits`](../number.lm2#L1081):**

```lm2
number\bigint\imath\mp_int_count_bits(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1524)

Source: [imath.h:368](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L368) · [imath.h:369](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_count_bits](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)


<a id="method-capi_c4a5d88c5d657b33"></a>
## `mp_int_default_precision`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndigits` | `mp_size` | Default allocation precision measured in internal digits. † |

```c
void mp_int_default_precision ( mp_size ndigits )
```

Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`. Allocations are rounded up to multiples of this value. `MP_DEFAULT_PREC` is the default value. Requires `ndigits > 0`.

**Native result:** `void`.

**Call shape [`mp_int_default_precision`](../number.lm2#L1405):**

```lm2
number\bigint\imath\mp_int_default_precision(input_ndigits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-158)

Source: [imath.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L90) · [imath.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_default_precision](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)


<a id="method-capi_31417285b56fcab7"></a>
## `mp_int_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div ( mp_int a , mp_int b , mp_int q , mp_int r )
```

Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= |r| < |b|`. Division by powers of 2 is detected and handled efficiently.

Either of `q` or `r` may be NULL, but not both, and `q` and `r` may not
point to the same value.

**Native result:** `mp_result`.

**Call shape [`mp_int_div`](../number.lm2#L936):**

```lm2
number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-734)

Source: [imath.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L189) · [imath.h:195](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)


<a id="method-capi_3f3907bcb31b2ee0"></a>
## `mp_int_div_pow2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `p2` | `mp_small` | Binary exponent of the power-of-two multiplier or divisor. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div_pow2 ( mp_int a , mp_small p2 , mp_int q , mp_int r )
```

Sets `q` and `r` to the quotient and remainder of `a / 2^p2`. This is a special case for division by powers of two that is more efficient than using ordinary division. Note that `mp_int_div()` will automatically handle this case, this function is for cases where you have only the exponent.

**Native result:** `mp_result`.

**Call shape [`mp_int_div_pow2`](../number.lm2#L223):**

```lm2
number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-850)

Source: [imath.h:202](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L202) · [imath.h:206](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)


<a id="method-capi_226aaceb3fbbdfe0"></a>
## `mp_int_div_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer divisor or modulus. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `@mp_small` | Destination for the native integer remainder. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div_value ( mp_int a , mp_small value , mp_int q , mp_small * r )
```

Sets `q` and `*r` to the quotient and remainder of `a / value`. Division by powers of 2 is detected and handled efficiently. The remainder is pinned to `0 <= *r < b`. Either of `q` or `r` may be NULL.

**Native result:** `mp_result`.

**Call shape [`mp_int_div_value`](../number.lm2#L258):**

```lm2
number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-836)

Source: [imath.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L197) · [imath.h:200](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)


<a id="method-capi_931e35ff38e82c55"></a>
## `mp_int_divisible_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `v` | `mp_small` | Native integer divisor used for the divisibility test. † |

**LMX result type:** `native_bool`.

```c
bool mp_int_divisible_value ( mp_int a , mp_small v )
```

Reports whether `a` is divisible by `v`.

**Native result:** `bool`.

**Call shape [`mp_int_divisible_value`](../number.lm2#L105):**

```lm2
number\bigint\imath\mp_int_divisible_value(input_a input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1291)

Source: [imath.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L248) · [imath.h:249](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_divisible_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)


<a id="method-capi_0cd46d6c9fb571c6"></a>
## `mp_int_egcd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `x` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `y` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_egcd ( mp_int a , mp_int b , mp_int c , mp_int x , mp_int y )
```

Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.

It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
and `b` are both zero.

This is the binary GCD algorithm again, but this time we keep track of the
elementary matrix operations as we go, so we can get values x and y
satisfying c = ax + by.

**Native result:** `mp_result`.

**Call shape [`mp_int_egcd`](../number.lm2#L902):**

```lm2
number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1175)

Source: [imath.c:1171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1171) · [imath.h:291](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L291) · [imath.h:296](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_egcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296)


<a id="method-capi_f662a9524940e68c"></a>
## `mp_int_expt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt ( mp_int a , mp_small b , mp_int c )
```

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_expt`](../number.lm2#L195):**

```lm2
number\bigint\imath\mp_int_expt(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-865)

Source: [imath.h:213](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L213) · [imath.h:215](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)


<a id="method-capi_c1beb035c3b8a404"></a>
## `mp_int_expt_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt_full ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE`) if `b < 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_expt_full`](../number.lm2#L851):**

```lm2
number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-913)

Source: [imath.h:221](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L221) · [imath.h:223](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt_full](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)


<a id="method-capi_3797a1aa9e1d36b9"></a>
## `mp_int_expt_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_small` | Native integer base raised to b. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt_value ( mp_small a , mp_small b , mp_int c )
```

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_expt_value`](../number.lm2#L737):**

```lm2
number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-889)

Source: [imath.h:217](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L217) · [imath.h:219](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)


<a id="method-capi_e364ac30c62b8c42"></a>
## `mp_int_exptmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod ( mp_int a , mp_int b , mp_int m , mp_int c )
```

Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod`](../number.lm2#L919):**

```lm2
number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1001)

Source: [imath.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L255) · [imath.h:257](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)


<a id="method-capi_b2ba632e27016e7a"></a>
## `mp_int_exptmod_bvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `mp_small` | Native integer base of the modular exponentiation. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_bvalue ( mp_small value , mp_int b , mp_int m , mp_int c )
```

Sets `c` to the value of `value` raised to the `b` power, modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_bvalue`](../number.lm2#L722):**

```lm2
number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1039)

Source: [imath.h:263](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L263) · [imath.h:265](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_bvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)


<a id="method-capi_1310bc4b8815a33e"></a>
## `mp_int_exptmod_evalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer exponent of the modular exponentiation. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_evalue ( mp_int a , mp_small value , mp_int m , mp_int c )
```

Sets `c` to the value of `a` raised to the `value` power, modulo `m`. It returns `MP_RANGE` if `value < 0` or `MP_UNDEF` if `m == 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_evalue`](../number.lm2#L240):**

```lm2
number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1030)

Source: [imath.h:259](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L259) · [imath.h:261](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_evalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)


<a id="method-capi_fea09f096e2b1d49"></a>
## `mp_int_exptmod_known`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `mu` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_known ( mp_int a , mp_int b , mp_int m , mp_int mu , mp_int c )
```

Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.

It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_known`](../number.lm2#L809):**

```lm2
number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1048)

Source: [imath.h:267](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L267) · [imath.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_known](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)


<a id="method-capi_1c6d156e5ad62687"></a>
## `mp_int_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_free ( mp_int z )
```

Releases the storage used by `z` and also `z` itself. This should only be used for `z` allocated by `mp_int_alloc()`.

**Native result:** `void`.

**Call shape [`mp_int_free`](../number.lm2#L1119):**

```lm2
number\bigint\imath\mp_int_free(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-429)

Source: [imath.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L145) · [imath.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)


<a id="method-capi_f23ac49ce2bca728"></a>
## `mp_int_gcd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_gcd ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the greatest common divisor of `a` and `b`.

It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
and `b` are both zero.

Binary GCD algorithm due to Josef Stein, 1961

**Native result:** `mp_result`.

**Call shape [`mp_int_gcd`](../number.lm2#L859):**

```lm2
number\bigint\imath\mp_int_gcd(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1114)

Source: [imath.c:1113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1113) · [imath.h:285](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L285) · [imath.h:289](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_gcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289)


<a id="method-capi_9cd02ab70e1ad721"></a>
## `mp_int_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init ( mp_int z )
```

Initializes `z` with 1-digit precision and sets it to zero. This function cannot fail unless `z == NULL`.

**Native result:** `mp_result`.

**Call shape [`mp_int_init`](../number.lm2#L1065):**

```lm2
number\bigint\imath\mp_int_init(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-326)

Source: [imath.h:113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L113) · [imath.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)


<a id="method-capi_70ec603aec211b81"></a>
## `mp_int_init_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `old` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_copy ( mp_int z , mp_int old )
```

Initializes `z` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

**Native result:** `mp_result`.

**Call shape [`mp_int_init_copy`](../number.lm2#L1039):**

```lm2
number\bigint\imath\mp_int_init_copy(input_z input_old)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-368)

Source: [imath.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L126) · [imath.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)


<a id="method-capi_59bd4bcdd34f3bda"></a>
## `mp_int_init_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_size ( mp_int z , mp_size prec )
```

Initializes `z` with at least `prec` digits of storage, and sets it to zero. If `prec` is zero, the default precision is used. In either case the size is rounded up to the nearest multiple of the word size.

**Native result:** `mp_result`.

**Call shape [`mp_int_init_size`](../number.lm2#L25):**

```lm2
number\bigint\imath\mp_int_init_size(input_z input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-346)

Source: [imath.h:121](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L121) · [imath.h:124](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)


<a id="method-capi_5508fc498619a890"></a>
## `mp_int_init_uvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uvalue` | `mp_usmall` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )
```

Initializes `z` to the specified unsigned `value` at default precision.

**Native result:** `mp_result`.

**Call shape [`mp_int_init_uvalue`](../number.lm2#L298):**

```lm2
number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-395)

Source: [imath.h:133](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L133) · [imath.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)


<a id="method-capi_b56e9ea04452b660"></a>
## `mp_int_init_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_value ( mp_int z , mp_small value )
```

Initializes `z` to the specified signed `value` at default precision.

**Native result:** `mp_result`.

**Call shape [`mp_int_init_value`](../number.lm2#L117):**

```lm2
number\bigint\imath\mp_int_init_value(input_z input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-387)

Source: [imath.h:130](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L130) · [imath.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)


<a id="method-capi_bfef9b59978f030f"></a>
## `mp_int_invmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_invmod ( mp_int a , mp_int m , mp_int c )
```

Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists. The least non-negative representative of the congruence class is computed.

It returns `MP_UNDEF` if the inverse does not exist, or `MP_RANGE` if `a ==
0` or `m <= 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_invmod`](../number.lm2#L1004):**

```lm2
number\bigint\imath\mp_int_invmod(input_a input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1082)

Source: [imath.h:278](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L278) · [imath.h:283](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_invmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)


<a id="method-capi_c2a6fddac5e7cdd7"></a>
## `mp_int_is_even`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `native_bool`.

```c
static inline bool mp_int_is_even ( mp_int z )
```

Reports whether `z` is even, having remainder 0 when divided by 2.

**Native result:** `bool`.

**Call shape [`mp_int_is_even`](../number.lm2#L1097):**

```lm2
number\bigint\imath\mp_int_is_even(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111)

Source: [imath.h:110](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L110) · [imath.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_even](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)


<a id="method-capi_dfac7ebaa3ab30bf"></a>
## `mp_int_is_odd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `native_bool`.

```c
static inline bool mp_int_is_odd ( mp_int z )
```

Reports whether `z` is odd, having remainder 1 when divided by 2.

**Native result:** `bool`.

**Call shape [`mp_int_is_odd`](../number.lm2#L1103):**

```lm2
number\bigint\imath\mp_int_is_odd(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108)

Source: [imath.h:107](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L107) · [imath.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_odd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)


<a id="method-capi_c6478bccac6c5fc4"></a>
## `mp_int_is_pow2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_is_pow2 ( mp_int z )
```

Returns `k >= 0` such that `z` is `2^k`, if such a `k` exists. If no such `k` exists, the function returns -1.

**Native result:** `int`.

**Call shape [`mp_int_is_pow2`](../number.lm2#L1055):**

```lm2
number\bigint\imath\mp_int_is_pow2(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1300)

Source: [imath.h:251](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L251) · [imath.h:253](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)


<a id="method-capi_24fc9dc031de6058"></a>
## `mp_int_lcm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_lcm ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the least common multiple of `a` and `b`.

It returns `MP_UNDEF` if the LCM is undefined, such as for example if `a`
and `b` are both zero.

**Native result:** `mp_result`.

**Call shape [`mp_int_lcm`](../number.lm2#L867):**

```lm2
number\bigint\imath\mp_int_lcm(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1272)

Source: [imath.h:298](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L298) · [imath.h:302](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_lcm](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)


<a id="method-capi_f872e5d5283e216b"></a>
## `mp_int_mod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mod ( mp_int a , mp_int m , mp_int c )
```

Sets `c` to the remainder of `a / m`. It returns `MP_UNDEF` if `m == 0`, or `MP_RANGE` if `m < 0` . Otherwise the remainder is pinned to `0 <= c < m`.

**Native result:** `mp_result`.

**Call shape [`mp_int_mod`](../number.lm2#L1013):**

```lm2
number\bigint\imath\mp_int_mod(input_a input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-819)

Source: [imath.h:208](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L208) · [imath.h:211](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)


<a id="method-capi_17ed5bf29462926b"></a>
## `mp_int_mod_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer divisor or modulus. † |
| `r` | `@mp_small` | Destination for the native integer remainder. † |

**LMX result type:** `mp_result`.

```c
static inline mp_result mp_int_mod_value ( mp_int a , mp_small value , mp_small * r )
```

Sets `*r` to the remainder of `a / value`. The remainder is pinned to `0 <= r < value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_mod_value`](../number.lm2#L273):**

```lm2
number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228)

Source: [imath.h:225](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L225) · [imath.h:228](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mod_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)


<a id="method-capi_d66396d4601772dd"></a>
## `mp_int_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the product of `a` and `b`.

**Native result:** `mp_result`.

**Call shape [`mp_int_mul`](../number.lm2#L875):**

```lm2
number\bigint\imath\mp_int_mul(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-625)

Source: [imath.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L177) · [imath.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)


<a id="method-capi_e60f0ab22992d195"></a>
## `mp_int_mul_pow2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `p2` | `mp_small` | Binary exponent of the power-of-two multiplier or divisor. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul_pow2 ( mp_int a , mp_small p2 , mp_int c )
```

Sets `c` to the product of `a` and `2^p2`. Requires `p2 >= 0`.

**Native result:** `mp_result`.

**Call shape [`mp_int_mul_pow2`](../number.lm2#L151):**

```lm2
number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-684)

Source: [imath.h:183](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L183) · [imath.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)


<a id="method-capi_8d09e862e98daecd"></a>
## `mp_int_mul_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer multiplier. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul_value ( mp_int a , mp_small value , mp_int c )
```

Sets `c` to the product of `a` and `value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_mul_value`](../number.lm2#L173):**

```lm2
number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-675)

Source: [imath.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L180) · [imath.h:181](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)


<a id="method-capi_b52ac918d1653fb7"></a>
## `mp_int_multiply_threshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndigits` | `mp_size` | Internal-digit threshold between schoolbook and Karatsuba multiplication. † |

```c
void mp_int_multiply_threshold ( mp_size ndigits )
```

Sets the number of digits below which multiplication will use the standard quadratic "schoolbook" multiplication algorithm rather than Karatsuba-Ofman. Requires `ndigits >= sizeof(mp_word)`.

**Native result:** `void`.

**Call shape [`mp_int_multiply_threshold`](../number.lm2#L1412):**

```lm2
number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-166)

Source: [imath.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L96) · [imath.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_multiply_threshold](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)


<a id="method-capi_ba2bc2199161c812"></a>
## `mp_int_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_neg ( mp_int a , mp_int c )
```

Sets `c` to the additive inverse (negation) of `a`.

**Native result:** `mp_result`.

**Call shape [`mp_int_neg`](../number.lm2#L963):**

```lm2
number\bigint\imath\mp_int_neg(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-486)

Source: [imath.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L162) · [imath.h:163](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)


<a id="method-capi_d847595ac8c9ac00"></a>
## `mp_int_read_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Source bytes of the signed two's-complement or unsigned integer representation. † |
| `len` | `int` | Number of source representation bytes. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_binary ( mp_int z , unsigned char * buf , int len )
```

Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` may be overwritten during processing, although they will be restored when the function returns.

**Native result:** `mp_result`.

**Call shape [`mp_int_read_binary`](../number.lm2#L349):**

```lm2
number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1555)

Source: [imath.h:386](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L386) · [imath.h:389](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)


<a id="method-capi_d6d75c8af1de6e1a"></a>
## `mp_int_read_cstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )
```

Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
sign flag. Processing stops when a NUL or any other character out of range
for a digit in the given radix is encountered.

If the whole string was consumed, `MP_OK` is returned; otherwise
`MP_TRUNC`. is returned. If `end` is not NULL, `*end` is set to point to
the first unconsumed byte of the input string (the NUL byte if the whole
string was consumed). This emulates the behavior of the standard C
`strtol()` function.

Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Call shape [`mp_int_read_cstring`](../number.lm2#L74):**

```lm2
number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1471)

Source: [imath.h:350](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L350) · [imath.h:366](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)


<a id="method-capi_84623b25606c0555"></a>
## `mp_int_read_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )
```

Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
sign flag. Processing stops when a NUL or any other character out of range
for a digit in the given radix is encountered.

If the whole string was consumed, `MP_OK` is returned; otherwise
`MP_TRUNC`. is returned.

Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Read zero-terminated string into z

**Native result:** `mp_result`.

**Call shape [`mp_int_read_string`](../number.lm2#L55):**

```lm2
number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1467)

Source: [imath.c:1466](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1466) · [imath.h:335](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L335) · [imath.h:348](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348)


<a id="method-capi_0ed53a411b8f7a17"></a>
## `mp_int_read_unsigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Source bytes of the signed two's-complement or unsigned integer representation. † |
| `len` | `int` | Number of source representation bytes. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_unsigned ( mp_int z , unsigned char * buf , int len )
```

Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` are not modified during processing.

**Native result:** `mp_result`.

**Call shape [`mp_int_read_unsigned`](../number.lm2#L358):**

```lm2
number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1606)

Source: [imath.h:405](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L405) · [imath.h:408](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)


<a id="method-capi_9bfc475f99818b9b"></a>
## `mp_int_redux_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_redux_const ( mp_int m , mp_int c )
```

Sets `c` to the reduction constant for Barrett reduction by modulus `m`. Requires that `c` and `m` point to distinct locations.

**Native result:** `mp_result`.

**Call shape [`mp_int_redux_const`](../number.lm2#L1026):**

```lm2
number\bigint\imath\mp_int_redux_const(input_m input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1076)

Source: [imath.h:274](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L274) · [imath.h:276](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_redux_const](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)


<a id="method-capi_d4756115fe9df6f5"></a>
## `mp_int_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_small` | Positive degree of the integer root. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_root ( mp_int a , mp_small b , mp_int c )
```

Sets `c` to the greatest integer not less than the `b`th root of `a`, using Newton's root-finding algorithm. It returns `MP_UNDEF` if `a < 0` and `b` is even.

Implementation of Newton's root finding method, based loosely on a patch
contributed by Hal Finkel <half@halssoftware.com>
modified by M. J. Fromberger.

**Native result:** `mp_result`.

**Call shape [`mp_int_root`](../number.lm2#L204):**

```lm2
number\bigint\imath\mp_int_root(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1310)

Source: [imath.c:1306](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1306) · [imath.h:304](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L304) · [imath.h:307](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_root](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307)


<a id="method-capi_f9108b91d68b06c1"></a>
## `mp_int_set_uvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uvalue` | `mp_usmall` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )
```

Sets `z` to the value of the specified unsigned `value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_set_uvalue`](../number.lm2#L305):**

```lm2
number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-411)

Source: [imath.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L139) · [imath.h:140](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)


<a id="method-capi_2717fa8493ff6241"></a>
## `mp_int_set_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_set_value ( mp_int z , mp_small value )
```

Sets `z` to the value of the specified signed `value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_set_value`](../number.lm2#L124):**

```lm2
number\bigint\imath\mp_int_set_value(input_z input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-403)

Source: [imath.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L136) · [imath.h:137](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)


<a id="method-capi_b82de3fe9268837b"></a>
## `mp_int_sqr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sqr ( mp_int a , mp_int c )
```

Sets `c` to the square of `a`.

**Native result:** `mp_result`.

**Call shape [`mp_int_sqr`](../number.lm2#L970):**

```lm2
number\bigint\imath\mp_int_sqr(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-697)

Source: [imath.h:186](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L186) · [imath.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sqr](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)


<a id="method-capi_329d8178587c8d73"></a>
## `mp_int_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )
```

Sets `c` to the greatest integer not less than the square root of `a`. This is a special case of `mp_int_root()`.

**Native result:** `mp_result`.

**Call shape [`mp_int_sqrt`](../number.lm2#L978):**

```lm2
number\bigint\imath\mp_int_sqrt(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312)

Source: [imath.h:309](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L309) · [imath.h:312](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sqrt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)


<a id="method-capi_b80bee1c7d2efbfd"></a>
## `mp_int_string_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_string_len ( mp_int z , mp_size radix )
```

Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_size`.

**Call shape [`mp_int_string_len`](../number.lm2#L38):**

```lm2
number\bigint\imath\mp_int_string_len(input_z input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1454)

Source: [imath.h:330](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L330) · [imath.h:333](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)


<a id="method-capi_e6f519e77770ae96"></a>
## `mp_int_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sub ( mp_int a , mp_int b , mp_int c )
```

Sets `c` to the difference of `a` less `b`.

**Native result:** `mp_result`.

**Call shape [`mp_int_sub`](../number.lm2#L883):**

```lm2
number\bigint\imath\mp_int_sub(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-563)

Source: [imath.h:171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L171) · [imath.h:172](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)


<a id="method-capi_d3be7e16a782a2e5"></a>
## `mp_int_sub_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer subtrahend. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sub_value ( mp_int a , mp_small value , mp_int c )
```

Sets `c` to the difference of `a` less `value`.

**Native result:** `mp_result`.

**Call shape [`mp_int_sub_value`](../number.lm2#L181):**

```lm2
number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-616)

Source: [imath.h:174](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L174) · [imath.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sub_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)


<a id="method-capi_eb88df08dc4c6244"></a>
## `mp_int_swap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_swap ( mp_int a , mp_int c )
```

Swaps the values and storage between `a` and `c`.

**Native result:** `void`.

**Call shape [`mp_int_swap`](../number.lm2#L989):**

```lm2
number\bigint\imath\mp_int_swap(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-456)

Source: [imath.h:153](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L153) · [imath.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_swap](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)


<a id="method-capi_286a280fb38ca646"></a>
## `mp_int_to_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Destination buffer for the binary integer representation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_binary ( mp_int z , unsigned char * buf , int limit )
```

Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of buf will be effectively garbage, as the function uses the buffer as scratch space.

The binary representation of `z` is in base-256 with digits ordered from
most significant to least significant (network byte ordering).  The
high-order bit of the first byte is set for negative values, clear for
non-negative values.

As a result, non-negative values will be padded with a leading zero byte if
the high-order byte of the base-256 magnitude is set.  This extra byte is
accounted for by the `mp_int_binary_len()` function.

**Native result:** `mp_result`.

**Call shape [`mp_int_to_binary`](../number.lm2#L374):**

```lm2
number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1542)

Source: [imath.h:371](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L371) · [imath.h:384](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)


<a id="method-capi_473f2adc8e8f2f24"></a>
## `mp_int_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `out` | `@mp_small` | Destination for the converted native integer. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_int ( mp_int z , mp_small * out )
```

Returns `MP_OK` if `z` is representable as `mp_small`, else `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

**Native result:** `mp_result`.

**Call shape [`mp_int_to_int`](../number.lm2#L319):**

```lm2
number\bigint\imath\mp_int_to_int(input_z input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1357)

Source: [imath.h:314](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L314) · [imath.h:316](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)


<a id="method-capi_68fcae8ec425509c"></a>
## `mp_int_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_string ( mp_int z , mp_size radix , char * str , int limit )
```

Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value. A leading `-` is used to indicate a negative value.

Returns `MP_TRUNC` if `limit` was to small to write all of `z`.
Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Call shape [`mp_int_to_string`](../number.lm2#L92):**

```lm2
number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1405)

Source: [imath.h:322](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L322) · [imath.h:328](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)


<a id="method-capi_369b5a6d6e82f4f4"></a>
## `mp_int_to_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `out` | `@mp_usmall` | Destination for the converted native integer. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )
```

Returns `MP_OK` if `z` is representable as `mp_usmall`, or `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

**Native result:** `mp_result`.

**Call shape [`mp_int_to_uint`](../number.lm2#L333):**

```lm2
number\bigint\imath\mp_int_to_uint(input_z input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1381)

Source: [imath.h:318](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L318) · [imath.h:320](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_uint](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)


<a id="method-capi_46528c690621ca17"></a>
## `mp_int_to_unsigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Destination buffer for the binary integer representation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_unsigned ( mp_int z , unsigned char * buf , int limit )
```

Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`. The sign of `z` is ignored, but `z` is not modified. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of `buf` will be effectively garbage, as the function uses the buffer as scratch space during conversion.

The binary representation of `z` is in base-256 with digits ordered from
most significant to least significant (network byte ordering).

**Native result:** `mp_result`.

**Call shape [`mp_int_to_unsigned`](../number.lm2#L385):**

```lm2
number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1598)

Source: [imath.h:394](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L394) · [imath.h:403](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)


<a id="method-capi_c824387efddb610e"></a>
## `mp_int_unsigned_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_unsigned_len ( mp_int z )
```

Returns the number of bytes required to represent `z` as an unsigned binary value in base 256.

**Native result:** `mp_size`.

**Call shape [`mp_int_unsigned_len`](../number.lm2#L1087):**

```lm2
number\bigint\imath\mp_int_unsigned_len(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1624)

Source: [imath.h:410](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L410) · [imath.h:412](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_unsigned_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)


<a id="method-capi_b795f89fa70a50ac"></a>
## `mp_int_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_zero ( mp_int z )
```

Sets `z` to zero. The allocated storage of `z` is not changed.

**Native result:** `void`.

**Call shape [`mp_int_zero`](../number.lm2#L1125):**

```lm2
number\bigint\imath\mp_int_zero(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imath.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-468)

Source: [imath.h:156](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L156) · [imath.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)


<a id="method-capi_f07f86521bc86108"></a>
## `mp_rat_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_abs ( mp_rat a , mp_rat c )
```

Sets `c` to the absolute value of `a`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_abs`](../number.lm2#L1222):**

```lm2
number\bigint\imath\mp_rat_abs(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-197)

Source: [imrat.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L128) · [imrat.h:129](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)


<a id="method-capi_c4eb05351ba24690"></a>
## `mp_rat_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_add ( mp_rat a , mp_rat b , mp_rat c )
```

Sets `c` to the sum of `a` and `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_add`](../number.lm2#L1186):**

```lm2
number\bigint\imath\mp_rat_add(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-239)

Source: [imrat.h:138](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L138) · [imrat.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)


<a id="method-capi_b23fb5c0f7f1da01"></a>
## `mp_rat_add_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_add_int ( mp_rat a , mp_int b , mp_rat c )
```

Sets `c` to the sum of `a` and integer `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_add_int`](../number.lm2#L436):**

```lm2
number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-291)

Source: [imrat.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L151) · [imrat.h:152](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_add_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)


<a id="method-capi_6f86228b28f84d07"></a>
## `mp_rat_alloc`

### Arguments

No arguments.

**LMX result type:** `mp_rat`.

```c
mp_rat mp_rat_alloc ( void )
```

Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

**Native result:** `mp_rat`.

**Call shape [`mp_rat_alloc`](../number.lm2#L1453):**

```lm2
number\bigint\imath\mp_rat_alloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [imrat.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-61)

Source: [imrat.h:61](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L61) · [imrat.h:63](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)


<a id="method-capi_30bff19178cfebf1"></a>
## `mp_rat_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_clear ( mp_rat r )
```

Releases the storage used by `r`.

**Native result:** `void`.

**Call shape [`mp_rat_clear`](../number.lm2#L1328):**

```lm2
number\bigint\imath\mp_rat_clear(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-154)

Source: [imrat.h:98](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L98) · [imrat.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)


<a id="method-capi_6f1c6f444a15142b"></a>
## `mp_rat_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare ( mp_rat a , mp_rat b )
```

Returns the comparator of `a` and `b`.

**Native result:** `int`.

**Call shape [`mp_rat_compare`](../number.lm2#L1164):**

```lm2
number\bigint\imath\mp_rat_compare(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-400)

Source: [imrat.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L177) · [imrat.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)


<a id="method-capi_24fed9fa4d24941e"></a>
## `mp_rat_compare_unsigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )
```

Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

**Native result:** `int`.

**Call shape [`mp_rat_compare_unsigned`](../number.lm2#L1172):**

```lm2
number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-422)

Source: [imrat.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L180) · [imrat.h:182](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)


<a id="method-capi_a1086fd046ebdd7c"></a>
## `mp_rat_compare_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `n` | `mp_small` | Native integer numerator of the rational value. † |
| `d` | `mp_small` | Native integer denominator of the rational value. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_value ( mp_rat r , mp_small n , mp_small d )
```

Returns the comparator of `r` and the signed ratio `n / d`. It returns `MP_UNDEF` if `d` is zero.

**Native result:** `int`.

**Call shape [`mp_rat_compare_value`](../number.lm2#L672):**

```lm2
number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-454)

Source: [imrat.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L187) · [imrat.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)


<a id="method-capi_2cd1b46b20b44186"></a>
## `mp_rat_compare_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_zero ( mp_rat r )
```

Returns the comparator of `r` and zero.

**Native result:** `int`.

**Call shape [`mp_rat_compare_zero`](../number.lm2#L1267):**

```lm2
number\bigint\imath\mp_rat_compare_zero(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-452)

Source: [imrat.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L184) · [imrat.h:185](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)


<a id="method-capi_7a4fc3b0b31d2e1c"></a>
## `mp_rat_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_copy ( mp_rat a , mp_rat c )
```

Sets `c` to a copy of the value of `a`. No new memory is allocated unless a term of `a` has more significant digits than the corresponding term of `c` has allocated.

**Native result:** `mp_result`.

**Call shape [`mp_rat_copy`](../number.lm2#L1230):**

```lm2
number\bigint\imath\mp_rat_copy(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-181)

Source: [imrat.h:120](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L120) · [imrat.h:123](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)


<a id="method-capi_936f8596980e70a6"></a>
## `mp_rat_decimal_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_rat_decimal_len ( mp_rat r , mp_size radix , mp_size prec )
```

Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`. The buffer size estimate may slightly exceed the actual required capacity.

**Native result:** `mp_size`.

**Call shape [`mp_rat_decimal_len`](../number.lm2#L585):**

```lm2
number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-642)

Source: [imrat.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L240) · [imrat.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_decimal_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)


<a id="method-capi_895d13f9d2c85fec"></a>
## `mp_rat_decompose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `ipart` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `fpart` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_decompose ( mp_rat r , mp_int ipart , mp_rat fpart )
```

Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`. If `r < 0` then the signs of `ipart` and `fpart` will also be negative, unless they are zero.

At least one of `ipart` and `fpart` must be non-NULL.
If `ipart` is NULL the integer part is discarded.
If `fpart` is NULL, the fractional part is discarded.

**Native result:** `mp_result`.

**Call shape [`mp_rat_decompose`](../number.lm2#L475):**

```lm2
number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-359)

Source: [imrat.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L168) · [imrat.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_decompose](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)


<a id="method-capi_b8554b551bafdefc"></a>
## `mp_rat_denom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_denom ( mp_rat r , mp_int z )
```

Sets `z` to a copy of the denominator of `r`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_denom`](../number.lm2#L398):**

```lm2
number\bigint\imath\mp_rat_denom(input_r input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-173)

Source: [imrat.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L111) · [imrat.h:112](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_denom](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)


<a id="method-capi_da4c46ca09d72adc"></a>
## `mp_rat_denom_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
mp_int mp_rat_denom_ref ( mp_rat r )
```

Returns a pointer to the denominator of `r`.

**Native result:** `mp_int`.

**Call shape [`mp_rat_denom_ref`](../number.lm2#L1277):**

```lm2
number\bigint\imath\mp_rat_denom_ref(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-177)

Source: [imrat.h:114](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L114) · [imrat.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_denom_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)


<a id="method-capi_2b90c0fcb939a8b5"></a>
## `mp_rat_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_div ( mp_rat a , mp_rat b , mp_rat c )
```

Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_div`](../number.lm2#L1194):**

```lm2
number\bigint\imath\mp_rat_div(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-263)

Source: [imrat.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L147) · [imrat.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)


<a id="method-capi_7756f6525637e8ac"></a>
## `mp_rat_div_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_div_int ( mp_rat a , mp_int b , mp_rat c )
```

Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_div_int`](../number.lm2#L444):**

```lm2
number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-324)

Source: [imrat.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L160) · [imrat.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_div_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)


<a id="method-capi_6f728d6bf0d2ed23"></a>
## `mp_rat_expt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_expt ( mp_rat a , mp_small b , mp_rat c )
```

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_expt`](../number.lm2#L642):**

```lm2
number\bigint\imath\mp_rat_expt(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-340)

Source: [imrat.h:164](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L164) · [imrat.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)


<a id="method-capi_3b6f7a46509d55ae"></a>
## `mp_rat_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_free ( mp_rat r )
```

Releases the storage used by `r` and also `r` itself. This should only be used for `r` allocated by `mp_rat_alloc()`.

**Native result:** `void`.

**Call shape [`mp_rat_free`](../number.lm2#L1335):**

```lm2
number\bigint\imath\mp_rat_free(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-159)

Source: [imrat.h:101](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L101) · [imrat.h:103](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)


<a id="method-capi_207f48dc405c5b5b"></a>
## `mp_rat_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init ( mp_rat r )
```

Initializes `r` with 1-digit precision and sets it to zero. This function cannot fail unless `r` is NULL.

**Native result:** `mp_result`.

**Call shape [`mp_rat_init`](../number.lm2#L1293):**

```lm2
number\bigint\imath\mp_rat_init(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-49)

Source: [imrat.h:57](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L57) · [imrat.h:59](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)


<a id="method-capi_b8a62edcae53a666"></a>
## `mp_rat_init_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `old` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )
```

Initializes `r` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

**Native result:** `mp_result`.

**Call shape [`mp_rat_init_copy`](../number.lm2#L1257):**

```lm2
number\bigint\imath\mp_rat_init_copy(input_r input_old)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-90)

Source: [imrat.h:78](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L78) · [imrat.h:80](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)


<a id="method-capi_99022c396b0b89b3"></a>
## `mp_rat_init_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `n_prec` | `mp_size` | Initial internal-digit capacity for the numerator or denominator, respectively. † |
| `d_prec` | `mp_size` | Initial internal-digit capacity for the numerator or denominator, respectively. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init_size ( mp_rat r , mp_size n_prec , mp_size d_prec )
```

Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.

If either precision is zero, the default precision is used, rounded up to
the nearest word size.

**Native result:** `mp_result`.

**Call shape [`mp_rat_init_size`](../number.lm2#L570):**

```lm2
number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-76)

Source: [imrat.h:71](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L71) · [imrat.h:76](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)


<a id="method-capi_18774102c75c9d7c"></a>
## `mp_rat_is_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `native_bool`.

```c
bool mp_rat_is_integer ( mp_rat r )
```

Reports whether `r` is an integer, having canonical denominator 1.

**Native result:** `bool`.

**Call shape [`mp_rat_is_integer`](../number.lm2#L1319):**

```lm2
number\bigint\imath\mp_rat_is_integer(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-473)

Source: [imrat.h:191](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L191) · [imrat.h:192](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_is_integer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)


<a id="method-capi_a803704972e074a1"></a>
## `mp_rat_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_mul ( mp_rat a , mp_rat b , mp_rat c )
```

Sets `c` to the product of `a` and `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_mul`](../number.lm2#L1202):**

```lm2
number\bigint\imath\mp_rat_mul(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-247)

Source: [imrat.h:144](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L144) · [imrat.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)


<a id="method-capi_9105874e25186fd0"></a>
## `mp_rat_mul_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_mul_int ( mp_rat a , mp_int b , mp_rat c )
```

Sets `c` to the product of `a` and integer `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_mul_int`](../number.lm2#L452):**

```lm2
number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-311)

Source: [imrat.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L157) · [imrat.h:158](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_mul_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)


<a id="method-capi_00a85e93572b2406"></a>
## `mp_rat_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_neg ( mp_rat a , mp_rat c )
```

Sets `c` to the absolute value of `a`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_neg`](../number.lm2#L1237):**

```lm2
number\bigint\imath\mp_rat_neg(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-208)

Source: [imrat.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L131) · [imrat.h:132](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)


<a id="method-capi_e08e388871cc6a1d"></a>
## `mp_rat_numer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_numer ( mp_rat r , mp_int z )
```

Sets `z` to a copy of the numerator of `r`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_numer`](../number.lm2#L405):**

```lm2
number\bigint\imath\mp_rat_numer(input_r input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-167)

Source: [imrat.h:105](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L105) · [imrat.h:106](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_numer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)


<a id="method-capi_34578fcb3935d52c"></a>
## `mp_rat_numer_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
mp_int mp_rat_numer_ref ( mp_rat r )
```

Returns a pointer to the numerator of `r`.

**Native result:** `mp_int`.

**Call shape [`mp_rat_numer_ref`](../number.lm2#L1283):**

```lm2
number\bigint\imath\mp_rat_numer_ref(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-171)

Source: [imrat.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L108) · [imrat.h:109](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_numer_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)


<a id="method-capi_6324c619a1c48b7e"></a>
## `mp_rat_read_cdecimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_cdecimal`](../number.lm2#L533):**

```lm2
number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-721)

Source: [imrat.h:277](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L277) · [imrat.h:282](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_cdecimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)


<a id="method-capi_f1a0b5ecc56967b4"></a>
## `mp_rat_read_cstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_cstring`](../number.lm2#L544):**

```lm2
number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-659)

Source: [imrat.h:250](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L250) · [imrat.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)


<a id="method-capi_b693b785233c4072"></a>
## `mp_rat_read_decimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )
```

Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_decimal`](../number.lm2#L505):**

```lm2
number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-717)

Source: [imrat.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L272) · [imrat.h:275](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)


<a id="method-capi_5e217f5e6e1ed70a"></a>
## `mp_rat_read_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )
```

Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_string`](../number.lm2#L514):**

```lm2
number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-655)

Source: [imrat.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L245) · [imrat.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)


<a id="method-capi_c21089cb931a2c21"></a>
## `mp_rat_read_ustring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Sets `r` to the value represented by a zero-terminated string `str` having one of the following formats, each with an optional leading sign flag:

n         : integer format, e.g. "123"
n/d       : ratio format, e.g., "-12/5"
z.ffff    : decimal format, e.g., "1.627"

It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not
NULL then `*end` is set to point to the first unconsumed character in the
string, after parsing.

Read a string and figure out what format it's in.  The radix may be supplied
as zero to use "default" behaviour.

This function will accept either a/b notation or decimal notation.

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_ustring`](../number.lm2#L554):**

```lm2
number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-702)

Source: [imrat.c:697](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.c#L697) · [imrat.h:258](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L258) · [imrat.h:269](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_ustring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269)


<a id="method-capi_093edffecb5608ac"></a>
## `mp_rat_recip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_recip ( mp_rat a , mp_rat c )
```

Sets `c` to the reciprocal of `a` if the reciprocal is defined. It returns `MP_UNDEF` if `a` is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_recip`](../number.lm2#L1244):**

```lm2
number\bigint\imath\mp_rat_recip(input_a input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-219)

Source: [imrat.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L134) · [imrat.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_recip](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)


<a id="method-capi_6729cd18774009a5"></a>
## `mp_rat_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_reduce ( mp_rat r )
```

Reduces `r` in-place to lowest terms and canonical form.

Zero is represented as 0/1, one as 1/1, and signs are adjusted so that the
sign of the value is carried by the numerator.

**Native result:** `mp_result`.

**Call shape [`mp_rat_reduce`](../number.lm2#L1299):**

```lm2
number\bigint\imath\mp_rat_reduce(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-74)

Source: [imrat.h:65](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L65) · [imrat.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_reduce](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)


<a id="method-capi_1c8f971181dceefa"></a>
## `mp_rat_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `denom` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set ( mp_rat r , mp_int numer , mp_int denom )
```

Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

At least one of `numer` and `denom` must be non-NULL.
If `numer` is NULL, the value of `r` is set to 1 / `denom`.
If `denom` is NULL, the value of `r` is set to `numer` / 1.

**Native result:** `mp_result`.

**Call shape [`mp_rat_set`](../number.lm2#L421):**

```lm2
number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-102)

Source: [imrat.h:82](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L82) · [imrat.h:88](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)


<a id="method-capi_3b166587f8914a12"></a>
## `mp_rat_set_uvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_usmall` | Native integer numerator of the rational value. † |
| `denom` | `mp_usmall` | Native integer denominator of the rational value. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set_uvalue ( mp_rat r , mp_usmall numer , mp_usmall denom )
```

Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`. It returns `MP_UNDEF` if `denom` is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_set_uvalue`](../number.lm2#L688):**

```lm2
number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-139)

Source: [imrat.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L94) · [imrat.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)


<a id="method-capi_bb4bf10c19d0be68"></a>
## `mp_rat_set_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_small` | Native integer numerator of the rational value. † |
| `denom` | `mp_small` | Native integer denominator of the rational value. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set_value ( mp_rat r , mp_small numer , mp_small denom )
```

Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

**Native result:** `mp_result`.

**Call shape [`mp_rat_set_value`](../number.lm2#L658):**

```lm2
number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-124)

Source: [imrat.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L90) · [imrat.h:92](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)


<a id="method-capi_a4bd8d6caacebd86"></a>
## `mp_rat_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_sign`.

```c
mp_sign mp_rat_sign ( mp_rat r )
```

Reports the sign of `r`.

**Native result:** `mp_sign`.

**Call shape [`mp_rat_sign`](../number.lm2#L1309):**

```lm2
number\bigint\imath\mp_rat_sign(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-179)

Source: [imrat.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L117) · [imrat.h:118](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sign](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)


<a id="method-capi_399cc43d1c10239e"></a>
## `mp_rat_string_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_rat_string_len ( mp_rat r , mp_size radix )
```

Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_size`.

**Call shape [`mp_rat_string_len`](../number.lm2#L489):**

```lm2
number\bigint\imath\mp_rat_string_len(input_r input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-626)

Source: [imrat.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L235) · [imrat.h:238](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)


<a id="method-capi_9c2acb0d119e956d"></a>
## `mp_rat_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_sub ( mp_rat a , mp_rat b , mp_rat c )
```

Sets `c` to the difference of `a` less `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_sub`](../number.lm2#L1210):**

```lm2
number\bigint\imath\mp_rat_sub(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-243)

Source: [imrat.h:141](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L141) · [imrat.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)


<a id="method-capi_46f5bce4b1b8dd63"></a>
## `mp_rat_sub_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_sub_int ( mp_rat a , mp_int b , mp_rat c )
```

Sets `c` to the difference of `a` less integer `b`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_sub_int`](../number.lm2#L460):**

```lm2
number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-301)

Source: [imrat.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L154) · [imrat.h:155](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sub_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)


<a id="method-capi_d9b61b5273142beb"></a>
## `mp_rat_to_decimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |
| `round` | `mp_round_mode` | Rounding policy for limiting the fractional output precision. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_decimal ( mp_rat r , mp_size radix , mp_size prec , mp_round_mode round , char * str , int limit )
```

Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer. It generates `prec` digits of precision, and requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Ratios usually must be rounded when they are being converted for output as
a decimal value.  There are four rounding modes currently supported:

MP_ROUND_DOWN
Truncates the value toward zero.
Example:  12.009 to 2dp becomes 12.00

MP_ROUND_UP
Rounds the value away from zero:
Example:  12.001 to 2dp becomes 12.01, but
12.000 to 2dp remains 12.00

MP_ROUND_HALF_DOWN
Rounds the value to nearest digit, half goes toward zero.
Example:  12.005 to 2dp becomes 12.00, but
12.006 to 2dp becomes 12.01

MP_ROUND_HALF_UP
Rounds the value to nearest digit, half rounds upward.
Example:  12.005 to 2dp becomes 12.01, but
12.004 to 2dp becomes 12.00

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_decimal`](../number.lm2#L608):**

```lm2
number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-514)

Source: [imrat.h:205](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L205) · [imrat.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)


<a id="method-capi_70ad8bb14b39f78a"></a>
## `mp_rat_to_ints`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `num` | `@mp_small` | Destination for the converted native numerator or denominator, respectively. † |
| `den` | `@mp_small` | Destination for the converted native numerator or denominator, respectively. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_ints ( mp_rat r , mp_small * num , mp_small * den )
```

Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`. It returns `MP_RANGE` if either cannot be so represented.

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_ints`](../number.lm2#L704):**

```lm2
number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-477)

Source: [imrat.h:194](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L194) · [imrat.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_ints](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)


<a id="method-capi_b1d2133d4906fdef"></a>
## `mp_rat_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_string ( mp_rat r , mp_size radix , char * str , int limit )
```

Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`. The output of the numerator includes a sign flag if `r` is negative. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_string`](../number.lm2#L627):**

```lm2
number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-488)

Source: [imrat.h:199](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L199) · [imrat.h:203](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)


<a id="method-capi_6b770423b24a6e73"></a>
## `mp_rat_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_zero ( mp_rat r )
```

Sets `r` to zero. The allocated storage of `r` is not changed.

**Native result:** `void`.

**Call shape [`mp_rat_zero`](../number.lm2#L1341):**

```lm2
number\bigint\imath\mp_rat_zero(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [imrat.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-192)

Source: [imrat.h:125](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L125) · [imrat.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)
