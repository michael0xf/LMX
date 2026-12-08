# netsurf_extra:libwapcaplet — method reference

Pinned source version: `0.4.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_6ed903f5d6d05d4f"></a>
## `lwc_intern_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Pointer to the start of the string to intern. |
| `slen` | `size_t` | Length of the string in characters. (Not including any terminators) |
| `ret` | `@@lwc_string` | Pointer to ::lwc_string pointer to fill out. |

**LMX result type:** `lwc_error`.

```c
extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )
```

Intern a string.

Take a copy of the string data referred to by `s` and `slen` and
intern it.  The resulting ::lwc_string can be used for simple and
caseless comparisons by ::lwc_string_isequal and
::lwc_string_caseless_isequal respectively.

**Result:** Result of operation, if not OK then the value pointed
to by `ret` will not be valid.

note: The memory pointed to by `s` is not referenced by the result.
note: If the string was already present, its reference count is
incremented rather than allocating more memory.

note: The returned string is currently NULL-terminated but this
will not necessarily be the case in future.  Try not to rely
on it.

**Call shape [`lwc_intern_string`](../text.lm2#L3945):**

```lm2
text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libwapcaplet.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-143)

Source: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_intern_string](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)


<a id="method-capi_6572edc5705ca087"></a>
## `lwc_intern_substring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | String to acquire substring from. |
| `ssoffset` | `size_t` | Substring offset into `str.` |
| `sslen` | `size_t` | Substring length. |
| `ret` | `@@lwc_string` | Pointer to pointer to ::lwc_string to fill out. |

**LMX result type:** `lwc_error`.

```c
extern lwc_error lwc_intern_substring ( lwc_string * str , size_t ssoffset , size_t sslen , lwc_string * * ret )
```

Intern a substring.

Intern a subsequence of the provided ::lwc_string.

**Result:** Result of operation, if not OK then the value
pointed to by `ret` will not be valid.

**Call shape [`lwc_intern_substring`](../text.lm2#L4019):**

```lm2
text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libwapcaplet.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-152)

Source: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_intern_substring](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)


<a id="method-capi_e1a5f51567a009c5"></a>
## `lwc_iterate_strings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `lwc_iteration_callback_fn` | The callback to give the string to. |
| `pw` | `@` | The private word for the callback. |

```c
extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )
```

Iterate the context and return every string in it.

If there are no strings found in the context, then this has the
side effect of removing the global context which will reduce the
chances of false-positives on leak checkers.

* Iteration ***

**Native result:** `void`.

**Call shape [`lwc_iterate_strings`](../text.lm2#L3957):**

```lm2
text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libwapcaplet.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-270)

Source: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323) · [libwapcaplet.h:333](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_iterate_strings](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)


<a id="method-capi_7995c4ac604c4f7b"></a>
## `lwc_string_caseless_hash_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to get caseless hash value for. |
| `hash` | `@lwc_hash` | A pointer to a hash value to be filled out with the result. |

**LMX result type:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )
```

Retrieve a hash value for the caseless content of the string.

**Result:** Result of operation, if not ok then value pointed to by `ret` will
not be valid.

**Call shape [`lwc_string_caseless_hash_value`](../text.lm2#L3971):**

```lm2
text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-308)

Source: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_caseless_hash_value](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)


<a id="method-capi_f546403665630b2b"></a>
## `lwc_string_caseless_isequal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `@lwc_string` | The first string in the comparison. |
| `str2` | `@lwc_string` | The second string in the comparison. |
| `ret` | `@native_bool` | A pointer to a boolean to be filled out with the result. |

**LMX result type:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_isequal ( lwc_string * str1 , lwc_string * str2 , bool * ret )
```

Check if two interned strings are case-insensitively equal.

**Result:** Result of operation, if not ok then value pointed to by `ret` will
not be valid.

**Call shape [`lwc_string_caseless_isequal`](../text.lm2#L3987):**

```lm2
text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-243)

Source: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_caseless_isequal](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)


<a id="method-capi_5c3711198e4ab1eb"></a>
## `lwc_string_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to unref. |

```c
extern void lwc_string_destroy ( lwc_string * str )
```

Destroy an unreffed lwc_string.

This destroys an lwc_string whose reference count indicates that it should be.

**Native result:** `void`.

**Call shape [`lwc_string_destroy`](../text.lm2#L4040):**

```lm2
text\libwapcaplet\lwc_string_destroy(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libwapcaplet.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-187)

Source: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_destroy](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)


<a id="method-capi_2f48884dda930af0"></a>
## `lwc_string_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to create another reference to. |

**LMX result type:** `@lwc_string`.

```c
static inline lwc_string * lwc_string_ref ( lwc_string * str )
```

Increment the reference count on an lwc_string.

This increases the reference count on the given string. You should
use this when copying a string pointer into a persistent data
structure.

**Result:** The string pointer to use in your new data structure.

note: Use this if copying the string and intending both sides to retain
ownership.

**Upstream example:**

```c
  myobject->str = lwc_string_ref(myparent->str);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`lwc_string_ref`](../text.lm2#L4031):**

```lm2
text\libwapcaplet\lwc_string_ref(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-140)

Source: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_ref](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)


<a id="method-capi_f0ca87d2c53bdd5c"></a>
## `lwc_string_tolower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | String to create lowercase string from. |
| `ret` | `@@lwc_string` | Pointer to ::lwc_string pointer to fill out. |

**LMX result type:** `lwc_error`.

```c
extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )
```

Optain a lowercased lwc_string from given lwc_string.

**Result:** Result of operation, if not OK then the value pointed
to by `ret` will not be valid.

**Call shape [`lwc_string_tolower`](../text.lm2#L4001):**

```lm2
text\libwapcaplet\lwc_string_tolower(input_str input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libwapcaplet.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-168)

Source: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_tolower](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)
