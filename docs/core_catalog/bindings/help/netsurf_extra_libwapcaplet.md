# netsurf_extra:libwapcaplet — method reference

Pinned source version: `0.4.3`. License: MIT.

<a id="example"></a>
## LMX example · `lwc_intern_string`

Supply the three bytes `LMX` and a null pointer slot. Interning lets equal names reuse a shared string.

```lm2
SharedName:
    const: @char: letters
    @@text\libwapcaplet\lwc_string: result
    return: text\libwapcaplet\lwc_error
    run:
        size_t: length := 3
        return: text\libwapcaplet\lwc_intern_string(letters length result)
```

Status 0 indicates that `result` holds a string reference. Release it with `lwc_string_unref` when finished.

[`lwc_intern_string`](#method-capi_6ed903f5d6d05d4f)

## Practical examples

- [Compare interned names](#scenario-more_data_wapcaplet_intern)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_6ed903f5d6d05d4f"></a>
## `lwc_intern_string`

Intern a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Pointer to the start of the string to intern. |
| `slen` | `size_t` | Length of the string in characters. (Not including any terminators) |
| `ret` | `@@lwc_string` | Pointer to ::lwc_string pointer to fill out. |

**LMX result type:** `lwc_error`.

```c
extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )
```

**Result:** Result of operation, if not OK then the value pointed
to by `ret` will not be valid.

**Call shape [`lwc_intern_string`](../text.lm2#L3900):**

```lm2
text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Take a copy of the string data referred to by `s` and `slen` and
intern it.  The resulting ::lwc_string can be used for simple and
caseless comparisons by ::lwc_string_isequal and
::lwc_string_caseless_isequal respectively.

note: The memory pointed to by `s` is not referenced by the result.
note: If the string was already present, its reference count is
incremented rather than allocating more memory.

note: The returned string is currently NULL-terminated but this
will not necessarily be the case in future.  Try not to rely
on it.

</details>

**C implementation:** [libwapcaplet.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-143)

Source: [libwapcaplet.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-67) · [LMX adapter: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3889) · [libwapcaplet.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-90) · [LMX adapter: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3889)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:90 (libwapcaplet: lwc_intern_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-90) · [LMX adapter: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3889)

<a id="scenario-more_data_wapcaplet_intern"></a>
**Compare interned names**

Interning stores equal strings in a shared entry. Obtain two color names and one COLOR name, then compare the names without case sensitivity.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libwapcaplet.lm2"

WapcapletIntern:
    return: int
    run:
        @text\libwapcaplet\lwc_string: first
        @text\libwapcaplet\lwc_string: again
        @text\libwapcaplet\lwc_string: upper
        native_bool: equal := false
        Standard\assert(text\lwc_intern_string("color", 5, @first) = WapcapletNative\lwc_error_ok())
        Standard\assert(text\lwc_intern_string("color", 5, @again) = WapcapletNative\lwc_error_ok())
        Standard\assert(text\lwc_intern_string("COLOR", 5, @upper) = WapcapletNative\lwc_error_ok())
        Standard\assert(first = again)
        Standard\assert(text\lwc_string_caseless_isequal(first, upper, @equal) = WapcapletNative\lwc_error_ok() && equal)
        WapcapletNative\unref(first)
        WapcapletNative\unref(again)
        WapcapletNative\unref(upper)
        Standard\puts("shared name: color; case-insensitive match")
        return: 0
```

Equal names share an address and the comparison with COLOR succeeds. Release every acquired reference; the shared entry is removed with its last reference.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.lm3&lang=en&ref=main#line-1)


<a id="method-capi_6572edc5705ca087"></a>
## `lwc_intern_substring`

Intern a substring.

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

**Result:** Result of operation, if not OK then the value
pointed to by `ret` will not be valid.

**Call shape [`lwc_intern_substring`](../text.lm2#L3974):**

```lm2
text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Intern a subsequence of the provided ::lwc_string.

</details>

**C implementation:** [libwapcaplet.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-152)

Source: [libwapcaplet.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-93) · [LMX adapter: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3961) · [libwapcaplet.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-105) · [LMX adapter: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3961)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:105 (libwapcaplet: lwc_intern_substring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-105) · [LMX adapter: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3961)


<a id="method-capi_e1a5f51567a009c5"></a>
## `lwc_iterate_strings`

Iterate the context and return every string in it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cb` | `lwc_iteration_callback_fn` | The callback to give the string to. |
| `pw` | `@` | The private word for the callback. |

```c
extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )
```

**Native result:** `void`.

**Call shape [`lwc_iterate_strings`](../text.lm2#L3912):**

```lm2
text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
```

<details>
<summary>Details from the library documentation</summary>

If there are no strings found in the context, then this has the
side effect of removing the global context which will reduce the
chances of false-positives on leak checkers.

* Iteration ***

</details>

**C implementation:** [libwapcaplet.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-270)

Source: [libwapcaplet.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-267) · [libwapcaplet.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-323) · [LMX adapter: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3905) · [libwapcaplet.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-333) · [LMX adapter: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3905)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:333 (libwapcaplet: lwc_iterate_strings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-333) · [LMX adapter: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3905)


<a id="method-capi_7995c4ac604c4f7b"></a>
## `lwc_string_caseless_hash_value`

Retrieve a hash value for the caseless content of the string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to get caseless hash value for. |
| `hash` | `@lwc_hash` | A pointer to a hash value to be filled out with the result. |

**LMX result type:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )
```

**Result:** Result of operation, if not ok then value pointed to by `ret` will
not be valid.

**Call shape [`lwc_string_caseless_hash_value`](../text.lm2#L3926):**

```lm2
text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
```

**Implementation in header:** [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-308) · [LMX adapter: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3917)

Source: [libwapcaplet.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-300) · [LMX adapter: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3917) · [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-308) · [LMX adapter: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3917)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:308 (libwapcaplet: lwc_string_caseless_hash_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-308) · [LMX adapter: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3917)


<a id="method-capi_f546403665630b2b"></a>
## `lwc_string_caseless_isequal`

Check if two interned strings are case-insensitively equal.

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

**Result:** Result of operation, if not ok then value pointed to by `ret` will
not be valid.

**Call shape [`lwc_string_caseless_isequal`](../text.lm2#L3942):**

```lm2
text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
```

**Implementation in header:** [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-243) · [LMX adapter: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3931)

Source: [libwapcaplet.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-233) · [LMX adapter: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3931) · [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-243) · [LMX adapter: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:243 (libwapcaplet: lwc_string_caseless_isequal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-243) · [LMX adapter: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3931)


<a id="method-capi_5c3711198e4ab1eb"></a>
## `lwc_string_destroy`

Destroy an unreffed lwc_string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to unref. |

```c
extern void lwc_string_destroy ( lwc_string * str )
```

**Native result:** `void`.

**Call shape [`lwc_string_destroy`](../text.lm2#L3995):**

```lm2
text\libwapcaplet\lwc_string_destroy(input_str)
```

<details>
<summary>Details from the library documentation</summary>

This destroys an lwc_string whose reference count indicates that it should be.

</details>

**C implementation:** [libwapcaplet.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-187)

Source: [libwapcaplet.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-170) · [LMX adapter: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3990) · [libwapcaplet.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-177) · [LMX adapter: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3990)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:177 (libwapcaplet: lwc_string_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-177) · [LMX adapter: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3990)


<a id="method-capi_2f48884dda930af0"></a>
## `lwc_string_ref`

Increment the reference count on an lwc_string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | The string to create another reference to. |

**LMX result type:** `@lwc_string`.

```c
static inline lwc_string * lwc_string_ref ( lwc_string * str )
```

**Result:** The string pointer to use in your new data structure.

**Upstream example:**

```c
  myobject->str = lwc_string_ref(myparent->str);
```

**Call shape [`lwc_string_ref`](../text.lm2#L3986):**

```lm2
text\libwapcaplet\lwc_string_ref(input_str)
```

<details>
<summary>Details from the library documentation</summary>

This increases the reference count on the given string. You should
use this when copying a string pointer into a persistent data
structure.

note: Use this if copying the string and intending both sides to retain
ownership.

</details>

**Implementation in header:** [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-140) · [LMX adapter: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3979)

Source: [libwapcaplet.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-119) · [LMX adapter: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3979) · [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-140) · [LMX adapter: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3979)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:140 (libwapcaplet: lwc_string_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-140) · [LMX adapter: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3979)


<a id="method-capi_f0ca87d2c53bdd5c"></a>
## `lwc_string_tolower`

Optain a lowercased lwc_string from given lwc_string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@lwc_string` | String to create lowercase string from. |
| `ret` | `@@lwc_string` | Pointer to ::lwc_string pointer to fill out. |

**LMX result type:** `lwc_error`.

```c
extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )
```

**Result:** Result of operation, if not OK then the value pointed
to by `ret` will not be valid.

**Call shape [`lwc_string_tolower`](../text.lm2#L3956):**

```lm2
text\libwapcaplet\lwc_string_tolower(input_str input_ret)
```

**C implementation:** [libwapcaplet.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-168)

Source: [libwapcaplet.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-109) · [LMX adapter: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3947) · [libwapcaplet.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-117) · [LMX adapter: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3947)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [C source: libwapcaplet.h:117 (libwapcaplet: lwc_string_tolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-117) · [LMX adapter: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3947)
