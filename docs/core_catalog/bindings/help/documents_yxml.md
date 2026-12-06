# documents:yxml — method reference

Pinned source version: `66507906673b`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_23a6863cfadd7c26"></a>
## `yxml_eof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `yxml_t *` | Parameter of the source C declaration. |

```c
yxml_ret_t yxml_eof ( yxml_t * )
```

May be called after the last character has been given to yxml_parse(). Returns YXML_OK if the XML document is valid, YXML_EEOF otherwise. Using this function isn't really necessary, but can be used to detect documents that don't end correctly. In particular, an error is returned when the XML document did not contain a (complete) root element, or when the document ended while in a comment or processing instruction.

**Native result:** `yxml_ret_t`.

**Call shape:**

```lm2
document\markup\yxml\yxml_eof(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [yxml.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L137) · [yxml.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143)


<a id="method-capi_9ebfdf3b6695c6fa"></a>
## `yxml_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `yxml_t *` | Parameter of the source C declaration. |
| `arg2` | `void *` | Parameter of the source C declaration. |
| `arg3` | `size_t` | Parameter of the source C declaration. |

```c
void yxml_init ( yxml_t * , void * , size_t )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\markup\yxml\yxml_init(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [yxml.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97192bcdb93d77e2"></a>
## `yxml_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `yxml_t *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
yxml_ret_t yxml_parse ( yxml_t * , int )
```

**Native result:** `yxml_ret_t`.

**Call shape:**

```lm2
document\markup\yxml\yxml_parse(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [yxml.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a12629201f8dfec"></a>
## `yxml_symlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `yxml_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
static inline size_t yxml_symlen ( yxml_t * x , const char * s )
```

Returns the length of the element name (x->elem), attribute name (x->attr), or PI name (x->pi). This function should ONLY be used directly after the YXML_ELEMSTART, YXML_ATTRSTART or YXML_PISTART (respectively) tokens have been returned by yxml_parse(), calling this at any other time may not give the correct results. This function should also NOT be used on strings other than x->elem, x->attr or x->pi.

**Native result:** `size_t`.

**Call shape:**

```lm2
document\markup\yxml\yxml_symlen(x := input_x; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [yxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L150) · [yxml.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156)
