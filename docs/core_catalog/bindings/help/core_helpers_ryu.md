# core_helpers:ryu — method reference

Pinned source version: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_11025e2f6345f24a"></a>
## `d2exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |

**LMX result type:** `@char`.

```c
char * d2exp ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Call shape [`d2exp`](../text.lm2#L8178):**

```lm2
text\ryu\d2exp(input_d input_precision)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)


<a id="method-capi_77ce8f061c5aaffe"></a>
## `d2exp_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |
| `result` | `@char` | — |

```c
void d2exp_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Call shape [`d2exp_buffered`](../text.lm2#L8217):**

```lm2
text\ryu\d2exp_buffered(input_d input_precision input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)


<a id="method-capi_cdbcbe22a8a84fae"></a>
## `d2exp_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |
| `result` | `@char` | — |

**LMX result type:** `int`.

```c
int d2exp_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Call shape [`d2exp_buffered_n`](../text.lm2#L8198):**

```lm2
text\ryu\d2exp_buffered_n(input_d input_precision input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)


<a id="method-capi_b5fb26a82ffe72f5"></a>
## `d2fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |

**LMX result type:** `@char`.

```c
char * d2fixed ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Call shape [`d2fixed`](../text.lm2#L8184):**

```lm2
text\ryu\d2fixed(input_d input_precision)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)


<a id="method-capi_72fc51554d93895d"></a>
## `d2fixed_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |
| `result` | `@char` | — |

```c
void d2fixed_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Call shape [`d2fixed_buffered`](../text.lm2#L8224):**

```lm2
text\ryu\d2fixed_buffered(input_d input_precision input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)


<a id="method-capi_186a896bcd88ac05"></a>
## `d2fixed_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | — |
| `precision` | `uint32_t` | — |
| `result` | `@char` | — |

**LMX result type:** `int`.

```c
int d2fixed_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Call shape [`d2fixed_buffered_n`](../text.lm2#L8205):**

```lm2
text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)


<a id="method-capi_fd0a3185c5797f11"></a>
## `d2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | — |

**LMX result type:** `@char`.

```c
char * d2s ( double f )
```

**Native result:** `char *`.

**Call shape [`d2s`](../text.lm2#L8134):**

```lm2
text\ryu\d2s(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)


<a id="method-capi_ff5cc0f5708b61df"></a>
## `d2s_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | — |
| `result` | `@char` | — |

```c
void d2s_buffered ( double f , char * result )
```

**Native result:** `void`.

**Call shape [`d2s_buffered`](../text.lm2#L8166):**

```lm2
text\ryu\d2s_buffered(input_f input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)


<a id="method-capi_03546f11cfae0158"></a>
## `d2s_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | — |
| `result` | `@char` | — |

**LMX result type:** `int`.

```c
int d2s_buffered_n ( double f , char * result )
```

**Native result:** `int`.

**Call shape [`d2s_buffered_n`](../text.lm2#L8156):**

```lm2
text\ryu\d2s_buffered_n(input_f input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)


<a id="method-capi_21c07d03e1e746aa"></a>
## `f2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | — |

**LMX result type:** `@char`.

```c
char * f2s ( float f )
```

**Native result:** `char *`.

**Call shape [`f2s`](../text.lm2#L8144):**

```lm2
text\ryu\f2s(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)


<a id="method-capi_8caf7ed9e43a3908"></a>
## `f2s_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | — |
| `result` | `@char` | — |

```c
void f2s_buffered ( float f , char * result )
```

**Native result:** `void`.

**Call shape [`f2s_buffered`](../text.lm2#L8246):**

```lm2
text\ryu\f2s_buffered(input_f input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)


<a id="method-capi_f03718d55ca214de"></a>
## `f2s_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | — |
| `result` | `@char` | — |

**LMX result type:** `int`.

```c
int f2s_buffered_n ( float f , char * result )
```

**Native result:** `int`.

**Call shape [`f2s_buffered_n`](../text.lm2#L8236):**

```lm2
text\ryu\f2s_buffered_n(input_f input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)
