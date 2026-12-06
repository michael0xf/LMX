# netsurf_extra:libdom — method reference

Pinned source version: `0.4.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_0dbb77b8862760f5"></a>
## `dom__html_select_element_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `select` | `dom_html_select_element *` | Parameter of the source C declaration. |
| `ele` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `before` | `struct dom_html_element *` | Parameter of the source C declaration. |

```c
dom_exception dom__html_select_element_add ( dom_html_select_element * select , struct dom_html_element * ele , struct dom_html_element * before )
```

Functions

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom__html_select_element_add(select := input_select; ele := input_ele; before := input_before)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75) · [html_select_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L76)


<a id="method-capi_30e61df7138c4ddc"></a>
## `dom__html_select_element_get_options`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `col` | `struct dom_html_options_collection * *` | THe returned collection object |

```c
dom_exception dom__html_select_element_get_options ( dom_html_select_element * ele , struct dom_html_options_collection * * col )
```

The collection of OPTION elements of this element

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom__html_select_element_get_options(ele := input_ele; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)


<a id="method-capi_26eda91c0dfe246a"></a>
## `dom_attr_get_bool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `bool *` | The returned value |

```c
dom_exception dom_attr_get_bool ( dom_attr * a , bool * value )
```

Get the bool value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
attribute

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_bool(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L332) · [attr.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L142)


<a id="method-capi_3d8a68f74dfa1983"></a>
## `dom_attr_get_integer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `uint32_t *` | The returned value |

```c
dom_exception dom_attr_get_integer ( dom_attr * a , uint32_t * value )
```

Get the integer value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
attribute

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_integer(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L198) · [attr.h:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L138)


<a id="method-capi_e566f430eee3ffd6"></a>
## `dom_attr_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_get_name ( struct dom_attr * attr , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_name(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c3e374991e68880"></a>
## `dom_attr_get_owner_element`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `struct dom_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_get_owner_element ( struct dom_attr * attr , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_owner_element(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_95c13a912ab02a0f"></a>
## `dom_attr_get_schema_type_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `struct dom_type_info * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_get_schema_type_info ( struct dom_attr * attr , struct dom_type_info * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_schema_type_info(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c5182171d499ee1"></a>
## `dom_attr_get_short`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `unsigned short *` | The returned value |

```c
dom_exception dom_attr_get_short ( dom_attr * a , unsigned short * value )
```

Get the short value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
attribute

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_short(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L265) · [attr.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L140)


<a id="method-capi_6862d2f09e1f662a"></a>
## `dom_attr_get_specified`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_get_specified ( struct dom_attr * attr , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_specified(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_122ba09db486eb7e"></a>
## `dom_attr_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute node |

```c
dom_attr_type dom_attr_get_type ( dom_attr * a )
```

Following are our implementation specific APIs.

These APIs are defined for the purpose that there are some attributes in
HTML and other DOM module whose type is not DOMString, but uint32_t or
boolean, for those types of attributes, clients should call one of the
following APIs to set it.

When an Attr node is created, its type is unset and it can be turned into
any of the four types. Once the type is fixed by calling any of the four
APIs:
dom_attr_set_value
dom_attr_set_integer
dom_attr_set_short
dom_attr_set_bool
it can't be modified in future.

For integer/short/bool type of attributes, we provide no string
repensentation of them, so when you call dom_attr_get_value on these
three type of attribute nodes, you will always get a empty dom_string.
If you want to do something with Attr node, you must know its type
firstly by calling dom_attr_get_type before you decide to call other
dom_attr_get_* functions.

Get the Attr Node type

**Result:** the type

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_type(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:187](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L187) · [attr.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L113) · [attr.h:137](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L137)


<a id="method-capi_db536aeacf2af203"></a>
## `dom_attr_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_get_value ( struct dom_attr * attr , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_get_value(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_091c9d78e3d5f3a2"></a>
## `dom_attr_is_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_is_id ( struct dom_attr * attr , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_is_id(attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1845c03f8e4e9029"></a>
## `dom_attr_mark_readonly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute |

```c
void dom_attr_mark_readonly ( dom_attr * a )
```

Make a attribute node readonly

Set the node as a readonly attribute

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_mark_readonly(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L399) · [attr.h:144](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L144) · [attr.h:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L145)


<a id="method-capi_9769bedb3c881030"></a>
## `dom_attr_set_bool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `bool` | The new value |

```c
dom_exception dom_attr_set_bool ( dom_attr * a , bool value )
```

Set the bool value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
attribute,
DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

**Call shape:**

```lm2
document\dom\libdom\dom_attr_set_bool(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:351](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L351) · [attr.h:143](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L143)


<a id="method-capi_492120e30e7467f5"></a>
## `dom_attr_set_integer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `uint32_t` | The new value |

```c
dom_exception dom_attr_set_integer ( dom_attr * a , uint32_t value )
```

Set the integer value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
attribute,
DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

**Call shape:**

```lm2
document\dom\libdom\dom_attr_set_integer(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:217](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L217) · [attr.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L139)


<a id="method-capi_06a654ef9aee50c1"></a>
## `dom_attr_set_short`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `dom_attr *` | The attribute object |
| `value` | `unsigned short` | The new value |

```c
dom_exception dom_attr_set_short ( dom_attr * a , unsigned short value )
```

Set the short value of this attribute

**Result:** DOM_NO_ERR on success,
DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
attribute,
DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

**Call shape:**

```lm2
document\dom\libdom\dom_attr_set_short(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.c:284](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L284) · [attr.h:141](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L141)


<a id="method-capi_c632eba367b2900d"></a>
## `dom_attr_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_attr_set_value ( struct dom_attr * attr , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_attr_set_value(attr := input_attr; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [attr.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d6d073720039507"></a>
## `dom_characterdata_append_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_append_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_append_data(cdata := input_cdata; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94f5e5c5ccb9a247"></a>
## `dom_characterdata_delete_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `offset` | `uint32_t` | Parameter of the source C declaration. |
| `count` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_delete_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_delete_data(cdata := input_cdata; offset := input_offset; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0af4432eb7753e86"></a>
## `dom_characterdata_get_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `data` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_get_data ( struct dom_characterdata * cdata , dom_string * * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_get_data(cdata := input_cdata; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1194f2b573e84593"></a>
## `dom_characterdata_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `length` | `dom_ulong *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_get_length ( struct dom_characterdata * cdata , dom_ulong * length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_get_length(cdata := input_cdata; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d64ac7982c61ce89"></a>
## `dom_characterdata_insert_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `offset` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_insert_data ( struct dom_characterdata * cdata , uint32_t offset , dom_string * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_insert_data(cdata := input_cdata; offset := input_offset; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f46d35ec78ba941"></a>
## `dom_characterdata_replace_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `offset` | `uint32_t` | Parameter of the source C declaration. |
| `count` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_replace_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_replace_data(cdata := input_cdata; offset := input_offset; count := input_count; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e0c709e54be2d98"></a>
## `dom_characterdata_set_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_set_data ( struct dom_characterdata * cdata , dom_string * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_set_data(cdata := input_cdata; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5678a36a5da6eeb7"></a>
## `dom_characterdata_substring_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdata` | `struct dom_characterdata *` | Parameter of the source C declaration. |
| `offset` | `uint32_t` | Parameter of the source C declaration. |
| `count` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_characterdata_substring_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_characterdata_substring_data(cdata := input_cdata; offset := input_offset; count := input_count; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [characterdata.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/characterdata.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f653a5e9efb81b41"></a>
## `dom_document_adopt_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_adopt_node ( struct dom_document * doc , struct dom_node * node , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_adopt_node(doc := input_doc; node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:415](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L415)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ddc4f6b345b30f69"></a>
## `dom_document_create_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_attribute ( struct dom_document * doc , dom_string * name , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_attribute(doc := input_doc; name := input_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:230](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2028d0e47ba53fb"></a>
## `dom_document_create_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `qname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_attribute_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_attribute_ns(doc := input_doc; namespace := input_namespace; qname := input_qname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L288)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bd5fdfe3b73597a"></a>
## `dom_document_create_cdata_section`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_cdata_section * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_cdata_section ( struct dom_document * doc , dom_string * data , struct dom_cdata_section * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_cdata_section(doc := input_doc; data := input_data; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98fc7a2ee51d86b5"></a>
## `dom_document_create_comment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_comment * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_comment ( struct dom_document * doc , dom_string * data , struct dom_comment * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_comment(doc := input_doc; data := input_data; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:194](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b60990a77d2353f"></a>
## `dom_document_create_document_fragment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `struct dom_document_fragment * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_document_fragment ( struct dom_document * doc , struct dom_document_fragment * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_document_fragment(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:172](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1851bbb85c0840cf"></a>
## `dom_document_create_element`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `tag_name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_element ( struct dom_document * doc , dom_string * tag_name , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_element(doc := input_doc; tag_name := input_tag_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f247e4be0e7e1059"></a>
## `dom_document_create_element_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `qname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_element_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_element_ns(doc := input_doc; namespace := input_namespace; qname := input_qname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L275)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4263f8b82ae56667"></a>
## `dom_document_create_entity_reference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_entity_reference * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_entity_reference ( struct dom_document * doc , dom_string * name , struct dom_entity_reference * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_entity_reference(doc := input_doc; name := input_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d6e868d2ac76a12"></a>
## `dom_document_create_processing_instruction`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_processing_instruction * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_processing_instruction ( struct dom_document * doc , dom_string * target , dom_string * data , struct dom_processing_instruction * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_processing_instruction(doc := input_doc; target := input_target; data := input_data; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71d1970be4014ea5"></a>
## `dom_document_create_text_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_text * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_create_text_node ( struct dom_document * doc , dom_string * data , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_create_text_node(doc := input_doc; data := input_data; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:183](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fada98327dd9abe"></a>
## `dom_document_get_doctype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `struct dom_document_type * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_doctype ( struct dom_document * doc , struct dom_document_type * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_doctype(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:133](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bf897f0e0832027"></a>
## `dom_document_get_document_element`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `struct dom_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_document_element ( struct dom_document * doc , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_document_element(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:151](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9ee7995830edae0"></a>
## `dom_document_get_dom_config`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `struct dom_configuration * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_dom_config ( struct dom_document * doc , struct dom_configuration * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_dom_config(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:424](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L424)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c598ba829fec7a78"></a>
## `dom_document_get_element_by_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `id` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_element_by_id ( struct dom_document * doc , dom_string * id , struct dom_element * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_element_by_id(doc := input_doc; id := input_id; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:312](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3678ac13be0273d7"></a>
## `dom_document_get_elements_by_tag_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `tagname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_elements_by_tag_name ( struct dom_document * doc , dom_string * tagname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name(doc := input_doc; tagname := input_tagname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b33e7599c79e20e"></a>
## `dom_document_get_elements_by_tag_name_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_elements_by_tag_name_ns ( struct dom_document * doc , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_elements_by_tag_name_ns(doc := input_doc; namespace := input_namespace; localname := input_localname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L300)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cae7e7e37a15303e"></a>
## `dom_document_get_implementation`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_implementation * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_implementation ( struct dom_document * doc , dom_implementation * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_implementation(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e4bf9ae39c65aa6"></a>
## `dom_document_get_input_encoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_input_encoding ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_input_encoding(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1ebfcbe4a5ad8a3"></a>
## `dom_document_get_quirks_mode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_document_quirks_mode *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_quirks_mode ( dom_document * doc , dom_document_quirks_mode * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_quirks_mode(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:453](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L453)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6efa0295ddc79b0e"></a>
## `dom_document_get_strict_error_checking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_strict_error_checking ( struct dom_document * doc , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_strict_error_checking(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:377](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L377)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_255d1a837001c499"></a>
## `dom_document_get_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_uri ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_uri(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:397](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L397)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b67da83fdb406b51"></a>
## `dom_document_get_xml_encoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_xml_encoding ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_xml_encoding(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8400e25db2c1d57"></a>
## `dom_document_get_xml_standalone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_xml_standalone ( struct dom_document * doc , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_xml_standalone(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:341](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L341)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67077679e279ca23"></a>
## `dom_document_get_xml_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_get_xml_version ( struct dom_document * doc , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_get_xml_version(doc := input_doc; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7204e295937a1fcf"></a>
## `dom_document_import_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `deep` | `bool` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_import_node ( struct dom_document * doc , struct dom_node * node , bool deep , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_import_node(doc := input_doc; node := input_node; deep := input_deep; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebbf5e7047cfd6d0"></a>
## `dom_document_normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_normalize ( struct dom_document * doc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_normalize(doc := input_doc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L433)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b157ca2889c79eee"></a>
## `dom_document_rename_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `qname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_rename_node ( struct dom_document * doc , struct dom_node * node , dom_string * namespace , dom_string * qname , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_rename_node(doc := input_doc; node := input_node; namespace := input_namespace; qname := input_qname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L440)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9925e1343040494"></a>
## `dom_document_set_quirks_mode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_document *` | Parameter of the source C declaration. |
| `quirks` | `dom_document_quirks_mode` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_set_quirks_mode ( dom_document * doc , dom_document_quirks_mode quirks )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_set_quirks_mode(doc := input_doc; quirks := input_quirks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:462](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e118e5a4d721a82e"></a>
## `dom_document_set_strict_error_checking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `strict` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_set_strict_error_checking ( struct dom_document * doc , bool strict )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_set_strict_error_checking(doc := input_doc; strict := input_strict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:387](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L387)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4ea939e7bf0e3f1"></a>
## `dom_document_set_uri`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `uri` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_set_uri ( struct dom_document * doc , dom_string * uri )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_set_uri(doc := input_doc; uri := input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L406)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3d47652c366015f"></a>
## `dom_document_set_xml_standalone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `standalone` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_set_xml_standalone ( struct dom_document * doc , bool standalone )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_set_xml_standalone(doc := input_doc; standalone := input_standalone)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:350](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a7ceae207b74be8"></a>
## `dom_document_set_xml_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `struct dom_document *` | Parameter of the source C declaration. |
| `version` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_set_xml_version ( struct dom_document * doc , dom_string * version )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_set_xml_version(doc := input_doc; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cc7b6e4246aa76e"></a>
## `dom_document_type_get_entities`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `struct dom_namednodemap * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_entities ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_entities(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed9678d10db7a547"></a>
## `dom_document_type_get_internal_subset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_internal_subset ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_internal_subset(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e3dc42a6f6df72fa"></a>
## `dom_document_type_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_name ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_name(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a73cc3ddfe24f92d"></a>
## `dom_document_type_get_notations`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `struct dom_namednodemap * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_notations ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_notations(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5833d6487a7f1125"></a>
## `dom_document_type_get_public_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_public_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_public_id(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee51f25d9647870c"></a>
## `dom_document_type_get_system_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc_type` | `struct dom_document_type *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_document_type_get_system_id ( struct dom_document_type * doc_type , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_document_type_get_system_id(doc_type := input_doc_type; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [document_type.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document_type.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63b27f49a256f409"></a>
## `dom_element_get_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_attribute ( struct dom_element * element , dom_string * name , dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_attribute(element := input_element; name := input_name; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_506af204a507df65"></a>
## `dom_element_get_attribute_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_attribute_node ( struct dom_element * element , dom_string * name , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_attribute_node(element := input_element; name := input_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a779cd9203e83f6d"></a>
## `dom_element_get_attribute_node_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_attribute_node_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_attribute_node_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:224](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb9371a2e72ae775"></a>
## `dom_element_get_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L186)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97674c07cd1f7721"></a>
## `dom_element_get_classes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `classes` | `lwc_string * * *` | Parameter of the source C declaration. |
| `n_classes` | `uint32_t *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_classes ( struct dom_element * element , lwc_string * * * classes , uint32_t * n_classes )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_classes(element := input_element; classes := input_classes; n_classes := input_n_classes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:327](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7d4e7f1bedd051d"></a>
## `dom_element_get_elements_by_tag_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_elements_by_tag_name ( struct dom_element * element , dom_string * name , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name(element := input_element; name := input_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:174](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_178471c2c100863d"></a>
## `dom_element_get_elements_by_tag_name_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_elements_by_tag_name_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_elements_by_tag_name_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:249](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55fff20364cef41d"></a>
## `dom_element_get_schema_type_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `result` | `struct dom_type_info * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_schema_type_info ( struct dom_element * element , struct dom_type_info * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_schema_type_info(element := input_element; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:282](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f891be09c8fdb3a9"></a>
## `dom_element_get_tag_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_get_tag_name ( struct dom_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_get_tag_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e133bc47d52fd59"></a>
## `dom_element_has_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_has_attribute ( struct dom_element * element , dom_string * name , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_has_attribute(element := input_element; name := input_name; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:261](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a1592bf093689cb"></a>
## `dom_element_has_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_has_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_has_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:271](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6bc549fae862c4b"></a>
## `dom_element_has_class`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `lwc_string *` | Parameter of the source C declaration. |
| `match` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_has_class ( struct dom_element * element , lwc_string * name , bool * match )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_has_class(element := input_element; name := input_name; match := input_match)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fab0ecfb28b3dca3"></a>
## `dom_element_named_ancestor_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_element *` | Element to consider |
| `name` | `lwc_string *` | Node name to look for |
| `ancestor` | `dom_element * *` | Pointer to location to receive node. |

```c
dom_exception dom_element_named_ancestor_node ( dom_element * element , lwc_string * name , dom_element * * ancestor )
```

Functions for implementing some libcss selection callbacks. Note that they don't take a reference to the returned element, as such they are UNSAFE if you require the returned element to live beyond the next time the DOM gets a chance to change.

Get a named ancestor node

The caller is responsible for unreffing the returned node.

**Result:** DOM_NO_ERR.

**Call shape:**

```lm2
document\dom\libdom\dom_element_named_ancestor_node(element := input_element; name := input_name; ancestor := input_ancestor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.c:1232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1232) · [element.h:349](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L349) · [element.h:353](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L353)


<a id="method-capi_777111b93bb54270"></a>
## `dom_element_named_parent_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_element *` | Element to consider |
| `name` | `lwc_string *` | Node name to look for |
| `parent` | `dom_element * *` | Pointer to location to receive node pointer |

```c
dom_exception dom_element_named_parent_node ( dom_element * element , lwc_string * name , dom_element * * parent )
```

Get a named parent node

The caller is responsible for unreffing the returned node.

**Result:** DOM_NO_ERR.

**Call shape:**

```lm2
document\dom\libdom\dom_element_named_parent_node(element := input_element; name := input_name; parent := input_parent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.c:1264](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1264) · [element.h:355](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L355)


<a id="method-capi_33c5b23bb0129325"></a>
## `dom_element_parent_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_element *` | Element to consider |
| `parent` | `dom_element * *` | Pointer to location to receive node pointer |

```c
dom_exception dom_element_parent_node ( dom_element * element , dom_element * * parent )
```

Get a named parent node

The caller is responsible for unreffing the returned node.

**Result:** DOM_NO_ERR.

**Call shape:**

```lm2
document\dom\libdom\dom_element_parent_node(element := input_element; parent := input_parent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.c:1296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/element.c#L1296) · [element.h:357](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L357)


<a id="method-capi_7ad16409dcfd34ee"></a>
## `dom_element_remove_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_remove_attribute ( struct dom_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_remove_attribute(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77a855e42aa6513a"></a>
## `dom_element_remove_attribute_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_remove_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_remove_attribute_node(element := input_element; attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:161](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4610e6cd31d21006"></a>
## `dom_element_remove_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_remove_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_remove_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:211](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d065530cba1f768"></a>
## `dom_element_set_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_attribute ( struct dom_element * element , dom_string * name , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_attribute(element := input_element; name := input_name; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4802ee0d0c1a0a1"></a>
## `dom_element_set_attribute_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_attribute_node(element := input_element; attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d754cc492c3e88c7"></a>
## `dom_element_set_attribute_node_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `result` | `struct dom_attr * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_attribute_node_ns ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_attribute_node_ns(element := input_element; attr := input_attr; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1b23f59e8844280"></a>
## `dom_element_set_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `qname` | `dom_string *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * qname , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_attribute_ns(element := input_element; namespace := input_namespace; qname := input_qname; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85765c2336835ef0"></a>
## `dom_element_set_id_attribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `is_id` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_id_attribute ( struct dom_element * element , dom_string * name , bool is_id )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_id_attribute(element := input_element; name := input_name; is_id := input_is_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:292](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be09fde8d9fc661d"></a>
## `dom_element_set_id_attribute_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `id_attr` | `struct dom_attr *` | Parameter of the source C declaration. |
| `is_id` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_id_attribute_node ( struct dom_element * element , struct dom_attr * id_attr , bool is_id )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_id_attribute_node(element := input_element; id_attr := input_id_attr; is_id := input_is_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31ec81eed244b2f3"></a>
## `dom_element_set_id_attribute_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_element *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `localname` | `dom_string *` | Parameter of the source C declaration. |
| `is_id` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_element_set_id_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool is_id )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_element_set_id_attribute_ns(element := input_element; namespace := input_namespace; localname := input_localname; is_id := input_is_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [element.h:303](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/element.h#L303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_536dc7fd13111ce2"></a>
## `dom_event_listener_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handler` | `handle_event` | The event function |
| `pw` | `void *` | The private data |
| `listener` | `dom_event_listener * *` | The returned EventListener |

```c
dom_exception dom_event_listener_create ( handle_event handler , void * pw , dom_event_listener * * listener )
```

Create an EventListener

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

**Call shape:**

```lm2
document\dom\libdom\dom_event_listener_create(handler := input_handler; pw := input_pw; listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_listener.c:13](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L13) · [event_listener.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L20)


<a id="method-capi_c9fc7253b6267b89"></a>
## `dom_event_listener_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `listener` | `dom_event_listener *` | The EventListener object |

```c
void dom_event_listener_ref ( dom_event_listener * listener )
```

Claim a new reference on the listener object

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_listener_ref(listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_listener.c:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L38) · [event_listener.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L23)


<a id="method-capi_37f3be83ffb6c985"></a>
## `dom_event_listener_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `listener` | `dom_event_listener *` | The EventListener object |

```c
void dom_event_listener_unref ( dom_event_listener * listener )
```

Release a reference on the listener object

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_listener_unref(listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_listener.c:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L48) · [event_listener.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L24)


<a id="method-capi_cd975816a48092a8"></a>
## `dom_event_target_add_event_listener`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `et` | `dom_event_target *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |
| `listener` | `struct dom_event_listener *` | Parameter of the source C declaration. |
| `capture` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_event_target_add_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_target_add_event_listener(et := input_et; type := input_type; listener := input_listener; capture := input_capture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_target.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e055b1cdb3d84e96"></a>
## `dom_event_target_add_event_listener_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `et` | `dom_event_target *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |
| `listener` | `struct dom_event_listener *` | Parameter of the source C declaration. |
| `capture` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_event_target_add_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_target_add_event_listener_ns(et := input_et; namespace := input_namespace; type := input_type; listener := input_listener; capture := input_capture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_target.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96ff3a9d04ae7e04"></a>
## `dom_event_target_dispatch_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `et` | `dom_event_target *` | Parameter of the source C declaration. |
| `evt` | `struct dom_event *` | Parameter of the source C declaration. |
| `success` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_event_target_dispatch_event ( dom_event_target * et , struct dom_event * evt , bool * success )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_target_dispatch_event(et := input_et; evt := input_evt; success := input_success)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_target.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_292c257040ea58cb"></a>
## `dom_event_target_remove_event_listener`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `et` | `dom_event_target *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |
| `listener` | `struct dom_event_listener *` | Parameter of the source C declaration. |
| `capture` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_event_target_remove_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener(et := input_et; type := input_type; listener := input_listener; capture := input_capture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_target.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34c6d13115e62a69"></a>
## `dom_event_target_remove_event_listener_ns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `et` | `dom_event_target *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |
| `listener` | `struct dom_event_listener *` | Parameter of the source C declaration. |
| `capture` | `bool` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_event_target_remove_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_event_target_remove_event_listener_ns(et := input_et; namespace := input_namespace; type := input_type; listener := input_listener; capture := input_capture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [event_target.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_899d4ab586609ca0"></a>
## `dom_html_anchor_element_blur`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_anchor_element *` | The form object |

```c
dom_exception dom_html_anchor_element_blur ( dom_html_anchor_element * ele )
```

Blur this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_blur(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.c:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L215) · [html_anchor_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L91)


<a id="method-capi_747f18fe5a8e37c3"></a>
## `dom_html_anchor_element_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_anchor_element *` | The form object |

```c
dom_exception dom_html_anchor_element_focus ( dom_html_anchor_element * ele )
```

Focus this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_focus(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.c:235](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_anchor_element.c#L235) · [html_anchor_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L92)


<a id="method-capi_4c45c5ffdbfbd5c3"></a>
## `dom_html_anchor_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_access_key ( dom_html_anchor_element * anchor , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_access_key(anchor := input_anchor; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4f1462c341834bd"></a>
## `dom_html_anchor_element_get_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_charset ( dom_html_anchor_element * anchor , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_charset(anchor := input_anchor; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_355d77c67ba554e9"></a>
## `dom_html_anchor_element_get_coords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `coords` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_coords ( dom_html_anchor_element * anchor , dom_string * * coords )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_coords(anchor := input_anchor; coords := input_coords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5459aca86bea2ad"></a>
## `dom_html_anchor_element_get_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `href` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_href ( dom_html_anchor_element * anchor , dom_string * * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_href(anchor := input_anchor; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8fb38519187c830"></a>
## `dom_html_anchor_element_get_hreflang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `hreflang` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_hreflang ( dom_html_anchor_element * anchor , dom_string * * hreflang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_hreflang(anchor := input_anchor; hreflang := input_hreflang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9d651d32e5c2ff3"></a>
## `dom_html_anchor_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_name ( dom_html_anchor_element * anchor , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_name(anchor := input_anchor; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1a2c6b1c8d41201"></a>
## `dom_html_anchor_element_get_rel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `rel` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_rel ( dom_html_anchor_element * anchor , dom_string * * rel )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rel(anchor := input_anchor; rel := input_rel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa9f4a74b0488dd0"></a>
## `dom_html_anchor_element_get_rev`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `rev` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_rev ( dom_html_anchor_element * anchor , dom_string * * rev )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_rev(anchor := input_anchor; rev := input_rev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b89147f3a5392be"></a>
## `dom_html_anchor_element_get_shape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `shape` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_shape ( dom_html_anchor_element * anchor , dom_string * * shape )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_shape(anchor := input_anchor; shape := input_shape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0eb7a4ce7d8640eb"></a>
## `dom_html_anchor_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_tab_index ( dom_html_anchor_element * anchor , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_tab_index(anchor := input_anchor; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd0115015592ee57"></a>
## `dom_html_anchor_element_get_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `target` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_target ( dom_html_anchor_element * anchor , dom_string * * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_target(anchor := input_anchor; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2bc7b3ae7efa669"></a>
## `dom_html_anchor_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_get_type ( dom_html_anchor_element * anchor , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_get_type(anchor := input_anchor; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_277659759e5e58ca"></a>
## `dom_html_anchor_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_access_key ( dom_html_anchor_element * anchor , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_access_key(anchor := input_anchor; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12a9a37f24897d22"></a>
## `dom_html_anchor_element_set_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_charset ( dom_html_anchor_element * anchor , dom_string * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_charset(anchor := input_anchor; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_459926aefd8fd8f8"></a>
## `dom_html_anchor_element_set_coords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `coords` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_coords ( dom_html_anchor_element * anchor , dom_string * coords )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_coords(anchor := input_anchor; coords := input_coords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a541bb40c3b0806a"></a>
## `dom_html_anchor_element_set_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `href` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_href ( dom_html_anchor_element * anchor , dom_string * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_href(anchor := input_anchor; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1686f7517785dcae"></a>
## `dom_html_anchor_element_set_hreflang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `hreflang` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_hreflang ( dom_html_anchor_element * anchor , dom_string * hreflang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_hreflang(anchor := input_anchor; hreflang := input_hreflang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28b9cc11300b2b2f"></a>
## `dom_html_anchor_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_name ( dom_html_anchor_element * anchor , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_name(anchor := input_anchor; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb1031319d69cb53"></a>
## `dom_html_anchor_element_set_rel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `rel` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_rel ( dom_html_anchor_element * anchor , dom_string * rel )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rel(anchor := input_anchor; rel := input_rel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_345bf7461453cf5d"></a>
## `dom_html_anchor_element_set_rev`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `rev` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_rev ( dom_html_anchor_element * anchor , dom_string * rev )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_rev(anchor := input_anchor; rev := input_rev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1957f6786cf5ce22"></a>
## `dom_html_anchor_element_set_shape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `shape` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_shape ( dom_html_anchor_element * anchor , dom_string * shape )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_shape(anchor := input_anchor; shape := input_shape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ec0da3f1e2196a2"></a>
## `dom_html_anchor_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_tab_index ( dom_html_anchor_element * anchor , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_tab_index(anchor := input_anchor; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c2440feae9c2cfa"></a>
## `dom_html_anchor_element_set_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_target ( dom_html_anchor_element * anchor , dom_string * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_target(anchor := input_anchor; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fec46ff5595e952e"></a>
## `dom_html_anchor_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `anchor` | `dom_html_anchor_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_anchor_element_set_type ( dom_html_anchor_element * anchor , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_anchor_element_set_type(anchor := input_anchor; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_anchor_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_anchor_element.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e95fbe12f3290871"></a>
## `dom_html_applet_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_align ( dom_html_applet_element * applet , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_align(applet := input_applet; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4277c81cb894bd6"></a>
## `dom_html_applet_element_get_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_alt ( dom_html_applet_element * applet , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_alt(applet := input_applet; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc25afaabdd380c9"></a>
## `dom_html_applet_element_get_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `archive` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_archive ( dom_html_applet_element * applet , dom_string * * archive )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_archive(applet := input_applet; archive := input_archive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_26ec02615962639b"></a>
## `dom_html_applet_element_get_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `code` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_code ( dom_html_applet_element * applet , dom_string * * code )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_code(applet := input_applet; code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a583943cfc63ab5"></a>
## `dom_html_applet_element_get_code_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `code_base` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_code_base ( dom_html_applet_element * applet , dom_string * * code_base )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_code_base(applet := input_applet; code_base := input_code_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48f040743750322d"></a>
## `dom_html_applet_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_height ( dom_html_applet_element * applet , dom_string * * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_height(applet := input_applet; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_585c9fdc5a49fa5b"></a>
## `dom_html_applet_element_get_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `hspace` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_hspace ( dom_html_applet_element * applet , int32_t * hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_hspace(applet := input_applet; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8614e609e670469f"></a>
## `dom_html_applet_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_name ( dom_html_applet_element * applet , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_name(applet := input_applet; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0bb63b174e980f5"></a>
## `dom_html_applet_element_get_object`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `object` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_object ( dom_html_applet_element * applet , dom_string * * object )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_object(applet := input_applet; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67cb26c0d6c2de64"></a>
## `dom_html_applet_element_get_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `vspace` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_vspace ( dom_html_applet_element * applet , int32_t * vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_vspace(applet := input_applet; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1ad37c830d5739a"></a>
## `dom_html_applet_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_get_width ( dom_html_applet_element * applet , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_get_width(applet := input_applet; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8e447bcad59c5c8"></a>
## `dom_html_applet_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_align ( dom_html_applet_element * applet , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_align(applet := input_applet; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e83b2d16d33e357a"></a>
## `dom_html_applet_element_set_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_alt ( dom_html_applet_element * applet , dom_string * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_alt(applet := input_applet; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_201b8602c517d595"></a>
## `dom_html_applet_element_set_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `archive` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_archive ( dom_html_applet_element * applet , dom_string * archive )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_archive(applet := input_applet; archive := input_archive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c87a0c604cf82a3"></a>
## `dom_html_applet_element_set_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `code` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_code ( dom_html_applet_element * applet , dom_string * code )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_code(applet := input_applet; code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a14110a672df7ca7"></a>
## `dom_html_applet_element_set_code_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `code_base` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_code_base ( dom_html_applet_element * applet , dom_string * code_base )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_code_base(applet := input_applet; code_base := input_code_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b1bbf46a58e38d2"></a>
## `dom_html_applet_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_height ( dom_html_applet_element * applet , dom_string * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_height(applet := input_applet; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e549f659607dadfc"></a>
## `dom_html_applet_element_set_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `hspace` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_hspace ( dom_html_applet_element * applet , uint32_t hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_hspace(applet := input_applet; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c302ac4cb9e1a77b"></a>
## `dom_html_applet_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_name ( dom_html_applet_element * applet , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_name(applet := input_applet; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d448f128c2005fc"></a>
## `dom_html_applet_element_set_object`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `object` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_object ( dom_html_applet_element * applet , dom_string * object )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_object(applet := input_applet; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7b45e36b30f1d71"></a>
## `dom_html_applet_element_set_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `vspace` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_vspace ( dom_html_applet_element * applet , uint32_t vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_vspace(applet := input_applet; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_033e9387b1a93a81"></a>
## `dom_html_applet_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `applet` | `dom_html_applet_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_applet_element_set_width ( dom_html_applet_element * applet , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_applet_element_set_width(applet := input_applet; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_applet_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_applet_element.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_525c3b81f1460a7a"></a>
## `dom_html_area_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_access_key ( dom_html_area_element * area , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_access_key(area := input_area; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e254de453bfd0fc4"></a>
## `dom_html_area_element_get_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_alt ( dom_html_area_element * area , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_alt(area := input_area; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3c2bd8055644647"></a>
## `dom_html_area_element_get_coords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `coords` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_coords ( dom_html_area_element * area , dom_string * * coords )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_coords(area := input_area; coords := input_coords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e90d15f423aed1a3"></a>
## `dom_html_area_element_get_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `href` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_href ( dom_html_area_element * area , dom_string * * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_href(area := input_area; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68a6dc2cd760a53b"></a>
## `dom_html_area_element_get_no_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_area_element *` | The dom_html_area_element object |
| `no_href` | `bool *` | The status |

```c
dom_exception dom_html_area_element_get_no_href ( dom_html_area_element * ele , bool * no_href )
```

Get the no_href property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_no_href(ele := input_ele; no_href := input_no_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L87) · [html_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L45)


<a id="method-capi_f7fabd8da10472cc"></a>
## `dom_html_area_element_get_shape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `shape` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_shape ( dom_html_area_element * area , dom_string * * shape )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_shape(area := input_area; shape := input_shape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_769a1e7e35b3fcea"></a>
## `dom_html_area_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_tab_index ( dom_html_area_element * area , int32_t * tab_index )
```

Set the tab_index property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_tab_index(area := input_area; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.c:115](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L115) · [html_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L57)


<a id="method-capi_145165345fde7088"></a>
## `dom_html_area_element_get_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `target` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_get_target ( dom_html_area_element * area , dom_string * * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_get_target(area := input_area; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d8f79ee46a59a07"></a>
## `dom_html_area_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_access_key ( dom_html_area_element * area , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_access_key(area := input_area; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_65cc76a2bd0be029"></a>
## `dom_html_area_element_set_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_alt ( dom_html_area_element * area , dom_string * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_alt(area := input_area; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10e8b9baecd7fbe0"></a>
## `dom_html_area_element_set_coords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `coords` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_coords ( dom_html_area_element * area , dom_string * coords )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_coords(area := input_area; coords := input_coords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e7b31164993952b"></a>
## `dom_html_area_element_set_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `href` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_href ( dom_html_area_element * area , dom_string * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_href(area := input_area; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_757fb3bdfb587d7f"></a>
## `dom_html_area_element_set_no_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_area_element *` | The dom_html_area_element object |
| `no_href` | `bool` | The status |

```c
dom_exception dom_html_area_element_set_no_href ( dom_html_area_element * ele , bool no_href )
```

Set the no_href property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_no_href(ele := input_ele; no_href := input_no_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L101) · [html_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L48)


<a id="method-capi_d6f4603bf387b11d"></a>
## `dom_html_area_element_set_shape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `shape` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_shape ( dom_html_area_element * area , dom_string * shape )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_shape(area := input_area; shape := input_shape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9623214bc527cb72"></a>
## `dom_html_area_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_tab_index ( dom_html_area_element * area , uint32_t tab_index )
```

Set the tab_index property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_tab_index(area := input_area; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.c:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_area_element.c#L129) · [html_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L60)


<a id="method-capi_19e3504ee22a92d6"></a>
## `dom_html_area_element_set_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `area` | `dom_html_area_element *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_area_element_set_target ( dom_html_area_element * area , dom_string * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_area_element_set_target(area := input_area; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_area_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19dd6a0c35ae7ec1"></a>
## `dom_html_base_element_get_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_element *` | Parameter of the source C declaration. |
| `href` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_element_get_href ( dom_html_base_element * element , dom_string * * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_element_get_href(element := input_element; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_base_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1408a9bad95dd18c"></a>
## `dom_html_base_element_get_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_element *` | Parameter of the source C declaration. |
| `target` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_element_get_target ( dom_html_base_element * element , dom_string * * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_element_get_target(element := input_element; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_base_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a409fd6f1294959"></a>
## `dom_html_base_element_set_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_element *` | Parameter of the source C declaration. |
| `href` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_element_set_href ( dom_html_base_element * element , dom_string * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_element_set_href(element := input_element; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_base_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53d5854f8f5e6929"></a>
## `dom_html_base_element_set_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_element *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_element_set_target ( dom_html_base_element * element , dom_string * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_element_set_target(element := input_element; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_base_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_base_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0edc7dc2d3bcf1a1"></a>
## `dom_html_base_font_element_get_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Parameter of the source C declaration. |
| `color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_get_color ( dom_html_base_font_element * element , dom_string * * color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_color(element := input_element; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07d69b9359414724"></a>
## `dom_html_base_font_element_get_face`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Parameter of the source C declaration. |
| `face` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_get_face ( dom_html_base_font_element * element , dom_string * * face )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_face(element := input_element; face := input_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4bb710229128f42f"></a>
## `dom_html_base_font_element_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | The dom_html_base_font_element object |
| `size` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_get_size ( dom_html_base_font_element * element , int32_t * size )
```

Get the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_get_size(element := input_element; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L87) · [html_basefont_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L17)


<a id="method-capi_0a9aa90cf2bd5587"></a>
## `dom_html_base_font_element_set_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Parameter of the source C declaration. |
| `color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_set_color ( dom_html_base_font_element * element , dom_string * color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_color(element := input_element; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74f486afd300f24d"></a>
## `dom_html_base_font_element_set_face`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | Parameter of the source C declaration. |
| `face` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_set_face ( dom_html_base_font_element * element , dom_string * face )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_face(element := input_element; face := input_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f78f3014bcacf6b"></a>
## `dom_html_base_font_element_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_base_font_element *` | The dom_html_base_font_element object |
| `size` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_base_font_element_set_size ( dom_html_base_font_element * element , uint32_t size )
```

Set the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_base_font_element_set_size(element := input_element; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_basefont_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_basefont_element.c#L99) · [html_basefont_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_basefont_element.h#L20)


<a id="method-capi_7e1039fad3743f41"></a>
## `dom_html_body_element_get_a_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `a_link` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_a_link ( dom_html_body_element * ele , dom_string * * a_link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_a_link(ele := input_ele; a_link := input_a_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bba7c04a10b3d898"></a>
## `dom_html_body_element_get_background`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `background` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_background ( dom_html_body_element * ele , dom_string * * background )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_background(ele := input_ele; background := input_background)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94aed3daebf1b13f"></a>
## `dom_html_body_element_get_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_bg_color ( dom_html_body_element * ele , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_bg_color(ele := input_ele; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72fd89a7a796a468"></a>
## `dom_html_body_element_get_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `link` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_link ( dom_html_body_element * ele , dom_string * * link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_link(ele := input_ele; link := input_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b78e80036c8c3c9a"></a>
## `dom_html_body_element_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `text` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_text ( dom_html_body_element * ele , dom_string * * text )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_text(ele := input_ele; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_457ba65d8a110718"></a>
## `dom_html_body_element_get_v_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `v_link` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_get_v_link ( dom_html_body_element * ele , dom_string * * v_link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_get_v_link(ele := input_ele; v_link := input_v_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e32b466b0a75950"></a>
## `dom_html_body_element_set_a_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `a_link` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_a_link ( dom_html_body_element * ele , dom_string * a_link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_a_link(ele := input_ele; a_link := input_a_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2f0ae64158fb7d9"></a>
## `dom_html_body_element_set_background`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `background` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_background ( dom_html_body_element * ele , dom_string * background )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_background(ele := input_ele; background := input_background)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46dffe23a80333bc"></a>
## `dom_html_body_element_set_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_bg_color ( dom_html_body_element * ele , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_bg_color(ele := input_ele; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2258a054e7af04dd"></a>
## `dom_html_body_element_set_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `link` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_link ( dom_html_body_element * ele , dom_string * link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_link(ele := input_ele; link := input_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_edf560074a2de5c1"></a>
## `dom_html_body_element_set_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `text` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_text ( dom_html_body_element * ele , dom_string * text )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_text(ele := input_ele; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7581ab1f1024b9db"></a>
## `dom_html_body_element_set_v_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_body_element *` | Parameter of the source C declaration. |
| `v_link` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_body_element_set_v_link ( dom_html_body_element * ele , dom_string * v_link )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_body_element_set_v_link(ele := input_ele; v_link := input_v_link)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_body_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_body_element.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52f2fff9419da087"></a>
## `dom_html_br_element_get_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_br_element *` | Parameter of the source C declaration. |
| `clear` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_br_element_get_clear ( dom_html_br_element * ele , dom_string * * clear )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_br_element_get_clear(ele := input_ele; clear := input_clear)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_br_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a59a8367e7a42c29"></a>
## `dom_html_br_element_set_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_br_element *` | Parameter of the source C declaration. |
| `clear` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_br_element_set_clear ( dom_html_br_element * ele , dom_string * clear )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_br_element_set_clear(ele := input_ele; clear := input_clear)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_br_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_br_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60208146b16e27cc"></a>
## `dom_html_button_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_access_key ( dom_html_button_element * button , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_access_key(button := input_button; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4dae1c164648a04e"></a>
## `dom_html_button_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | The dom_html_button_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_button_element_get_disabled ( dom_html_button_element * button , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_disabled(button := input_button; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)


<a id="method-capi_539bd056c605830e"></a>
## `dom_html_button_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_form ( dom_html_button_element * button , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_form(button := input_button; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11e5d54dbb4f8cb7"></a>
## `dom_html_button_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_name ( dom_html_button_element * button , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_name(button := input_button; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08c336c79b821f00"></a>
## `dom_html_button_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_tab_index ( dom_html_button_element * button , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_tab_index(button := input_button; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f20f751dc5fc6f32"></a>
## `dom_html_button_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_type ( dom_html_button_element * button , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_type(button := input_button; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4949959d8f9c6872"></a>
## `dom_html_button_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_get_value ( dom_html_button_element * button , dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_get_value(button := input_button; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b16a01033af5df4"></a>
## `dom_html_button_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_set_access_key ( dom_html_button_element * button , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_set_access_key(button := input_button; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5d19e4905587996"></a>
## `dom_html_button_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | The dom_html_button_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_button_element_set_disabled ( dom_html_button_element * button , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_set_disabled(button := input_button; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)


<a id="method-capi_5ea35bc137f167ca"></a>
## `dom_html_button_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_set_name ( dom_html_button_element * button , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_set_name(button := input_button; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5459ca240bfbbb7e"></a>
## `dom_html_button_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_set_tab_index ( dom_html_button_element * button , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_set_tab_index(button := input_button; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d57456a6152ba3e"></a>
## `dom_html_button_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `button` | `dom_html_button_element *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_button_element_set_value ( dom_html_button_element * button , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_button_element_set_value(button := input_button; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7506bc762961fdf0"></a>
## `dom_html_canvas_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Parameter of the source C declaration. |
| `height` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_canvas_element_get_height ( dom_html_canvas_element * object , dom_ulong * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_canvas_element_get_height(object := input_object; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_canvas_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3bdd9f33eab8b617"></a>
## `dom_html_canvas_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Parameter of the source C declaration. |
| `width` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_canvas_element_get_width ( dom_html_canvas_element * object , dom_ulong * width )
```

API functions

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_canvas_element_get_width(object := input_object; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_canvas_element.c:148](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_canvas_element.c#L148) · [html_canvas_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L18)


<a id="method-capi_43cb1eeaa0103340"></a>
## `dom_html_canvas_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Parameter of the source C declaration. |
| `height` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_canvas_element_set_height ( dom_html_canvas_element * object , dom_ulong height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_canvas_element_set_height(object := input_object; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_canvas_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1262434212fc57ac"></a>
## `dom_html_canvas_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_canvas_element *` | Parameter of the source C declaration. |
| `width` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_canvas_element_set_width ( dom_html_canvas_element * object , dom_ulong width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_canvas_element_set_width(object := input_object; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_canvas_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_canvas_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5ac8d8709e7ed8b"></a>
## `dom_html_collection_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_collection *` | The dom_html_collection object |
| `len` | `uint32_t *` | The returned length of this collection |

```c
dom_exception dom_html_collection_get_length ( dom_html_collection * col , uint32_t * len )
```

Get the length of this dom_html_collection

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_collection_get_length(col := input_col; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_collection.c:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L109) · [html_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L18)


<a id="method-capi_8b80a3f693bf0f14"></a>
## `dom_html_collection_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_collection *` | The dom_html_collection object |
| `index` | `uint32_t` | The index number based on zero |
| `node` | `struct dom_node * *` | The returned node object |

```c
dom_exception dom_html_collection_item ( dom_html_collection * col , uint32_t index , struct dom_node * * node )
```

Get the node with certain index

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_collection_item(col := input_col; index := input_index; node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_collection.c:152](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L152) · [html_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L20)


<a id="method-capi_5771697c4bcef093"></a>
## `dom_html_collection_named_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_collection *` | The collection |
| `name` | `dom_string *` | The name of target node |
| `node` | `struct dom_node * *` | The returned node object |

```c
dom_exception dom_html_collection_named_item ( dom_html_collection * col , dom_string * name , struct dom_node * * node )
```

Get the node in the collection according name

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_collection_named_item(col := input_col; name := input_name; node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_collection.c:204](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L204) · [html_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L22)


<a id="method-capi_a7deca7081003c9e"></a>
## `dom_html_collection_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_collection *` | The collection object |

```c
void dom_html_collection_ref ( dom_html_collection * col )
```

Claim a reference on this collection

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_collection_ref(col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_collection.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L287) · [html_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L25)


<a id="method-capi_be6f5ab1bcc698e1"></a>
## `dom_html_collection_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_collection *` | The collection object |

```c
void dom_html_collection_unref ( dom_html_collection * col )
```

Relese a reference on this collection

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_collection_unref(col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_collection.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L300) · [html_collection.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L26)


<a id="method-capi_30bb81c92eebf48d"></a>
## `dom_html_directory_element_get_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_directory_element *` | The dom_html_directory_element object |
| `compact` | `bool *` | The status |

```c
dom_exception dom_html_directory_element_get_compact ( dom_html_directory_element * ele , bool * compact )
```

Get the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_directory_element_get_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_directory_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L87) · [html_directory_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L17)


<a id="method-capi_0541ef510d5f5a79"></a>
## `dom_html_directory_element_set_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_directory_element *` | The dom_html_directory_element object |
| `compact` | `bool` | The status |

```c
dom_exception dom_html_directory_element_set_compact ( dom_html_directory_element * ele , bool compact )
```

Set the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_directory_element_set_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_directory_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_directory_element.c#L101) · [html_directory_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_directory_element.h#L20)


<a id="method-capi_1034ffc9327b81f8"></a>
## `dom_html_div_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_div_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_div_element_get_align ( dom_html_div_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_div_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_div_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b573cc7c1b2bf65"></a>
## `dom_html_div_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_div_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_div_element_set_align ( dom_html_div_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_div_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_div_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_div_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7734260b7dfbc7c7"></a>
## `dom_html_dlist_element_get_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_dlist_element *` | The dom_html_dlist_element object |
| `compact` | `bool *` | The status |

```c
dom_exception dom_html_dlist_element_get_compact ( dom_html_dlist_element * ele , bool * compact )
```

Get the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_dlist_element_get_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_dlist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L87) · [html_dlist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L17)


<a id="method-capi_0571ac96515a62ae"></a>
## `dom_html_dlist_element_set_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_dlist_element *` | The dom_html_dlist_element object |
| `compact` | `bool` | The status |

```c
dom_exception dom_html_dlist_element_set_compact ( dom_html_dlist_element * ele , bool compact )
```

Set the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_dlist_element_set_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_dlist_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_dlist_element.c#L101) · [html_dlist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_dlist_element.h#L20)


<a id="method-capi_2d6042ca4a9a953a"></a>
## `dom_html_document_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_close ( dom_html_document * doc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_close(doc := input_doc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d78ec3df0e4ddb0"></a>
## `dom_html_document_get_anchors`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `col` | `struct dom_html_collection * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_anchors ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_anchors(doc := input_doc; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:170](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b86a4433545359bb"></a>
## `dom_html_document_get_applets`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `col` | `struct dom_html_collection * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_applets ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_applets(doc := input_doc; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56d95ac8aa64b198"></a>
## `dom_html_document_get_body`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `body` | `struct dom_html_element * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_body ( dom_html_document * doc , struct dom_html_element * * body )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_body(doc := input_doc; body := input_body)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b34e55e1ee395d36"></a>
## `dom_html_document_get_cookie`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `cookie` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_cookie ( dom_html_document * doc , dom_string * * cookie )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_cookie(doc := input_doc; cookie := input_cookie)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:180](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L180)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a71fc049f61d4f06"></a>
## `dom_html_document_get_domain`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `domain` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_domain ( dom_html_document * doc , dom_string * * domain )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_domain(doc := input_doc; domain := input_domain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a0b65d6f670348a"></a>
## `dom_html_document_get_elements_by_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |
| `list` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_elements_by_name ( dom_html_document * doc , dom_string * name , struct dom_nodelist * * list )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_elements_by_name(doc := input_doc; name := input_name; list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_758854657d378332"></a>
## `dom_html_document_get_forms`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `col` | `struct dom_html_collection * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_forms ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_forms(doc := input_doc; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d54578bfff6911d"></a>
## `dom_html_document_get_images`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `col` | `struct dom_html_collection * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_images ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_images(doc := input_doc; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:130](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7f1e860cde6bd7b"></a>
## `dom_html_document_get_links`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `col` | `struct dom_html_collection * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_links ( dom_html_document * doc , struct dom_html_collection * * col )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_links(doc := input_doc; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c31774732d48d57b"></a>
## `dom_html_document_get_referrer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `referrer` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_referrer ( dom_html_document * doc , dom_string * * referrer )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_referrer(doc := input_doc; referrer := input_referrer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2266bd3d818feb4f"></a>
## `dom_html_document_get_title`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `title` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_title ( dom_html_document * doc , dom_string * * title )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_title(doc := input_doc; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40974c8e2e7ba94e"></a>
## `dom_html_document_get_url`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `url` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_get_url ( dom_html_document * doc , dom_string * * url )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_get_url(doc := input_doc; url := input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79a280436ef449d3"></a>
## `dom_html_document_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_open ( dom_html_document * doc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_open(doc := input_doc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_745ecf98400d488e"></a>
## `dom_html_document_set_body`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `body` | `struct dom_html_element *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_set_body ( dom_html_document * doc , struct dom_html_element * body )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_set_body(doc := input_doc; body := input_body)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd5438b90f324930"></a>
## `dom_html_document_set_cookie`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `cookie` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_set_cookie ( dom_html_document * doc , dom_string * cookie )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_set_cookie(doc := input_doc; cookie := input_cookie)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:189](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d593904c4ce769ef"></a>
## `dom_html_document_set_title`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `title` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_set_title ( dom_html_document * doc , dom_string * title )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_set_title(doc := input_doc; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83eaad055c43b203"></a>
## `dom_html_document_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `text` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_write ( dom_html_document * doc , dom_string * text )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_write(doc := input_doc; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:216](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d22767131226816"></a>
## `dom_html_document_writeln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `doc` | `dom_html_document *` | Parameter of the source C declaration. |
| `text` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_document_writeln ( dom_html_document * doc , dom_string * text )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_document_writeln(doc := input_doc; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_document.h:225](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d7b89e1938a1080"></a>
## `dom_html_element_get_class_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `class_name` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_class_name ( struct dom_html_element * element , dom_string * * class_name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_class_name(element := input_element; class_name := input_class_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:129](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f8ab384c83a01a9"></a>
## `dom_html_element_get_dir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `dir` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_dir ( struct dom_html_element * element , dom_string * * dir )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_dir(element := input_element; dir := input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efc529c4d165a2d3"></a>
## `dom_html_element_get_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `id` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_id ( struct dom_html_element * element , dom_string * * id )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_id(element := input_element; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cea6d9c57a485848"></a>
## `dom_html_element_get_lang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `lang` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_lang ( struct dom_html_element * element , dom_string * * lang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_lang(element := input_element; lang := input_lang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_838ea88fa33e7c3f"></a>
## `dom_html_element_get_tag_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `const struct dom_html_element *` | Parameter of the source C declaration. |
| `type` | `dom_html_element_type *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_tag_type ( const struct dom_html_element * element , dom_html_element_type * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_tag_type(element := input_element; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:149](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0b3157715cea927"></a>
## `dom_html_element_get_title`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `title` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_get_title ( struct dom_html_element * element , dom_string * * title )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_get_title(element := input_element; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c84e56bda071e8f"></a>
## `dom_html_element_set_class_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `class_name` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_set_class_name ( struct dom_html_element * element , dom_string * class_name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_set_class_name(element := input_element; class_name := input_class_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_faa5bbbf4169e4b6"></a>
## `dom_html_element_set_dir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `dir` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_set_dir ( struct dom_html_element * element , dom_string * dir )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_set_dir(element := input_element; dir := input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c511003290f86e7d"></a>
## `dom_html_element_set_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `id` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_set_id ( struct dom_html_element * element , dom_string * id )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_set_id(element := input_element; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8988dd36e8f1fde"></a>
## `dom_html_element_set_lang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `lang` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_set_lang ( struct dom_html_element * element , dom_string * lang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_set_lang(element := input_element; lang := input_lang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a359cd288f3e06b"></a>
## `dom_html_element_set_title`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_element *` | Parameter of the source C declaration. |
| `title` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_html_element_set_title ( struct dom_html_element * element , dom_string * title )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_element_set_title(element := input_element; title := input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_element.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2be6f0c4f588a55"></a>
## `dom_html_field_set_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_field_set_element *` | The dom_html_legend_element object |
| `form` | `dom_html_form_element * *` | The returned dom_html_form_element object |

```c
dom_exception dom_html_field_set_element_get_form ( dom_html_field_set_element * ele , dom_html_form_element * * form )
```

Get the dom_html_form_element object

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_field_set_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)


<a id="method-capi_ccd0616aff9f3258"></a>
## `dom_html_font_element_get_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_get_color ( dom_html_font_element * ele , dom_string * * color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_get_color(ele := input_ele; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d14c0149a7e3d9b"></a>
## `dom_html_font_element_get_face`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `face` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_get_face ( dom_html_font_element * ele , dom_string * * face )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_get_face(ele := input_ele; face := input_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6615621f33c405b"></a>
## `dom_html_font_element_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `size` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_get_size ( dom_html_font_element * ele , dom_string * * size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_get_size(ele := input_ele; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e47ac0d09da1a4d7"></a>
## `dom_html_font_element_set_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_set_color ( dom_html_font_element * ele , dom_string * color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_set_color(ele := input_ele; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8f7589cf5ffd6df"></a>
## `dom_html_font_element_set_face`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `face` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_set_face ( dom_html_font_element * ele , dom_string * face )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_set_face(ele := input_ele; face := input_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3a50cd451e126ca"></a>
## `dom_html_font_element_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_font_element *` | Parameter of the source C declaration. |
| `size` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_font_element_set_size ( dom_html_font_element * ele , dom_string * size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_font_element_set_size(ele := input_ele; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_font_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_font_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf7f068a88a7bdf1"></a>
## `dom_html_form_element_get_accept_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `accept_charset` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_get_accept_charset ( dom_html_form_element * ele , dom_string * * accept_charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_accept_charset(ele := input_ele; accept_charset := input_accept_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_511731d00cf621d7"></a>
## `dom_html_form_element_get_action`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `action` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_get_action ( dom_html_form_element * ele , dom_string * * action )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_action(ele := input_ele; action := input_action)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1687bde682a20db7"></a>
## `dom_html_form_element_get_elements`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | The form object |
| `col` | `struct dom_html_collection * *` | The collection of form controls |

```c
dom_exception dom_html_form_element_get_elements ( dom_html_form_element * ele , struct dom_html_collection * * col )
```

Get the form controls under this form element

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_elements(ele := input_ele; col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)


<a id="method-capi_bb84e603a43c6775"></a>
## `dom_html_form_element_get_enctype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `enctype` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_get_enctype ( dom_html_form_element * ele , dom_string * * enctype )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_enctype(ele := input_ele; enctype := input_enctype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28592d1167b2e5cd"></a>
## `dom_html_form_element_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | The form object |
| `len` | `uint32_t *` | The number of controls |

```c
dom_exception dom_html_form_element_get_length ( dom_html_form_element * ele , uint32_t * len )
```

Get the number of form controls under this form element

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_length(ele := input_ele; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)


<a id="method-capi_de9e437feb9669e9"></a>
## `dom_html_form_element_get_method`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `method` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_get_method ( dom_html_form_element * ele , dom_string * * method )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_method(ele := input_ele; method := input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_748cf4e2c7674602"></a>
## `dom_html_form_element_get_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `target` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_get_target ( dom_html_form_element * ele , dom_string * * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_get_target(ele := input_ele; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4caa5f9232517cf"></a>
## `dom_html_form_element_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | The form object |

```c
dom_exception dom_html_form_element_reset ( dom_html_form_element * ele )
```

Reset this form

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_reset(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)


<a id="method-capi_c246d2a418376b82"></a>
## `dom_html_form_element_set_accept_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `accept_charset` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_set_accept_charset ( dom_html_form_element * ele , dom_string * accept_charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_set_accept_charset(ele := input_ele; accept_charset := input_accept_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85ae3ed7f4bade9e"></a>
## `dom_html_form_element_set_action`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `action` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_set_action ( dom_html_form_element * ele , dom_string * action )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_set_action(ele := input_ele; action := input_action)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cbdae01e628c791"></a>
## `dom_html_form_element_set_enctype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `enctype` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_set_enctype ( dom_html_form_element * ele , dom_string * enctype )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_set_enctype(ele := input_ele; enctype := input_enctype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_149d134424d6c3e6"></a>
## `dom_html_form_element_set_method`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `method` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_set_method ( dom_html_form_element * ele , dom_string * method )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_set_method(ele := input_ele; method := input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9abb2c28aa279855"></a>
## `dom_html_form_element_set_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_form_element_set_target ( dom_html_form_element * ele , dom_string * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_set_target(ele := input_ele; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c78042ced323cd5e"></a>
## `dom_html_form_element_submit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_form_element *` | The form object |

```c
dom_exception dom_html_form_element_submit ( dom_html_form_element * ele )
```

Submit this form

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_form_element_submit(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)


<a id="method-capi_95730103e6e00902"></a>
## `dom_html_frame_element_get_content_document`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `content_document` | `dom_document * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_content_document ( dom_html_frame_element * ele , dom_document * * content_document )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_content_document(ele := input_ele; content_document := input_content_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9531d9e1230ee56f"></a>
## `dom_html_frame_element_get_frame_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `frame_border` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_frame_border ( dom_html_frame_element * element , dom_string * * frame_border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_frame_border(element := input_element; frame_border := input_frame_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1450ffecbc2dadf2"></a>
## `dom_html_frame_element_get_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_long_desc ( dom_html_frame_element * ele , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4b79445e6feb6b7"></a>
## `dom_html_frame_element_get_margin_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `margin_height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_margin_height ( dom_html_frame_element * element , dom_string * * margin_height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_height(element := input_element; margin_height := input_margin_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b2558f25b1e4077"></a>
## `dom_html_frame_element_get_margin_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `margin_width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_margin_width ( dom_html_frame_element * element , dom_string * * margin_width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_margin_width(element := input_element; margin_width := input_margin_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cab28fb174e148d6"></a>
## `dom_html_frame_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_name ( dom_html_frame_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24cebd5d3228323e"></a>
## `dom_html_frame_element_get_no_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_element *` | The dom_html_frame_element object |
| `no_resize` | `bool *` | The status |

```c
dom_exception dom_html_frame_element_get_no_resize ( dom_html_frame_element * ele , bool * no_resize )
```

Get the no_resize property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_no_resize(ele := input_ele; no_resize := input_no_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L87) · [html_frame_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L63)


<a id="method-capi_f78c74dc371f36d4"></a>
## `dom_html_frame_element_get_scrolling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `scrolling` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_scrolling ( dom_html_frame_element * element , dom_string * * scrolling )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_scrolling(element := input_element; scrolling := input_scrolling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7672d615ad4cd300"></a>
## `dom_html_frame_element_get_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `src` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_get_src ( dom_html_frame_element * element , dom_string * * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_get_src(element := input_element; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72886db98b1e9540"></a>
## `dom_html_frame_element_set_frame_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `frame_border` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_frame_border ( dom_html_frame_element * element , dom_string * frame_border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_frame_border(element := input_element; frame_border := input_frame_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5050c28d6db130b"></a>
## `dom_html_frame_element_set_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_long_desc ( dom_html_frame_element * ele , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5deb98598541e078"></a>
## `dom_html_frame_element_set_margin_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `margin_height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_margin_height ( dom_html_frame_element * element , dom_string * margin_height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_height(element := input_element; margin_height := input_margin_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4d6d1af58a17167"></a>
## `dom_html_frame_element_set_margin_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `margin_width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_margin_width ( dom_html_frame_element * element , dom_string * margin_width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_margin_width(element := input_element; margin_width := input_margin_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0de56843edd022b"></a>
## `dom_html_frame_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_name ( dom_html_frame_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7125bfbb82eca3ff"></a>
## `dom_html_frame_element_set_no_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_element *` | The dom_html_frame_element object |
| `no_resize` | `bool` | The status |

```c
dom_exception dom_html_frame_element_set_no_resize ( dom_html_frame_element * ele , bool no_resize )
```

Set the no_resize property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_no_resize(ele := input_ele; no_resize := input_no_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_frame_element.c#L101) · [html_frame_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L60)


<a id="method-capi_9392a28ee25c092a"></a>
## `dom_html_frame_element_set_scrolling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `scrolling` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_scrolling ( dom_html_frame_element * element , dom_string * scrolling )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_scrolling(element := input_element; scrolling := input_scrolling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1c353ac0edb6c9c"></a>
## `dom_html_frame_element_set_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_element *` | Parameter of the source C declaration. |
| `src` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_element_set_src ( dom_html_frame_element * element , dom_string * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_element_set_src(element := input_element; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frame_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frame_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60dbdcf2520fa3b3"></a>
## `dom_html_frame_set_element_get_cols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_set_element *` | Parameter of the source C declaration. |
| `cols` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_set_element_get_cols ( dom_html_frame_set_element * ele , dom_string * * cols )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_cols(ele := input_ele; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frameset_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11dbe57f0d2cd84b"></a>
## `dom_html_frame_set_element_get_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_set_element *` | Parameter of the source C declaration. |
| `rows` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_set_element_get_rows ( dom_html_frame_set_element * element , dom_string * * rows )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_set_element_get_rows(element := input_element; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frameset_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50adab5fbbfd110c"></a>
## `dom_html_frame_set_element_set_cols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_frame_set_element *` | Parameter of the source C declaration. |
| `cols` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_set_element_set_cols ( dom_html_frame_set_element * ele , dom_string * cols )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_cols(ele := input_ele; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frameset_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9545585bb9ffce9a"></a>
## `dom_html_frame_set_element_set_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_frame_set_element *` | Parameter of the source C declaration. |
| `rows` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_frame_set_element_set_rows ( dom_html_frame_set_element * element , dom_string * rows )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_frame_set_element_set_rows(element := input_element; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_frameset_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_frameset_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c6774ccef3fffde"></a>
## `dom_html_head_element_get_profile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_head_element *` | Parameter of the source C declaration. |
| `profile` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_head_element_get_profile ( struct dom_html_head_element * element , dom_string * * profile )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_head_element_get_profile(element := input_element; profile := input_profile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_head_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85027bce02526144"></a>
## `dom_html_head_element_set_profile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_head_element *` | Parameter of the source C declaration. |
| `profile` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_head_element_set_profile ( struct dom_html_head_element * element , dom_string * profile )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_head_element_set_profile(element := input_element; profile := input_profile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_head_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_head_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d1656782be4e8c1"></a>
## `dom_html_heading_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_heading_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_heading_element_get_align ( dom_html_heading_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_heading_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_heading_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a7a6024aa0629e6"></a>
## `dom_html_heading_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_heading_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_heading_element_set_align ( dom_html_heading_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_heading_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_heading_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_heading_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1abaed40a53ea318"></a>
## `dom_html_hr_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_get_align ( dom_html_hr_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2bff823caddce32d"></a>
## `dom_html_hr_element_get_no_shade`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_hr_element *` | The dom_html_hr_element object |
| `no_shade` | `bool *` | The status |

```c
dom_exception dom_html_hr_element_get_no_shade ( dom_html_hr_element * ele , bool * no_shade )
```

Get the no_shade property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_get_no_shade(ele := input_ele; no_shade := input_no_shade)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L87) · [html_hr_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L17)


<a id="method-capi_ec9ee0c6585beed3"></a>
## `dom_html_hr_element_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `size` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_get_size ( dom_html_hr_element * element , dom_string * * size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_get_size(element := input_element; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12ea7eb98d1cfbc2"></a>
## `dom_html_hr_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_get_width ( dom_html_hr_element * ele , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_get_width(ele := input_ele; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f954e5e74ae7a70"></a>
## `dom_html_hr_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_set_align ( dom_html_hr_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9827d1b750fce76"></a>
## `dom_html_hr_element_set_no_shade`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_hr_element *` | The dom_html_hr_element object |
| `no_shade` | `bool` | The status |

```c
dom_exception dom_html_hr_element_set_no_shade ( dom_html_hr_element * ele , bool no_shade )
```

Set the no_shade property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_set_no_shade(ele := input_ele; no_shade := input_no_shade)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_hr_element.c#L101) · [html_hr_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L20)


<a id="method-capi_6b2d5728f392a516"></a>
## `dom_html_hr_element_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `size` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_set_size ( dom_html_hr_element * ele , dom_string * size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_set_size(ele := input_ele; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a84edb39711baccc"></a>
## `dom_html_hr_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_hr_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_hr_element_set_width ( dom_html_hr_element * ele , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_hr_element_set_width(ele := input_ele; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_hr_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_hr_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b6dee0ec45cb7dc"></a>
## `dom_html_html_element_get_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_html_element *` | Parameter of the source C declaration. |
| `version` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_html_element_get_version ( struct dom_html_html_element * element , dom_string * * version )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_html_element_get_version(element := input_element; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_html_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2c650457db8d7ed"></a>
## `dom_html_html_element_set_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `struct dom_html_html_element *` | Parameter of the source C declaration. |
| `version` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_html_element_set_version ( struct dom_html_html_element * element , dom_string * version )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_html_element_set_version(element := input_element; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_html_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_html_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50cee3c4d4c2950b"></a>
## `dom_html_iframe_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_align ( dom_html_iframe_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9d2dc7bfb2ea65d"></a>
## `dom_html_iframe_element_get_content_document`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | The dom_html_iframe_element object |
| `content_document` | `dom_document * *` | The returned status |

```c
dom_exception dom_html_iframe_element_get_content_document ( dom_html_iframe_element * ele , dom_document * * content_document )
```

Get the content_document property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_content_document(ele := input_ele; content_document := input_content_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_iframe_element.c#L199) · [html_iframe_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L78)


<a id="method-capi_93d4605cb708bae3"></a>
## `dom_html_iframe_element_get_frame_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `frame_border` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_frame_border ( dom_html_iframe_element * element , dom_string * * frame_border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_frame_border(element := input_element; frame_border := input_frame_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1447aa2fc6f5762b"></a>
## `dom_html_iframe_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_height ( dom_html_iframe_element * element , dom_string * * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_height(element := input_element; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_810188a857e656bb"></a>
## `dom_html_iframe_element_get_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_long_desc ( dom_html_iframe_element * ele , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd33570d632c5bb7"></a>
## `dom_html_iframe_element_get_margin_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `margin_height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_margin_height ( dom_html_iframe_element * element , dom_string * * margin_height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_height(element := input_element; margin_height := input_margin_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4ad5a8355bccb5f"></a>
## `dom_html_iframe_element_get_margin_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `margin_width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_margin_width ( dom_html_iframe_element * element , dom_string * * margin_width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_margin_width(element := input_element; margin_width := input_margin_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb5a418e38a6c4dc"></a>
## `dom_html_iframe_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_name ( dom_html_iframe_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88e8cb1cd59e35c6"></a>
## `dom_html_iframe_element_get_scrolling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `scrolling` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_scrolling ( dom_html_iframe_element * element , dom_string * * scrolling )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_scrolling(element := input_element; scrolling := input_scrolling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_048b0649a5b819b4"></a>
## `dom_html_iframe_element_get_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `src` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_src ( dom_html_iframe_element * element , dom_string * * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_src(element := input_element; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c05700b3c33bb5db"></a>
## `dom_html_iframe_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_get_width ( dom_html_iframe_element * element , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_get_width(element := input_element; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6359f6226d10801"></a>
## `dom_html_iframe_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_align ( dom_html_iframe_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1feda9872e30cb5"></a>
## `dom_html_iframe_element_set_frame_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `frame_border` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_frame_border ( dom_html_iframe_element * element , dom_string * frame_border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_frame_border(element := input_element; frame_border := input_frame_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28f2d2b90243a398"></a>
## `dom_html_iframe_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_height ( dom_html_iframe_element * element , dom_string * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_height(element := input_element; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe3c955b486c20e4"></a>
## `dom_html_iframe_element_set_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_long_desc ( dom_html_iframe_element * ele , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_long_desc(ele := input_ele; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5b74775b0491fe4"></a>
## `dom_html_iframe_element_set_margin_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `margin_height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_margin_height ( dom_html_iframe_element * element , dom_string * margin_height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_height(element := input_element; margin_height := input_margin_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64a5e0daeb352054"></a>
## `dom_html_iframe_element_set_margin_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `margin_width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_margin_width ( dom_html_iframe_element * element , dom_string * margin_width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_margin_width(element := input_element; margin_width := input_margin_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87781663236e25e8"></a>
## `dom_html_iframe_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_name ( dom_html_iframe_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3c3201529f8a0d5"></a>
## `dom_html_iframe_element_set_scrolling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `scrolling` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_scrolling ( dom_html_iframe_element * element , dom_string * scrolling )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_scrolling(element := input_element; scrolling := input_scrolling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70ef1e8a7c10e6b0"></a>
## `dom_html_iframe_element_set_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `src` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_src ( dom_html_iframe_element * element , dom_string * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_src(element := input_element; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_027d2b6b63600135"></a>
## `dom_html_iframe_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_iframe_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_iframe_element_set_width ( dom_html_iframe_element * element , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_iframe_element_set_width(element := input_element; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_iframe_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_iframe_element.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e59ab68e8ad3d79"></a>
## `dom_html_image_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_align ( dom_html_image_element * image , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_align(image := input_image; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_270ae065e89b3a5f"></a>
## `dom_html_image_element_get_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_alt ( dom_html_image_element * image , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_alt(image := input_image; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d67268888aa1406d"></a>
## `dom_html_image_element_get_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `border` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_border ( dom_html_image_element * image , dom_string * * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_border(image := input_image; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5dbd08a5802f8f0"></a>
## `dom_html_image_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `height` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_height ( dom_html_image_element * image , dom_ulong * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_height(image := input_image; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70628f97947afbf0"></a>
## `dom_html_image_element_get_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `hspace` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_hspace ( dom_html_image_element * image , dom_ulong * hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_hspace(image := input_image; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6bfc9964ffe6aa22"></a>
## `dom_html_image_element_get_is_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_image_element *` | The dom_html_image_element object |
| `is_map` | `bool *` | The status |

```c
dom_exception dom_html_image_element_get_is_map ( dom_html_image_element * ele , bool * is_map )
```

Get the is_map property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_is_map(ele := input_ele; is_map := input_is_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.c:252](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L252) · [html_image_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L86)


<a id="method-capi_6a9bfbc1f91a6289"></a>
## `dom_html_image_element_get_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_long_desc ( dom_html_image_element * image , dom_string * * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_long_desc(image := input_image; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bcc6c8a1584e411"></a>
## `dom_html_image_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_name ( dom_html_image_element * image , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_name(image := input_image; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7fbd190f9ffd8440"></a>
## `dom_html_image_element_get_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `src` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_src ( dom_html_image_element * image , dom_string * * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_src(image := input_image; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2356923ddb028de1"></a>
## `dom_html_image_element_get_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_use_map ( dom_html_image_element * image , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_use_map(image := input_image; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_657f2fa93ffc765c"></a>
## `dom_html_image_element_get_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `vspace` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_vspace ( dom_html_image_element * image , dom_ulong * vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_vspace(image := input_image; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b29c50e550657ae"></a>
## `dom_html_image_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `width` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_get_width ( dom_html_image_element * image , dom_ulong * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_get_width(image := input_image; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e829e32044e877d7"></a>
## `dom_html_image_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_align ( dom_html_image_element * image , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_align(image := input_image; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_873a69dfdc8a3147"></a>
## `dom_html_image_element_set_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_alt ( dom_html_image_element * image , dom_string * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_alt(image := input_image; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c35775acd8e41df"></a>
## `dom_html_image_element_set_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `border` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_border ( dom_html_image_element * image , dom_string * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_border(image := input_image; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6271f66bb712f65f"></a>
## `dom_html_image_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `height` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_height ( dom_html_image_element * image , dom_ulong height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_height(image := input_image; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f17c7e3146e84d0"></a>
## `dom_html_image_element_set_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `hspace` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_hspace ( dom_html_image_element * image , dom_ulong hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_hspace(image := input_image; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49c47008ed6c8ad9"></a>
## `dom_html_image_element_set_is_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_image_element *` | The dom_html_image_element object |
| `is_map` | `bool` | The status |

```c
dom_exception dom_html_image_element_set_is_map ( dom_html_image_element * ele , bool is_map )
```

Set the is_map property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_is_map(ele := input_ele; is_map := input_is_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.c:266](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_image_element.c#L266) · [html_image_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L89)


<a id="method-capi_44fe7d51fb490555"></a>
## `dom_html_image_element_set_long_desc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `long_desc` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_long_desc ( dom_html_image_element * image , dom_string * long_desc )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_long_desc(image := input_image; long_desc := input_long_desc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52d897eb37042889"></a>
## `dom_html_image_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_name ( dom_html_image_element * image , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_name(image := input_image; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c360c6e7ccb9466"></a>
## `dom_html_image_element_set_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `src` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_src ( dom_html_image_element * image , dom_string * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_src(image := input_image; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba920c62b60384cb"></a>
## `dom_html_image_element_set_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_use_map ( dom_html_image_element * image , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_use_map(image := input_image; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9fac7d69d80931e"></a>
## `dom_html_image_element_set_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `vspace` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_vspace ( dom_html_image_element * image , dom_ulong vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_vspace(image := input_image; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf01553d280e449b"></a>
## `dom_html_image_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `image` | `dom_html_image_element *` | Parameter of the source C declaration. |
| `width` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_image_element_set_width ( dom_html_image_element * image , dom_ulong width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_image_element_set_width(image := input_image; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_image_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_image_element.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55465c380e16d950"></a>
## `dom_html_input_element_blur`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_input_element *` | The form object |

```c
dom_exception dom_html_input_element_blur ( dom_html_input_element * ele )
```

Blur this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_blur(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)


<a id="method-capi_f5814ba39534c6c3"></a>
## `dom_html_input_element_click`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_input_element *` | The form object |

```c
dom_exception dom_html_input_element_click ( dom_html_input_element * ele )
```

Click this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_click(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)


<a id="method-capi_6786063f49a1ee52"></a>
## `dom_html_input_element_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_input_element *` | The form object |

```c
dom_exception dom_html_input_element_focus ( dom_html_input_element * ele )
```

Focus this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_focus(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)


<a id="method-capi_7ca57ad5a28fb272"></a>
## `dom_html_input_element_get_accept`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `accept` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_accept ( dom_html_input_element * input , dom_string * * accept )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_accept(input := input_input; accept := input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7153e33a136344b7"></a>
## `dom_html_input_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_access_key ( dom_html_input_element * input , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_access_key(input := input_input; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_390a8211bc3367d0"></a>
## `dom_html_input_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_align ( dom_html_input_element * input , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_align(input := input_input; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18f02fae6dd59242"></a>
## `dom_html_input_element_get_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_alt ( dom_html_input_element * input , dom_string * * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_alt(input := input_input; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_382893322c54de57"></a>
## `dom_html_input_element_get_checked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `checked` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_checked ( dom_html_input_element * input , bool * checked )
```

Get the checked property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_checked(input := input_input; checked := input_checked)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)


<a id="method-capi_6d67032cc2a46a01"></a>
## `dom_html_input_element_get_default_checked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `default_checked` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_default_checked ( dom_html_input_element * input , bool * default_checked )
```

Get the defaultChecked property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_default_checked(input := input_input; default_checked := input_default_checked)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)


<a id="method-capi_7fda0491e39f2897"></a>
## `dom_html_input_element_get_default_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `default_value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_default_value ( dom_html_input_element * input , dom_string * * default_value )
```

Get the defaultValue property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_default_value(input := input_input; default_value := input_default_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)


<a id="method-capi_2cd56a0038463e07"></a>
## `dom_html_input_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_input_element_get_disabled ( dom_html_input_element * input , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_disabled(input := input_input; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)


<a id="method-capi_0d3f24070fdf8bbb"></a>
## `dom_html_input_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_form ( dom_html_input_element * input , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_form(input := input_input; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8b4940db58b1269"></a>
## `dom_html_input_element_get_max_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `max_length` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_max_length ( dom_html_input_element * input , int32_t * max_length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_max_length(input := input_input; max_length := input_max_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9c637c65ca4e62b"></a>
## `dom_html_input_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_name ( dom_html_input_element * input , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_name(input := input_input; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ede9d40d39a46322"></a>
## `dom_html_input_element_get_read_only`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `read_only` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_read_only ( dom_html_input_element * input , bool * read_only )
```

Get the readOnly property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_read_only(input := input_input; read_only := input_read_only)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)


<a id="method-capi_ebd2ef10d7ef2f3d"></a>
## `dom_html_input_element_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `size` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_size ( dom_html_input_element * input , dom_ulong * size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_size(input := input_input; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c7d45c526673c73"></a>
## `dom_html_input_element_get_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `src` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_src ( dom_html_input_element * input , dom_string * * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_src(input := input_input; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_722e2265af08847f"></a>
## `dom_html_input_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_tab_index ( dom_html_input_element * input , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_tab_index(input := input_input; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8455057e974dcab1"></a>
## `dom_html_input_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_type ( dom_html_input_element * input , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_type(input := input_input; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_401414b6842cf83e"></a>
## `dom_html_input_element_get_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_use_map ( dom_html_input_element * input , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_use_map(input := input_input; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef69e3801d2bf568"></a>
## `dom_html_input_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_get_value ( dom_html_input_element * input , dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_get_value(input := input_input; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0cdcd96195f1c242"></a>
## `dom_html_input_element_select`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_input_element *` | The form object |

```c
dom_exception dom_html_input_element_select ( dom_html_input_element * ele )
```

Select this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_select(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)


<a id="method-capi_676c5496b7514b67"></a>
## `dom_html_input_element_set_accept`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `accept` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_accept ( dom_html_input_element * input , dom_string * accept )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_accept(input := input_input; accept := input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36d7faa55b8e6f22"></a>
## `dom_html_input_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_access_key ( dom_html_input_element * input , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_access_key(input := input_input; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_482d13d40748a60b"></a>
## `dom_html_input_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_align ( dom_html_input_element * input , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_align(input := input_input; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d966aa62c648f77"></a>
## `dom_html_input_element_set_alt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `alt` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_alt ( dom_html_input_element * input , dom_string * alt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_alt(input := input_input; alt := input_alt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2425e0d08692d18a"></a>
## `dom_html_input_element_set_checked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `checked` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_checked ( dom_html_input_element * input , bool checked )
```

Set the checked property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_checked(input := input_input; checked := input_checked)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)


<a id="method-capi_2ec129e88aa6052e"></a>
## `dom_html_input_element_set_default_checked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `default_checked` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_default_checked ( dom_html_input_element * input , bool default_checked )
```

Set the defaultChecked property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_default_checked(input := input_input; default_checked := input_default_checked)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)


<a id="method-capi_8f4bc41b617746d9"></a>
## `dom_html_input_element_set_default_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `default_value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_default_value ( dom_html_input_element * input , dom_string * default_value )
```

Set the defaultValue property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_default_value(input := input_input; default_value := input_default_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)


<a id="method-capi_931ef66083aee89a"></a>
## `dom_html_input_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_input_element_set_disabled ( dom_html_input_element * input , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_disabled(input := input_input; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)


<a id="method-capi_4758bbbf1a5d2fb2"></a>
## `dom_html_input_element_set_max_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `max_length` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_max_length ( dom_html_input_element * input , uint32_t max_length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_max_length(input := input_input; max_length := input_max_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b902b24ebb479cfd"></a>
## `dom_html_input_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_name ( dom_html_input_element * input , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_name(input := input_input; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33674863fbfd973e"></a>
## `dom_html_input_element_set_read_only`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | The dom_html_input_element object |
| `read_only` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_read_only ( dom_html_input_element * input , bool read_only )
```

Set the readOnly property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_read_only(input := input_input; read_only := input_read_only)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)


<a id="method-capi_d638dec61d6b0114"></a>
## `dom_html_input_element_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `size` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_size ( dom_html_input_element * input , dom_ulong size )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_size(input := input_input; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b69e9358d3491e7"></a>
## `dom_html_input_element_set_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `src` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_src ( dom_html_input_element * input , dom_string * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_src(input := input_input; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_801c60260a23a4a3"></a>
## `dom_html_input_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_tab_index ( dom_html_input_element * input , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_tab_index(input := input_input; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b16655879bbcc0ce"></a>
## `dom_html_input_element_set_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_use_map ( dom_html_input_element * input , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_use_map(input := input_input; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3eeed90a8ad2a9a5"></a>
## `dom_html_input_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `dom_html_input_element *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_input_element_set_value ( dom_html_input_element * input , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_input_element_set_value(input := input_input; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47daf23bcb4b4c70"></a>
## `dom_html_isindex_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | The dom_html_isindex_element |
| `form` | `struct dom_html_form_element * *` | The form element |

```c
dom_exception dom_html_isindex_element_get_form ( dom_html_isindex_element * ele , struct dom_html_form_element * * form )
```

Get the form element which contains this element

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_isindex_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)


<a id="method-capi_9293c2578e0adf88"></a>
## `dom_html_isindex_element_get_prompt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | Parameter of the source C declaration. |
| `prompt` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_isindex_element_get_prompt ( dom_html_isindex_element * ele , dom_string * * prompt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_isindex_element_get_prompt(ele := input_ele; prompt := input_prompt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_isindex_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2f515a745ad74de"></a>
## `dom_html_isindex_element_set_prompt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_isindex_element *` | Parameter of the source C declaration. |
| `prompt` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_isindex_element_set_prompt ( dom_html_isindex_element * ele , dom_string * prompt )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_isindex_element_set_prompt(ele := input_ele; prompt := input_prompt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_isindex_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8be4cbea49bd8977"></a>
## `dom_html_label_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_label_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_label_element_get_access_key ( dom_html_label_element * ele , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_label_element_get_access_key(ele := input_ele; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b42e50bc2d8e7d76"></a>
## `dom_html_label_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_label_element *` | The dom_html_label_element object |
| `form` | `dom_html_form_element * *` | The returned dom_htmlform_element object |

```c
dom_exception dom_html_label_element_get_form ( dom_html_label_element * ele , dom_html_form_element * * form )
```

Get the dom_html_form_element object

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_label_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)


<a id="method-capi_21dc87df11428144"></a>
## `dom_html_label_element_get_html_for`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_label_element *` | Parameter of the source C declaration. |
| `html_for` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_label_element_get_html_for ( dom_html_label_element * ele , dom_string * * html_for )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_label_element_get_html_for(ele := input_ele; html_for := input_html_for)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_726bcc992c9cba30"></a>
## `dom_html_label_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_label_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_label_element_set_access_key ( dom_html_label_element * ele , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_label_element_set_access_key(ele := input_ele; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9665f8ece46a1e88"></a>
## `dom_html_label_element_set_html_for`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_label_element *` | Parameter of the source C declaration. |
| `html_for` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_label_element_set_html_for ( dom_html_label_element * ele , dom_string * html_for )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_label_element_set_html_for(ele := input_ele; html_for := input_html_for)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b409000bba9f9df5"></a>
## `dom_html_legend_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_legend_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_legend_element_get_access_key ( dom_html_legend_element * element , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_legend_element_get_access_key(element := input_element; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_legend_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e46ffbce9863e02a"></a>
## `dom_html_legend_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_legend_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_legend_element_get_align ( dom_html_legend_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_legend_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_legend_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c64015770f9fc4ec"></a>
## `dom_html_legend_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_legend_element *` | The dom_html_legend_element object |
| `form` | `dom_html_form_element * *` | The returned dom_html_form_element object |

```c
dom_exception dom_html_legend_element_get_form ( dom_html_legend_element * ele , dom_html_form_element * * form )
```

Get the dom_html_form_element object

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_legend_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)


<a id="method-capi_70b2d557b411a381"></a>
## `dom_html_legend_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_legend_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_legend_element_set_access_key ( dom_html_legend_element * element , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_legend_element_set_access_key(element := input_element; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_legend_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36d3b3942eee1b96"></a>
## `dom_html_legend_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_legend_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_legend_element_set_align ( dom_html_legend_element * ele , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_legend_element_set_align(ele := input_ele; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_legend_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb6078bd07e44dbf"></a>
## `dom_html_li_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_li_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_li_element_get_type ( dom_html_li_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_li_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_li_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0521480ab0582fd7"></a>
## `dom_html_li_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_li_element *` | The dom_html_li_element object |
| `value` | `dom_long *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_li_element_get_value ( dom_html_li_element * ele , dom_long * value )
```

Get the value Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_li_element_get_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_li_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L87) · [html_li_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L19)


<a id="method-capi_2cab307926b1f108"></a>
## `dom_html_li_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_li_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_li_element_set_type ( dom_html_li_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_li_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_li_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c1556691d23648a"></a>
## `dom_html_li_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_li_element *` | The dom_html_li_element object |
| `value` | `dom_long` | Parameter of the source C declaration. |

```c
dom_exception dom_html_li_element_set_value ( dom_html_li_element * ele , dom_long value )
```

Set the value Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_li_element_set_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_li_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_li_element.c#L99) · [html_li_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_li_element.h#L22)


<a id="method-capi_ceb51e58f3a0c9b8"></a>
## `dom_html_link_element_get_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_charset ( dom_html_link_element * ele , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_charset(ele := input_ele; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7da1ed8c9cd5c8e6"></a>
## `dom_html_link_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | The dom_html_link_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_link_element_get_disabled ( dom_html_link_element * ele , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.c:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L88) · [html_link_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L17)


<a id="method-capi_2a5d5be5f32e7f01"></a>
## `dom_html_link_element_get_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `href` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_href ( dom_html_link_element * ele , dom_string * * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_href(ele := input_ele; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52919d4f14701941"></a>
## `dom_html_link_element_get_hreflang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `hreflang` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_hreflang ( dom_html_link_element * ele , dom_string * * hreflang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_hreflang(ele := input_ele; hreflang := input_hreflang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aefe105bb496c3de"></a>
## `dom_html_link_element_get_media`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `media` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_media ( dom_html_link_element * ele , dom_string * * media )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_media(ele := input_ele; media := input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f480c82c7595279"></a>
## `dom_html_link_element_get_rel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `rel` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_rel ( dom_html_link_element * ele , dom_string * * rel )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_rel(ele := input_ele; rel := input_rel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75dbc5adb35feaef"></a>
## `dom_html_link_element_get_rev`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `rev` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_rev ( dom_html_link_element * ele , dom_string * * rev )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_rev(ele := input_ele; rev := input_rev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7125f17f4940eab"></a>
## `dom_html_link_element_get_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `target` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_target ( dom_html_link_element * ele , dom_string * * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_target(ele := input_ele; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a1ce7a8f921027d"></a>
## `dom_html_link_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_get_type ( dom_html_link_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abf16f58a7222a2f"></a>
## `dom_html_link_element_set_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_charset ( dom_html_link_element * ele , dom_string * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_charset(ele := input_ele; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38a255db1e79acb2"></a>
## `dom_html_link_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | The dom_html_link_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_link_element_set_disabled ( dom_html_link_element * ele , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.c:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_link_element.c#L102) · [html_link_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L20)


<a id="method-capi_38a94e49a11de336"></a>
## `dom_html_link_element_set_href`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `href` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_href ( dom_html_link_element * ele , dom_string * href )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_href(ele := input_ele; href := input_href)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96ad213cb6e9453a"></a>
## `dom_html_link_element_set_hreflang`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `hreflang` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_hreflang ( dom_html_link_element * ele , dom_string * hreflang )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_hreflang(ele := input_ele; hreflang := input_hreflang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1cd2519116c12fe"></a>
## `dom_html_link_element_set_media`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `media` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_media ( dom_html_link_element * ele , dom_string * media )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_media(ele := input_ele; media := input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9eb0e54bab615c21"></a>
## `dom_html_link_element_set_rel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `rel` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_rel ( dom_html_link_element * ele , dom_string * rel )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_rel(ele := input_ele; rel := input_rel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a32e0766f7960cad"></a>
## `dom_html_link_element_set_rev`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `rev` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_rev ( dom_html_link_element * ele , dom_string * rev )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_rev(ele := input_ele; rev := input_rev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23b282b9bf008455"></a>
## `dom_html_link_element_set_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `target` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_target ( dom_html_link_element * ele , dom_string * target )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_target(ele := input_ele; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_244a6647ebe9ec62"></a>
## `dom_html_link_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_link_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_link_element_set_type ( dom_html_link_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_link_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_link_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_link_element.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0798b1968b3f98f"></a>
## `dom_html_map_element_get_areas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_map_element *` | The dom_html_map_element object |
| `areas` | `dom_html_collection * *` | The returned dom_html_collection object |

```c
dom_exception dom_html_map_element_get_areas ( dom_html_map_element * ele , dom_html_collection * * areas )
```

Get the areas property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_map_element_get_areas(ele := input_ele; areas := input_areas)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_map_element.c:205](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_map_element.c#L205) · [html_map_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L25)


<a id="method-capi_6af88a98190ca9c8"></a>
## `dom_html_map_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_map_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_map_element_get_name ( dom_html_map_element * ele , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_map_element_get_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_map_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cea96c66c5894016"></a>
## `dom_html_map_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_map_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_map_element_set_name ( dom_html_map_element * ele , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_map_element_set_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_map_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_map_element.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31025f73f526ada3"></a>
## `dom_html_menu_element_get_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_menu_element *` | The dom_html_menu_element object |
| `compact` | `bool *` | The status |

```c
dom_exception dom_html_menu_element_get_compact ( dom_html_menu_element * ele , bool * compact )
```

Get the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_menu_element_get_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_menu_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L87) · [html_menu_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L17)


<a id="method-capi_6b3e802bbe7b39a0"></a>
## `dom_html_menu_element_set_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_menu_element *` | The dom_html_menu_element object |
| `compact` | `bool` | The status |

```c
dom_exception dom_html_menu_element_set_compact ( dom_html_menu_element * ele , bool compact )
```

Set the compact property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_menu_element_set_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_menu_element.c:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_menu_element.c#L101) · [html_menu_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_menu_element.h#L20)


<a id="method-capi_5af734f40497c23d"></a>
## `dom_html_meta_element_get_content`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `content` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_get_content ( dom_html_meta_element * ele , dom_string * * content )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_get_content(ele := input_ele; content := input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:15](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_004bc4421db0f779"></a>
## `dom_html_meta_element_get_http_equiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `http_equiv` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_get_http_equiv ( dom_html_meta_element * ele , dom_string * * http_equiv )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_get_http_equiv(ele := input_ele; http_equiv := input_http_equiv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cbdca6dab67646a"></a>
## `dom_html_meta_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_get_name ( dom_html_meta_element * ele , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_get_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb3171381a113d44"></a>
## `dom_html_meta_element_get_scheme`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `scheme` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_get_scheme ( dom_html_meta_element * ele , dom_string * * scheme )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_get_scheme(ele := input_ele; scheme := input_scheme)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c119d16d02f9cb56"></a>
## `dom_html_meta_element_set_content`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `content` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_set_content ( dom_html_meta_element * ele , dom_string * content )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_set_content(ele := input_ele; content := input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64cab9d07cabad98"></a>
## `dom_html_meta_element_set_http_equiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `http_equiv` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_set_http_equiv ( dom_html_meta_element * ele , dom_string * http_equiv )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_set_http_equiv(ele := input_ele; http_equiv := input_http_equiv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_25f46a2611f526b8"></a>
## `dom_html_meta_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_set_name ( dom_html_meta_element * ele , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_set_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f8d1c4c5877f752"></a>
## `dom_html_meta_element_set_scheme`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_meta_element *` | Parameter of the source C declaration. |
| `scheme` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_meta_element_set_scheme ( dom_html_meta_element * ele , dom_string * scheme )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_meta_element_set_scheme(ele := input_ele; scheme := input_scheme)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_meta_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_meta_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83bb31acadd4ec2f"></a>
## `dom_html_mod_element_get_cite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Parameter of the source C declaration. |
| `cite` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_mod_element_get_cite ( dom_html_mod_element * ele , dom_string * * cite )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_mod_element_get_cite(ele := input_ele; cite := input_cite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_mod_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e19d3891d29e9588"></a>
## `dom_html_mod_element_get_date_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Parameter of the source C declaration. |
| `date_time` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_mod_element_get_date_time ( dom_html_mod_element * ele , dom_string * * date_time )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_mod_element_get_date_time(ele := input_ele; date_time := input_date_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_mod_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b25532eca33301d4"></a>
## `dom_html_mod_element_set_cite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Parameter of the source C declaration. |
| `cite` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_mod_element_set_cite ( dom_html_mod_element * ele , dom_string * cite )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_mod_element_set_cite(ele := input_ele; cite := input_cite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_mod_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c34e5c5b5f949d95"></a>
## `dom_html_mod_element_set_date_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_mod_element *` | Parameter of the source C declaration. |
| `date_time` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_mod_element_set_date_time ( dom_html_mod_element * ele , dom_string * date_time )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_mod_element_set_date_time(ele := input_ele; date_time := input_date_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_mod_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_mod_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2842094c11291b9"></a>
## `dom_html_object_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_align ( dom_html_object_element * object , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_align(object := input_object; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13be4bffc367081e"></a>
## `dom_html_object_element_get_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `archive` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_archive ( dom_html_object_element * object , dom_string * * archive )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_archive(object := input_object; archive := input_archive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_398c693a057404de"></a>
## `dom_html_object_element_get_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `border` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_border ( dom_html_object_element * object , dom_string * * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_border(object := input_object; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55ede9614fdf5094"></a>
## `dom_html_object_element_get_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_code ( dom_html_object_element * object , dom_string * * code )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_code(object := input_object; code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16950719823a6fa2"></a>
## `dom_html_object_element_get_code_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code_base` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_code_base ( dom_html_object_element * object , dom_string * * code_base )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_code_base(object := input_object; code_base := input_code_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17f4bd675617e476"></a>
## `dom_html_object_element_get_code_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code_type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_code_type ( dom_html_object_element * object , dom_string * * code_type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_code_type(object := input_object; code_type := input_code_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2be378bc177468d9"></a>
## `dom_html_object_element_get_content_document`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `content_document` | `dom_document * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_content_document ( dom_html_object_element * object , dom_document * * content_document )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_content_document(object := input_object; content_document := input_content_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:126](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0407533a87107d31"></a>
## `dom_html_object_element_get_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `data` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_data ( dom_html_object_element * object , dom_string * * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_data(object := input_object; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5c8ddff79c1b447"></a>
## `dom_html_object_element_get_declare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `declare` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_declare ( dom_html_object_element * ele , bool * declare )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_declare(ele := input_ele; declare := input_declare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63617727dbe9cafd"></a>
## `dom_html_object_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_form ( dom_html_object_element * ele , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a60761464e4e066"></a>
## `dom_html_object_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_height ( dom_html_object_element * object , dom_string * * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_height(object := input_object; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfe511fbca34bd21"></a>
## `dom_html_object_element_get_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `hspace` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_hspace ( dom_html_object_element * object , int32_t * hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_hspace(object := input_object; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f512721edaa8532e"></a>
## `dom_html_object_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_name ( dom_html_object_element * object , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_name(object := input_object; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c2c26b4e5336b81"></a>
## `dom_html_object_element_get_standby`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `standby` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_standby ( dom_html_object_element * object , dom_string * * standby )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_standby(object := input_object; standby := input_standby)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d49732ad2012a1c5"></a>
## `dom_html_object_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_tab_index ( dom_html_object_element * object , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_tab_index(object := input_object; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_259e17b97aa8432f"></a>
## `dom_html_object_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_type ( dom_html_object_element * object , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_type(object := input_object; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd53723288836a62"></a>
## `dom_html_object_element_get_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_use_map ( dom_html_object_element * object , dom_string * * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_use_map(object := input_object; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_545d02f402d0fe8f"></a>
## `dom_html_object_element_get_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `vspace` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_vspace ( dom_html_object_element * object , int32_t * vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_vspace(object := input_object; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_320991ecd1590978"></a>
## `dom_html_object_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_get_width ( dom_html_object_element * object , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_get_width(object := input_object; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:102](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da5db566effda1d8"></a>
## `dom_html_object_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_align ( dom_html_object_element * object , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_align(object := input_object; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4fb71d98ea3ce46"></a>
## `dom_html_object_element_set_archive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `archive` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_archive ( dom_html_object_element * object , dom_string * archive )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_archive(object := input_object; archive := input_archive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92469c796b6ff96d"></a>
## `dom_html_object_element_set_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `border` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_border ( dom_html_object_element * object , dom_string * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_border(object := input_object; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7215c826d99e40b"></a>
## `dom_html_object_element_set_code`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_code ( dom_html_object_element * object , dom_string * code )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_code(object := input_object; code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47f2b12cf3e0f2c4"></a>
## `dom_html_object_element_set_code_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code_base` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_code_base ( dom_html_object_element * object , dom_string * code_base )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_code_base(object := input_object; code_base := input_code_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8254ee7065b1c4ce"></a>
## `dom_html_object_element_set_code_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `code_type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_code_type ( dom_html_object_element * object , dom_string * code_type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_code_type(object := input_object; code_type := input_code_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e40494dda87b8690"></a>
## `dom_html_object_element_set_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `data` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_data ( dom_html_object_element * object , dom_string * data )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_data(object := input_object; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_977989ab3a244f45"></a>
## `dom_html_object_element_set_declare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `declare` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_declare ( dom_html_object_element * ele , bool declare )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_declare(ele := input_ele; declare := input_declare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d66c1efe398f7950"></a>
## `dom_html_object_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_height ( dom_html_object_element * object , dom_string * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_height(object := input_object; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d43ed3cfdb9b044"></a>
## `dom_html_object_element_set_hspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `hspace` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_hspace ( dom_html_object_element * object , uint32_t hspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_hspace(object := input_object; hspace := input_hspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff4b325b906e02b8"></a>
## `dom_html_object_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_name ( dom_html_object_element * object , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_name(object := input_object; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f72ad3ccabdab38"></a>
## `dom_html_object_element_set_standby`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `standby` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_standby ( dom_html_object_element * object , dom_string * standby )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_standby(object := input_object; standby := input_standby)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46c8aed4972cfabc"></a>
## `dom_html_object_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_tab_index ( dom_html_object_element * object , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_tab_index(object := input_object; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_130cc9f7adec57be"></a>
## `dom_html_object_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_type ( dom_html_object_element * object , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_type(object := input_object; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cdd4867e13fad46"></a>
## `dom_html_object_element_set_use_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `use_map` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_use_map ( dom_html_object_element * object , dom_string * use_map )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_use_map(object := input_object; use_map := input_use_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e894325f432c4106"></a>
## `dom_html_object_element_set_vspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `vspace` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_vspace ( dom_html_object_element * object , uint32_t vspace )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_vspace(object := input_object; vspace := input_vspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_083c827596cc8a08"></a>
## `dom_html_object_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `object` | `dom_html_object_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_object_element_set_width ( dom_html_object_element * object , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_object_element_set_width(object := input_object; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_object_element.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_627845216757a3d8"></a>
## `dom_html_olist_element_get_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | The dom_html_olist_element object |
| `compact` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_get_compact ( dom_html_olist_element * ele , bool * compact )
```

Get the compact Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_get_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L87) · [html_olist_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L18)


<a id="method-capi_23a36ed829811be4"></a>
## `dom_html_olist_element_get_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | The dom_html_olist_element object |
| `start` | `dom_long *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_get_start ( dom_html_olist_element * ele , dom_long * start )
```

Get the start Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_get_start(ele := input_ele; start := input_start)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.c:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L111) · [html_olist_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L24)


<a id="method-capi_84c97fa240693846"></a>
## `dom_html_olist_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_get_type ( dom_html_olist_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8608881e7ec0779b"></a>
## `dom_html_olist_element_set_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | The dom_html_olist_element object |
| `compact` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_set_compact ( dom_html_olist_element * ele , bool compact )
```

Set the compact Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_set_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L99) · [html_olist_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L21)


<a id="method-capi_8edcbe65c25e0f9e"></a>
## `dom_html_olist_element_set_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | The dom_html_olist_element object |
| `start` | `dom_long` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_set_start ( dom_html_olist_element * ele , dom_long start )
```

Set the start Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_set_start(ele := input_ele; start := input_start)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_olist_element.c#L123) · [html_olist_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L27)


<a id="method-capi_56028b3332958680"></a>
## `dom_html_olist_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_olist_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_olist_element_set_type ( dom_html_olist_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_olist_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_olist_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_olist_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2809e42120f79bc3"></a>
## `dom_html_opt_group_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | The dom_html_opt_group_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_opt_group_element_get_disabled ( dom_html_opt_group_element * opt_group , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_disabled(opt_group := input_opt_group; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_opt_group_element.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L90) · [html_opt_group_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L21)


<a id="method-capi_ddccbd493f1616c9"></a>
## `dom_html_opt_group_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_opt_group_element_get_form ( dom_html_opt_group_element * opt_group , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d80d1b6826934ae"></a>
## `dom_html_opt_group_element_get_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Parameter of the source C declaration. |
| `label` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_opt_group_element_get_label ( dom_html_opt_group_element * opt_group , dom_string * * label )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_opt_group_element_get_label(opt_group := input_opt_group; label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_opt_group_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_711d37fbaef524e9"></a>
## `dom_html_opt_group_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | The dom_html_opt_group_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_opt_group_element_set_disabled ( dom_html_opt_group_element * opt_group , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_disabled(opt_group := input_opt_group; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_opt_group_element.c:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_opt_group_element.c#L104) · [html_opt_group_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L24)


<a id="method-capi_0900db0ebfb5e66d"></a>
## `dom_html_opt_group_element_set_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opt_group` | `dom_html_opt_group_element *` | Parameter of the source C declaration. |
| `label` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_opt_group_element_set_label ( dom_html_opt_group_element * opt_group , dom_string * label )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_opt_group_element_set_label(opt_group := input_opt_group; label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_opt_group_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6064da74e61ddc54"></a>
## `dom_html_option_element_get_default_selected`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `default_selected` | `bool *` | Pointer to location to receive value |

```c
dom_exception dom_html_option_element_get_default_selected ( dom_html_option_element * option , bool * default_selected )
```

Get the defaultSelected property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_default_selected(option := input_option; default_selected := input_default_selected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)


<a id="method-capi_953bb1c777e43382"></a>
## `dom_html_option_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_option_element_get_disabled ( dom_html_option_element * option , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_disabled(option := input_option; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)


<a id="method-capi_28613e4d7584f674"></a>
## `dom_html_option_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_option_element_get_form ( dom_html_option_element * option , dom_html_form_element * * form )
```

Public APIs

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_form(option := input_option; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)


<a id="method-capi_c5a177184d7d8e78"></a>
## `dom_html_option_element_get_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `index` | `int32_t *` | Pointer to receive zero-based index |

```c
dom_exception dom_html_option_element_get_index ( dom_html_option_element * option , int32_t * index )
```

Obtain the index of this option in its parent

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_index(option := input_option; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)


<a id="method-capi_f37746753c57f07e"></a>
## `dom_html_option_element_get_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `label` | `dom_string * *` | Pointer to location to receive label |

```c
dom_exception dom_html_option_element_get_label ( dom_html_option_element * option , dom_string * * label )
```

Get the label property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_label(option := input_option; label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)


<a id="method-capi_6e42eb4232eee980"></a>
## `dom_html_option_element_get_selected`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `selected` | `bool *` | The returned status |

```c
dom_exception dom_html_option_element_get_selected ( dom_html_option_element * option , bool * selected )
```

Get the selected property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_selected(option := input_option; selected := input_selected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)


<a id="method-capi_fc27b625ad228843"></a>
## `dom_html_option_element_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `text` | `dom_string * *` | Pointer to location to receive text |

```c
dom_exception dom_html_option_element_get_text ( dom_html_option_element * option , dom_string * * text )
```

Get the text contained in the option

**Result:** DOM_NO_ERR on success, appropriate error otherwise

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_text(option := input_option; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)


<a id="method-capi_ebb5b5fc905c9d34"></a>
## `dom_html_option_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `value` | `dom_string * *` | Pointer to location to receive property value |

```c
dom_exception dom_html_option_element_get_value ( dom_html_option_element * option , dom_string * * value )
```

Get the value property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_get_value(option := input_option; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)


<a id="method-capi_df040ba60c044e13"></a>
## `dom_html_option_element_set_default_selected`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `default_selected` | `bool` | New value for property |

```c
dom_exception dom_html_option_element_set_default_selected ( dom_html_option_element * option , bool default_selected )
```

Set the defaultSelected property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_set_default_selected(option := input_option; default_selected := input_default_selected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)


<a id="method-capi_fd1ee1bc775e5e4f"></a>
## `dom_html_option_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_option_element_set_disabled ( dom_html_option_element * option , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_set_disabled(option := input_option; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)


<a id="method-capi_a4eee432c9262df7"></a>
## `dom_html_option_element_set_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `label` | `dom_string *` | Label value |

```c
dom_exception dom_html_option_element_set_label ( dom_html_option_element * option , dom_string * label )
```

Set the label property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_set_label(option := input_option; label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)


<a id="method-capi_19b85361600d53a0"></a>
## `dom_html_option_element_set_selected`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `selected` | `bool` | The status |

```c
dom_exception dom_html_option_element_set_selected ( dom_html_option_element * option , bool selected )
```

Set the selected property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_set_selected(option := input_option; selected := input_selected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)


<a id="method-capi_3e97334399bfadd4"></a>
## `dom_html_option_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `option` | `dom_html_option_element *` | The dom_html_option_element object |
| `value` | `dom_string *` | Property value |

```c
dom_exception dom_html_option_element_set_value ( dom_html_option_element * option , dom_string * value )
```

Set the value property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_option_element_set_value(option := input_option; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)


<a id="method-capi_b9cd26c0e24f905c"></a>
## `dom_html_options_collection_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | The dom_html_options_collection object |
| `len` | `uint32_t *` | The returned length of this collection |

```c
dom_exception dom_html_options_collection_get_length ( dom_html_options_collection * col , uint32_t * len )
```

Get the length of this dom_html_options_collection

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_get_length(col := input_col; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)


<a id="method-capi_efc58562932d9a07"></a>
## `dom_html_options_collection_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | The dom_html_options_collection object |
| `index` | `uint32_t` | The index number based on zero |
| `node` | `struct dom_node * *` | The returned node object |

```c
dom_exception dom_html_options_collection_item ( dom_html_options_collection * col , uint32_t index , struct dom_node * * node )
```

Get the node with certain index

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_item(col := input_col; index := input_index; node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)


<a id="method-capi_01728e8500111ac8"></a>
## `dom_html_options_collection_named_item`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | The collection |
| `name` | `dom_string *` | The name of target node |
| `node` | `struct dom_node * *` | The returned node object |

```c
dom_exception dom_html_options_collection_named_item ( dom_html_options_collection * col , dom_string * name , struct dom_node * * node )
```

Get the node in the collection according name

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_named_item(col := input_col; name := input_name; node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)


<a id="method-capi_d182eee94abb5bfe"></a>
## `dom_html_options_collection_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | Parameter of the source C declaration. |

```c
void dom_html_options_collection_ref ( dom_html_options_collection * col )
```

Claim a reference on this collection

col  The collection object

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_ref(col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)


<a id="method-capi_f2f4baafd8a6c2be"></a>
## `dom_html_options_collection_set_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | The dom_html_options_collection object |
| `len` | `uint32_t` | The length of this collection to be set |

```c
dom_exception dom_html_options_collection_set_length ( dom_html_options_collection * col , uint32_t len )
```

Set the length of this dom_html_options_collection

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_set_length(col := input_col; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)


<a id="method-capi_1c8e692e399103c1"></a>
## `dom_html_options_collection_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `dom_html_options_collection *` | Parameter of the source C declaration. |

```c
void dom_html_options_collection_unref ( dom_html_options_collection * col )
```

Relese a reference on this collection

col  The collection object

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_options_collection_unref(col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)


<a id="method-capi_d331d9a9e74d1387"></a>
## `dom_html_paragraph_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_paragraph_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_paragraph_element_get_align ( dom_html_paragraph_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_paragraph_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_paragraph_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24853993c2922203"></a>
## `dom_html_paragraph_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_paragraph_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_paragraph_element_set_align ( dom_html_paragraph_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_paragraph_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_paragraph_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_paragraph_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_686bb1682e00f2a2"></a>
## `dom_html_param_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_get_name ( dom_html_param_element * element , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_get_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5e9f4f3c793d490"></a>
## `dom_html_param_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_get_type ( dom_html_param_element * element , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_get_type(element := input_element; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff15db6b376d8f6f"></a>
## `dom_html_param_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_get_value ( dom_html_param_element * ele , dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_get_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7bd58ba8e5fd4af"></a>
## `dom_html_param_element_get_value_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `value_type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_get_value_type ( dom_html_param_element * ele , dom_string * * value_type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_get_value_type(ele := input_ele; value_type := input_value_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fa0071ee2ee6958"></a>
## `dom_html_param_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_set_name ( dom_html_param_element * element , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_set_name(element := input_element; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4a15f00f5a709c0"></a>
## `dom_html_param_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_set_type ( dom_html_param_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d0c4450e4a2e349"></a>
## `dom_html_param_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_set_value ( dom_html_param_element * ele , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_set_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_248a8758a30142cf"></a>
## `dom_html_param_element_set_value_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_param_element *` | Parameter of the source C declaration. |
| `value_type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_param_element_set_value_type ( dom_html_param_element * ele , dom_string * value_type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_param_element_set_value_type(ele := input_ele; value_type := input_value_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_param_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_param_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59e9bc499e30e9f1"></a>
## `dom_html_pre_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_pre_element *` | The dom_html_pre_element object |
| `width` | `dom_long *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_pre_element_get_width ( dom_html_pre_element * element , dom_long * width )
```

Get the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_pre_element_get_width(element := input_element; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_pre_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L87) · [html_pre_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L19)


<a id="method-capi_8e8e71714324d2a8"></a>
## `dom_html_pre_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_pre_element *` | The dom_html_pre_element object |
| `width` | `dom_long` | Parameter of the source C declaration. |

```c
dom_exception dom_html_pre_element_set_width ( dom_html_pre_element * element , dom_long width )
```

Set the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_pre_element_set_width(element := input_element; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_pre_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_pre_element.c#L99) · [html_pre_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_pre_element.h#L22)


<a id="method-capi_bf03b70c1c4007fe"></a>
## `dom_html_quote_element_get_cite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_quote_element *` | Parameter of the source C declaration. |
| `cite` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_quote_element_get_cite ( dom_html_quote_element * element , dom_string * * cite )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_quote_element_get_cite(element := input_element; cite := input_cite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_quote_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e34944334faae38"></a>
## `dom_html_quote_element_set_cite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_quote_element *` | Parameter of the source C declaration. |
| `cite` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_quote_element_set_cite ( dom_html_quote_element * element , dom_string * cite )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_quote_element_set_cite(element := input_element; cite := input_cite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_quote_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_quote_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14d70a3053cc4998"></a>
## `dom_html_script_element_get_async`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `async` | `bool *` | If the script is asynchronous |

```c
dom_exception dom_html_script_element_get_async ( dom_html_script_element * ele , bool * async )
```

Get the async property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_async(ele := input_ele; async := input_async)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L223) · [html_script_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L39)


<a id="method-capi_140eb60c24f406d1"></a>
## `dom_html_script_element_get_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_get_charset ( dom_html_script_element * ele , dom_string * * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_charset(ele := input_ele; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d91acd652e37defc"></a>
## `dom_html_script_element_get_defer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `defer` | `bool *` | The status |

```c
dom_exception dom_html_script_element_get_defer ( dom_html_script_element * ele , bool * defer )
```

Get the defer property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_defer(ele := input_ele; defer := input_defer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L195) · [html_script_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L33)


<a id="method-capi_50e8ebaebb4186e0"></a>
## `dom_html_script_element_get_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `event` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_get_event ( dom_html_script_element * element , dom_string * * event )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_event(element := input_element; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bebd2df0553fb1a"></a>
## `dom_html_script_element_get_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `flags` | `dom_html_script_element_flags *` | Where to fill out the flags |

```c
dom_exception dom_html_script_element_get_flags ( dom_html_script_element * ele , dom_html_script_element_flags * flags )
```

Read the internal node flags

**Result:** DOM_NO_ERR on success

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_flags(ele := input_ele; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L279) · [html_script_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L27)


<a id="method-capi_2efbf7ca99e61e2e"></a>
## `dom_html_script_element_get_html_for`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `html_for` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_get_html_for ( dom_html_script_element * element , dom_string * * html_for )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_html_for(element := input_element; html_for := input_html_for)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c1a785346584cae6"></a>
## `dom_html_script_element_get_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `src` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_get_src ( dom_html_script_element * ele , dom_string * * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_src(ele := input_ele; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a18aef44e8a5188b"></a>
## `dom_html_script_element_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_script_element *` | The dom_html_script_element object |
| `text` | `dom_string * *` | The returned dom_string object |

```c
dom_exception dom_html_script_element_get_text ( dom_html_script_element * element , dom_string * * text )
```

Get the text property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_text(element := input_element; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:251](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L251) · [html_script_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L45)


<a id="method-capi_35b32f9fbc35b974"></a>
## `dom_html_script_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_get_type ( dom_html_script_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d7db2515ec738fa"></a>
## `dom_html_script_element_set_async`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `async` | `bool` | If the script is asynchronous |

```c
dom_exception dom_html_script_element_set_async ( dom_html_script_element * ele , bool async )
```

Set the async property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_async(ele := input_ele; async := input_async)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:237](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L237) · [html_script_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L42)


<a id="method-capi_31d803238e17a5d8"></a>
## `dom_html_script_element_set_charset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `charset` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_set_charset ( dom_html_script_element * ele , dom_string * charset )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_charset(ele := input_ele; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12478cd0f63b29a0"></a>
## `dom_html_script_element_set_defer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `defer` | `bool` | The status |

```c
dom_exception dom_html_script_element_set_defer ( dom_html_script_element * ele , bool defer )
```

Set the defer property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_defer(ele := input_ele; defer := input_defer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:209](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L209) · [html_script_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L36)


<a id="method-capi_09a5bb87eae0c804"></a>
## `dom_html_script_element_set_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `event` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_set_event ( dom_html_script_element * ele , dom_string * event )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_event(ele := input_ele; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13bcd835af4136e3"></a>
## `dom_html_script_element_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | The dom_html_script_element object |
| `flags` | `dom_html_script_element_flags` | The flags to retain |

```c
dom_exception dom_html_script_element_set_flags ( dom_html_script_element * ele , dom_html_script_element_flags flags )
```

Set the internal node flags

**Result:** DOM_NO_ERR on success

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_flags(ele := input_ele; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:298](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L298) · [html_script_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L30)


<a id="method-capi_d8ec4c56e86144ff"></a>
## `dom_html_script_element_set_html_for`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `html_for` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_set_html_for ( dom_html_script_element * element , dom_string * html_for )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_html_for(element := input_element; html_for := input_html_for)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9d73bd2799da372"></a>
## `dom_html_script_element_set_src`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `src` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_set_src ( dom_html_script_element * ele , dom_string * src )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_src(ele := input_ele; src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed7a68525e8bfe1b"></a>
## `dom_html_script_element_set_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_script_element *` | The dom_html_script_element object |
| `text` | `dom_string *` | The dom_string value to be set |

```c
dom_exception dom_html_script_element_set_text ( dom_html_script_element * element , dom_string * text )
```

Set the text property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_text(element := input_element; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_script_element.c#L265) · [html_script_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L48)


<a id="method-capi_8035f33ac346d87f"></a>
## `dom_html_script_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_script_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_script_element_set_type ( dom_html_script_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_script_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_script_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae2fef6cdc3bf79b"></a>
## `dom_html_select_element_blur`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `struct dom_html_select_element *` | Element to blur |

```c
dom_exception dom_html_select_element_blur ( struct dom_html_select_element * ele )
```

Blur this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_blur(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)


<a id="method-capi_bff1061d97c5f181"></a>
## `dom_html_select_element_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `struct dom_html_select_element *` | Element to focus |

```c
dom_exception dom_html_select_element_focus ( struct dom_html_select_element * ele )
```

Focus this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_focus(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)


<a id="method-capi_f6e2d958cf0e1ec0"></a>
## `dom_html_select_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_select_element_get_disabled ( dom_html_select_element * ele , bool * disabled )
```

Whether this element is disabled

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)


<a id="method-capi_2700b8990220d450"></a>
## `dom_html_select_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The dom_html_select_element object |
| `form` | `dom_html_form_element * *` | Pointer to location to receive form |

```c
dom_exception dom_html_select_element_get_form ( dom_html_select_element * ele , dom_html_form_element * * form )
```

Get the form associated with a select

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_form(ele := input_ele; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)


<a id="method-capi_7dab384888552642"></a>
## `dom_html_select_element_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `len` | `uint32_t *` | The returned len |

```c
dom_exception dom_html_select_element_get_length ( dom_html_select_element * ele , uint32_t * len )
```

Get the number of options in this select element

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_length(ele := input_ele; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)


<a id="method-capi_8a40ba97213a57e3"></a>
## `dom_html_select_element_get_multiple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `multiple` | `bool *` | The returned status |

```c
dom_exception dom_html_select_element_get_multiple ( dom_html_select_element * ele , bool * multiple )
```

Whether this element can be multiple selected

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_multiple(ele := input_ele; multiple := input_multiple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)


<a id="method-capi_dbd2c5732153f61c"></a>
## `dom_html_select_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `name` | `dom_string * *` | Pointer to location to receive name |

```c
dom_exception dom_html_select_element_get_name ( dom_html_select_element * ele , dom_string * * name )
```

Get the name property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)


<a id="method-capi_2db8606d1ad09627"></a>
## `dom_html_select_element_get_selected_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `index` | `int32_t *` | The returned index |

```c
dom_exception dom_html_select_element_get_selected_index ( dom_html_select_element * ele , int32_t * index )
```

Get the ordinal index of the selected option

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_selected_index(ele := input_ele; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)


<a id="method-capi_2f7aac0e6793d12e"></a>
## `dom_html_select_element_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `size` | `int32_t *` | Pointer to location to receive size |

```c
dom_exception dom_html_select_element_get_size ( dom_html_select_element * ele , int32_t * size )
```

Get the size property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_size(ele := input_ele; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)


<a id="method-capi_9c3174129deb0c8f"></a>
## `dom_html_select_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `tab_index` | `int32_t *` | Pointer to location to receive tab index |

```c
dom_exception dom_html_select_element_get_tab_index ( dom_html_select_element * ele , int32_t * tab_index )
```

Get the tabindex property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_tab_index(ele := input_ele; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)


<a id="method-capi_e4f5fb370fb547a6"></a>
## `dom_html_select_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The Select element |
| `type` | `dom_string * *` | Pointer to location to receive type |

```c
dom_exception dom_html_select_element_get_type ( dom_html_select_element * ele , dom_string * * type )
```

Get the type of selection control

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)


<a id="method-capi_7b009e187169dd64"></a>
## `dom_html_select_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `value` | `dom_string * *` | Pointer to location to receive value |

```c
dom_exception dom_html_select_element_get_value ( dom_html_select_element * ele , dom_string * * value )
```

Get the value of this form control

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_get_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)


<a id="method-capi_f1c90ccabe7672af"></a>
## `dom_html_select_element_remove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | Parameter of the source C declaration. |
| `index` | `int32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_select_element_remove ( dom_html_select_element * ele , int32_t index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_remove(ele := input_ele; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_313f2d68462bba87"></a>
## `dom_html_select_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `disabled` | `bool` | The disabled status |

```c
dom_exception dom_html_select_element_set_disabled ( dom_html_select_element * ele , bool disabled )
```

Set the disabled status of this element

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)


<a id="method-capi_9459654aa2d4df38"></a>
## `dom_html_select_element_set_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `len` | `uint32_t` | The new len |

```c
dom_exception dom_html_select_element_set_length ( dom_html_select_element * ele , uint32_t len )
```

Set the number of options in this select element

**Result:** DOM_NOT_SUPPORTED_ERR.

todo: how to deal with set the len of the children option objects?

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_length(ele := input_ele; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)


<a id="method-capi_aca48347373e92de"></a>
## `dom_html_select_element_set_multiple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `multiple` | `bool` | The status |

```c
dom_exception dom_html_select_element_set_multiple ( dom_html_select_element * ele , bool multiple )
```

Set whether this element can be multiple selected

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_multiple(ele := input_ele; multiple := input_multiple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)


<a id="method-capi_013cd27fd0d87091"></a>
## `dom_html_select_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `name` | `dom_string *` | New name |

```c
dom_exception dom_html_select_element_set_name ( dom_html_select_element * ele , dom_string * name )
```

Set the name property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_name(ele := input_ele; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)


<a id="method-capi_687b7f7b915f167a"></a>
## `dom_html_select_element_set_selected_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The element object |
| `index` | `int32_t` | The new index |

```c
dom_exception dom_html_select_element_set_selected_index ( dom_html_select_element * ele , int32_t index )
```

Set the ordinal index of the selected option

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_selected_index(ele := input_ele; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)


<a id="method-capi_3d4d14ddae1d214d"></a>
## `dom_html_select_element_set_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `size` | `int32_t` | New size |

```c
dom_exception dom_html_select_element_set_size ( dom_html_select_element * ele , int32_t size )
```

Set the size property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_size(ele := input_ele; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)


<a id="method-capi_50893561f482bab5"></a>
## `dom_html_select_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `tab_index` | `int32_t` | New tab index |

```c
dom_exception dom_html_select_element_set_tab_index ( dom_html_select_element * ele , int32_t tab_index )
```

Set the tabindex property

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_tab_index(ele := input_ele; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)


<a id="method-capi_63bb3f731f5c16d9"></a>
## `dom_html_select_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_select_element *` | The select element |
| `value` | `dom_string *` | New value |

```c
dom_exception dom_html_select_element_set_value ( dom_html_select_element * ele , dom_string * value )
```

Set the value of this form control

**Result:** DOM_NO_ERR on success, appropriate error otherwise.

**Call shape:**

```lm2
document\dom\libdom\dom_html_select_element_set_value(ele := input_ele; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)


<a id="method-capi_a953227ae1c3ade5"></a>
## `dom_html_style_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | The dom_html_style_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_style_element_get_disabled ( dom_html_style_element * ele , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_get_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.c:186](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L186) · [html_style_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L17)


<a id="method-capi_ee8e0c707531e0a7"></a>
## `dom_html_style_element_get_media`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | Parameter of the source C declaration. |
| `media` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_style_element_get_media ( dom_html_style_element * ele , dom_string * * media )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_get_media(ele := input_ele; media := input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dbfc8a4ece276c1"></a>
## `dom_html_style_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_style_element_get_type ( dom_html_style_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a126254fad832068"></a>
## `dom_html_style_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | The dom_html_style_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_style_element_set_disabled ( dom_html_style_element * ele , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_set_disabled(ele := input_ele; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_style_element.c#L200) · [html_style_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L20)


<a id="method-capi_83a5eb617cd907ac"></a>
## `dom_html_style_element_set_media`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | Parameter of the source C declaration. |
| `media` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_style_element_set_media ( dom_html_style_element * ele , dom_string * media )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_set_media(ele := input_ele; media := input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89ed5f2db4086f3c"></a>
## `dom_html_style_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_style_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_style_element_set_type ( dom_html_style_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_style_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_style_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_style_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92c26a22fb15da4d"></a>
## `dom_html_table_caption_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_caption_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_caption_element_get_align ( dom_html_table_caption_element * element , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_caption_element_get_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecaption_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37ceaa49e088f954"></a>
## `dom_html_table_caption_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_caption_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_caption_element_set_align ( dom_html_table_caption_element * element , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_caption_element_set_align(element := input_element; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecaption_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7d350bfe7d4102a"></a>
## `dom_html_table_cell_element_get_abbr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `abbr` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_abbr ( dom_html_table_cell_element * table_cell , dom_string * * abbr )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_abbr(table_cell := input_table_cell; abbr := input_abbr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4cdfb9873347d45"></a>
## `dom_html_table_cell_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_align ( dom_html_table_cell_element * table_cell , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_align(table_cell := input_table_cell; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfe2b16d7c54f89e"></a>
## `dom_html_table_cell_element_get_axis`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `axis` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_axis ( dom_html_table_cell_element * table_cell , dom_string * * axis )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_axis(table_cell := input_table_cell; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17590f593e60a8ce"></a>
## `dom_html_table_cell_element_get_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_bg_color ( dom_html_table_cell_element * table_cell , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_bg_color(table_cell := input_table_cell; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36bb363bc8925b74"></a>
## `dom_html_table_cell_element_get_cell_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `cell_index` | `dom_long *` | The status |

```c
dom_exception dom_html_table_cell_element_get_cell_index ( dom_html_table_cell_element * table_cell , dom_long * cell_index )
```

Get the cell_index property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_cell_index(table_cell := input_table_cell; cell_index := input_cell_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L200) · [html_tablecell_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L20)


<a id="method-capi_7f868f00aa2d40fb"></a>
## `dom_html_table_cell_element_get_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_ch ( dom_html_table_cell_element * table_cell , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch(table_cell := input_table_cell; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfce7067d6a52461"></a>
## `dom_html_table_cell_element_get_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_ch_off ( dom_html_table_cell_element * table_cell , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_ch_off(table_cell := input_table_cell; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_123dd34c02f75b50"></a>
## `dom_html_table_cell_element_get_col_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `col_span` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_col_span ( dom_html_table_cell_element * table_cell , dom_ulong * col_span )
```

Get the col_span property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_col_span(table_cell := input_table_cell; col_span := input_col_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L259) · [html_tablecell_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L89)


<a id="method-capi_cde79d56d0761f98"></a>
## `dom_html_table_cell_element_get_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `headers` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_headers ( dom_html_table_cell_element * table_cell , dom_string * * headers )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_headers(table_cell := input_table_cell; headers := input_headers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54a6e7774694bb5b"></a>
## `dom_html_table_cell_element_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `height` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_height ( dom_html_table_cell_element * table_cell , dom_string * * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_height(table_cell := input_table_cell; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f0d2eda9a8362ba"></a>
## `dom_html_table_cell_element_get_no_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `no_wrap` | `bool *` | The status |

```c
dom_exception dom_html_table_cell_element_get_no_wrap ( dom_html_table_cell_element * ele , bool * no_wrap )
```

Get the no_wrap property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_no_wrap(ele := input_ele; no_wrap := input_no_wrap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L315) · [html_tablecell_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L101)


<a id="method-capi_2b2ddcda1f3bd3ea"></a>
## `dom_html_table_cell_element_get_row_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `row_span` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_row_span ( dom_html_table_cell_element * table_cell , dom_ulong * row_span )
```

Get the row_span property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_row_span(table_cell := input_table_cell; row_span := input_row_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L287) · [html_tablecell_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L95)


<a id="method-capi_81c0fa5bb5b7616e"></a>
## `dom_html_table_cell_element_get_scope`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `scope` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_scope ( dom_html_table_cell_element * table_cell , dom_string * * scope )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_scope(table_cell := input_table_cell; scope := input_scope)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_951da6b1e9efd2ef"></a>
## `dom_html_table_cell_element_get_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_v_align ( dom_html_table_cell_element * table_cell , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_v_align(table_cell := input_table_cell; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86a09224c66186af"></a>
## `dom_html_table_cell_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_get_width ( dom_html_table_cell_element * table_cell , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_get_width(table_cell := input_table_cell; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16251a62351470e8"></a>
## `dom_html_table_cell_element_set_abbr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `abbr` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_abbr ( dom_html_table_cell_element * table_cell , dom_string * abbr )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_abbr(table_cell := input_table_cell; abbr := input_abbr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_761932a50f00ae73"></a>
## `dom_html_table_cell_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_align ( dom_html_table_cell_element * table_cell , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_align(table_cell := input_table_cell; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b363352cd55f243"></a>
## `dom_html_table_cell_element_set_axis`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `axis` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_axis ( dom_html_table_cell_element * table_cell , dom_string * axis )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_axis(table_cell := input_table_cell; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd55cbd896cf7ec8"></a>
## `dom_html_table_cell_element_set_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_bg_color ( dom_html_table_cell_element * table_cell , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_bg_color(table_cell := input_table_cell; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c10295c2f1675b29"></a>
## `dom_html_table_cell_element_set_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_ch ( dom_html_table_cell_element * table_cell , dom_string * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch(table_cell := input_table_cell; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13906546941367b8"></a>
## `dom_html_table_cell_element_set_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_ch_off ( dom_html_table_cell_element * table_cell , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_ch_off(table_cell := input_table_cell; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_159b4f81ac0ba10a"></a>
## `dom_html_table_cell_element_set_col_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `col_span` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_col_span ( dom_html_table_cell_element * table_cell , dom_ulong col_span )
```

Set the col_span property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_col_span(table_cell := input_table_cell; col_span := input_col_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:273](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L273) · [html_tablecell_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L92)


<a id="method-capi_370080f7cec285e7"></a>
## `dom_html_table_cell_element_set_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `headers` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_headers ( dom_html_table_cell_element * table_cell , dom_string * headers )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_headers(table_cell := input_table_cell; headers := input_headers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e85be3f2f20ce6e9"></a>
## `dom_html_table_cell_element_set_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `height` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_height ( dom_html_table_cell_element * table_cell , dom_string * height )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_height(table_cell := input_table_cell; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf6e827514eb137c"></a>
## `dom_html_table_cell_element_set_no_wrap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `no_wrap` | `bool` | The status |

```c
dom_exception dom_html_table_cell_element_set_no_wrap ( dom_html_table_cell_element * ele , bool no_wrap )
```

Set the no_wrap property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_no_wrap(ele := input_ele; no_wrap := input_no_wrap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:329](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L329) · [html_tablecell_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L104)


<a id="method-capi_be8b498e7419e589"></a>
## `dom_html_table_cell_element_set_row_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | The dom_html_table_cell_element object |
| `row_span` | `dom_ulong` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_row_span ( dom_html_table_cell_element * table_cell , dom_ulong row_span )
```

Set the row_span property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_row_span(table_cell := input_table_cell; row_span := input_row_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.c:301](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L301) · [html_tablecell_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L98)


<a id="method-capi_df498e9ac430510c"></a>
## `dom_html_table_cell_element_set_scope`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `scope` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_scope ( dom_html_table_cell_element * table_cell , dom_string * scope )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_scope(table_cell := input_table_cell; scope := input_scope)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8297dd3719a733f4"></a>
## `dom_html_table_cell_element_set_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_v_align ( dom_html_table_cell_element * table_cell , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_v_align(table_cell := input_table_cell; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c29e0f4cf591fcf"></a>
## `dom_html_table_cell_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_cell` | `dom_html_table_cell_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_cell_element_set_width ( dom_html_table_cell_element * table_cell , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_cell_element_set_width(table_cell := input_table_cell; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecell_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf086ae0d6395a37"></a>
## `dom_html_table_col_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_align ( dom_html_table_col_element * table_col , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_align(table_col := input_table_col; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c188e2f953473ffa"></a>
## `dom_html_table_col_element_get_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_ch ( dom_html_table_col_element * table_col , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch(table_col := input_table_col; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1a97c9144dca986"></a>
## `dom_html_table_col_element_get_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_ch_off ( dom_html_table_col_element * table_col , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_ch_off(table_col := input_table_col; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4be38122f1e9ea17"></a>
## `dom_html_table_col_element_get_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | The dom_html_table_col_element object |
| `span` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_span ( dom_html_table_col_element * table_col , int32_t * span )
```

Get the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_span(table_col := input_table_col; span := input_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L87) · [html_tablecol_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L48)


<a id="method-capi_34a9e439966816da"></a>
## `dom_html_table_col_element_get_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_v_align ( dom_html_table_col_element * table_col , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_v_align(table_col := input_table_col; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08845ddee151fd97"></a>
## `dom_html_table_col_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_get_width ( dom_html_table_col_element * table_col , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_get_width(table_col := input_table_col; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24f7aa8afa3d9984"></a>
## `dom_html_table_col_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_align ( dom_html_table_col_element * table_col , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_align(table_col := input_table_col; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7138dffad50a6383"></a>
## `dom_html_table_col_element_set_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_ch ( dom_html_table_col_element * table_col , dom_string * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch(table_col := input_table_col; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b1e2d6f4ee2d606"></a>
## `dom_html_table_col_element_set_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_ch_off ( dom_html_table_col_element * table_col , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_ch_off(table_col := input_table_col; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35be6466d55cf723"></a>
## `dom_html_table_col_element_set_span`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | The dom_html_table_col_element object |
| `span` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_span ( dom_html_table_col_element * table_col , uint32_t span )
```

Set the width Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_span(table_col := input_table_col; span := input_span)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L99) · [html_tablecol_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L51)


<a id="method-capi_7ae555027d82ab74"></a>
## `dom_html_table_col_element_set_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_v_align ( dom_html_table_col_element * table_col , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_v_align(table_col := input_table_col; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee5c98835baa2ed1"></a>
## `dom_html_table_col_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_col` | `dom_html_table_col_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_col_element_set_width ( dom_html_table_col_element * table_col , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_col_element_set_width(table_col := input_table_col; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablecol_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_187f090cba1fc744"></a>
## `dom_html_table_element_create_caption`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `caption` | `dom_html_element * *` | The Status |

```c
dom_exception dom_html_table_element_create_caption ( dom_html_table_element * element , dom_html_element * * caption )
```

Get or Create the table caption

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_create_caption(element := input_element; caption := input_caption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:445](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L445) · [html_table_element.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L100)


<a id="method-capi_cb193551fd4a003f"></a>
## `dom_html_table_element_create_t_foot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_foot` | `dom_html_element * *` | The Status |

```c
dom_exception dom_html_table_element_create_t_foot ( dom_html_table_element * element , dom_html_element * * t_foot )
```

Get or Create the table Foot

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_create_t_foot(element := input_element; t_foot := input_t_foot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L518) · [html_table_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L114)


<a id="method-capi_0f8b6e8b5e9792ac"></a>
## `dom_html_table_element_create_t_head`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_head` | `dom_html_element * *` | The Status |

```c
dom_exception dom_html_table_element_create_t_head ( dom_html_table_element * element , dom_html_element * * t_head )
```

Get or Create the table Head

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_create_t_head(element := input_element; t_head := input_t_head)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:594](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L594) · [html_table_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L107)


<a id="method-capi_bc91010144783839"></a>
## `dom_html_table_element_delete_caption`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |

```c
dom_exception dom_html_table_element_delete_caption ( dom_html_table_element * element )
```

Delete the table caption, if one exists

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_delete_caption(element := input_element)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:491](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L491) · [html_table_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L104)


<a id="method-capi_087ff465031dc21e"></a>
## `dom_html_table_element_delete_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `index` | `int32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_delete_row ( dom_html_table_element * element , int32_t index )
```

Delete the table Head, if one exists

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_delete_row(element := input_element; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:903](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L903) · [html_table_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L125)


<a id="method-capi_980c7403605c795e"></a>
## `dom_html_table_element_delete_t_foot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |

```c
dom_exception dom_html_table_element_delete_t_foot ( dom_html_table_element * element )
```

Delete the table Foot, if one exists

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_foot(element := input_element)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:567](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L567) · [html_table_element.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L118)


<a id="method-capi_4e0dc51d82d56e0c"></a>
## `dom_html_table_element_delete_t_head`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |

```c
dom_exception dom_html_table_element_delete_t_head ( dom_html_table_element * element )
```

Delete the table Head, if one exists

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_delete_t_head(element := input_element)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:644](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L644) · [html_table_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L111)


<a id="method-capi_b473a89a2c0656dc"></a>
## `dom_html_table_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_align ( dom_html_table_element * table , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_align(table := input_table; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa1a17cafd19030d"></a>
## `dom_html_table_element_get_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_bg_color ( dom_html_table_element * table , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_bg_color(table := input_table; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90388615679fec09"></a>
## `dom_html_table_element_get_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `border` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_border ( dom_html_table_element * table , dom_string * * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_border(table := input_table; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d1da6617797d345"></a>
## `dom_html_table_element_get_caption`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `caption` | `dom_html_table_caption_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_caption ( dom_html_table_element * element , dom_html_table_caption_element * * caption )
```

Get the caption Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_caption(element := input_element; caption := input_caption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L200) · [html_table_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L22)


<a id="method-capi_9fd8d3487d0075ad"></a>
## `dom_html_table_element_get_cell_padding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `cell_padding` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_cell_padding ( dom_html_table_element * table , dom_string * * cell_padding )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_padding(table := input_table; cell_padding := input_cell_padding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e271bbf4f3079bac"></a>
## `dom_html_table_element_get_cell_spacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `cell_spacing` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_cell_spacing ( dom_html_table_element * table , dom_string * * cell_spacing )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_cell_spacing(table := input_table; cell_spacing := input_cell_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0bd4003bc448b5b9"></a>
## `dom_html_table_element_get_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `frame` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_frame ( dom_html_table_element * table , dom_string * * frame )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_frame(table := input_table; frame := input_frame)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35a323ac58e0482d"></a>
## `dom_html_table_element_get_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `rows` | `dom_html_collection * *` | The Status |

```c
dom_exception dom_html_table_element_get_rows ( dom_html_table_element * element , dom_html_collection * * rows )
```

Get the rows collection

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_rows(element := input_element; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:394](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L394) · [html_table_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L40)


<a id="method-capi_db010afe0722d046"></a>
## `dom_html_table_element_get_rules`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `rules` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_rules ( dom_html_table_element * table , dom_string * * rules )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_rules(table := input_table; rules := input_rules)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a2c8a5712c40c54"></a>
## `dom_html_table_element_get_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `summary` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_summary ( dom_html_table_element * table , dom_string * * summary )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_summary(table := input_table; summary := input_summary)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a372078298c5183"></a>
## `dom_html_table_element_get_t_bodies`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_bodies` | `dom_html_collection * *` | The Status |

```c
dom_exception dom_html_table_element_get_t_bodies ( dom_html_table_element * element , dom_html_collection * * t_bodies )
```

Get the tBodies collection

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_bodies(element := input_element; t_bodies := input_t_bodies)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:428](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L428) · [html_table_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L43)


<a id="method-capi_3c9bc747b814e911"></a>
## `dom_html_table_element_get_t_foot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_foot` | `dom_html_table_section_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_t_foot ( dom_html_table_element * element , dom_html_table_section_element * * t_foot )
```

Get the t_foot Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_foot(element := input_element; t_foot := input_t_foot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:317](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L317) · [html_table_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L34)


<a id="method-capi_ffcb674566d17226"></a>
## `dom_html_table_element_get_t_head`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_head` | `dom_html_table_section_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_t_head ( dom_html_table_element * element , dom_html_table_section_element * * t_head )
```

Get the t_head Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_t_head(element := input_element; t_head := input_t_head)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L259) · [html_table_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L28)


<a id="method-capi_1f627f46348f578d"></a>
## `dom_html_table_element_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `width` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_get_width ( dom_html_table_element * table , dom_string * * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_get_width(table := input_table; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff26a79e893e6a8b"></a>
## `dom_html_table_element_insert_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `index` | `int32_t` | The Index to insert the Row |
| `row_out` | `dom_html_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_insert_row ( dom_html_table_element * element , int32_t index , dom_html_element * * row_out )
```

Insert a new Row into the table

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_insert_row(element := input_element; index := input_index; row_out := input_row_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:730](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L730) · [html_table_element.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L121)


<a id="method-capi_9a401d3645173c02"></a>
## `dom_html_table_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_align ( dom_html_table_element * table , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_align(table := input_table; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f174fe0a00aa70e8"></a>
## `dom_html_table_element_set_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_bg_color ( dom_html_table_element * table , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_bg_color(table := input_table; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa170241b3748787"></a>
## `dom_html_table_element_set_border`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `border` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_border ( dom_html_table_element * table , dom_string * border )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_border(table := input_table; border := input_border)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e7f265a2a9f1dc4"></a>
## `dom_html_table_element_set_caption`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object The dom_html_table_element object |
| `caption` | `dom_html_table_caption_element *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_caption ( dom_html_table_element * element , dom_html_table_caption_element * caption )
```

Set the caption Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_caption(element := input_element; caption := input_caption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L227) · [html_table_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L25)


<a id="method-capi_e081becaa0e2ce3b"></a>
## `dom_html_table_element_set_cell_padding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `cell_padding` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_cell_padding ( dom_html_table_element * table , dom_string * cell_padding )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_padding(table := input_table; cell_padding := input_cell_padding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7c9642e4723831b"></a>
## `dom_html_table_element_set_cell_spacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `cell_spacing` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_cell_spacing ( dom_html_table_element * table , dom_string * cell_spacing )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_cell_spacing(table := input_table; cell_spacing := input_cell_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34592fcfe5e17ddf"></a>
## `dom_html_table_element_set_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `frame` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_frame ( dom_html_table_element * table , dom_string * frame )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_frame(table := input_table; frame := input_frame)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb8e3b130c8d8b36"></a>
## `dom_html_table_element_set_rules`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `rules` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_rules ( dom_html_table_element * table , dom_string * rules )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_rules(table := input_table; rules := input_rules)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8eda634145b9bc91"></a>
## `dom_html_table_element_set_summary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `summary` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_summary ( dom_html_table_element * table , dom_string * summary )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_summary(table := input_table; summary := input_summary)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d850e5c0c7eb62e"></a>
## `dom_html_table_element_set_t_foot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object |
| `t_foot` | `dom_html_table_section_element *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_t_foot ( dom_html_table_element * element , dom_html_table_section_element * t_foot )
```

Set the t_foot Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_t_foot(element := input_element; t_foot := input_t_foot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:344](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L344) · [html_table_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L37)


<a id="method-capi_0e37df86724cf993"></a>
## `dom_html_table_element_set_t_head`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_element *` | The dom_html_table_element object The dom_html_table_element object |
| `t_head` | `dom_html_table_section_element *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_t_head ( dom_html_table_element * element , dom_html_table_section_element * t_head )
```

Set the t_head Attribute

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_t_head(element := input_element; t_head := input_t_head)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.c:285](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L285) · [html_table_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L31)


<a id="method-capi_b730a65f92bf55cb"></a>
## `dom_html_table_element_set_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_element *` | Parameter of the source C declaration. |
| `width` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_element_set_width ( dom_html_table_element * table , dom_string * width )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_element_set_width(table := input_table; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_table_element.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efa90f303973d442"></a>
## `dom_html_table_row_element_delete_cell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_row_element *` | The dom_html_table_row_element object |
| `index` | `int32_t` | The Index of the Cell node to be deleted |

```c
dom_exception dom_html_table_row_element_delete_cell ( dom_html_table_row_element * element , int32_t index )
```

Delete Cell at given Index

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_delete_cell(element := input_element; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.c:426](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L426) · [html_tablerow_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L60)


<a id="method-capi_2703fab552c3eea1"></a>
## `dom_html_table_row_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_align ( dom_html_table_row_element * table , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_align(table := input_table; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c424fe25c67c51b"></a>
## `dom_html_table_row_element_get_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_bg_color ( dom_html_table_row_element * table , dom_string * * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_bg_color(table := input_table; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_163e0611e5cfed46"></a>
## `dom_html_table_row_element_get_cells`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_row_element *` | The dom_html_table_element object |
| `cells` | `dom_html_collection * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_cells ( dom_html_table_row_element * element , dom_html_collection * * cells )
```

Get the Cells collection

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_cells(element := input_element; cells := input_cells)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.c:343](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L343) · [html_tablerow_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L56)


<a id="method-capi_973a6ba63d42786e"></a>
## `dom_html_table_row_element_get_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_ch ( dom_html_table_row_element * table , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch(table := input_table; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d69ec8086a80cf5"></a>
## `dom_html_table_row_element_get_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_ch_off ( dom_html_table_row_element * table , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_ch_off(table := input_table; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50a83641e22ef8f6"></a>
## `dom_html_table_row_element_get_row_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_row_index ( dom_html_table_row_element * table , int32_t * index )
```

Get the index of the Row in logical order

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_row_index(table := input_table; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.c:196](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L196) · [html_tablerow_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L50)


<a id="method-capi_30c67cd5cb2e7ed8"></a>
## `dom_html_table_row_element_get_section_row_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_row` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `section_row_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_section_row_index ( dom_html_table_row_element * table_row , int32_t * section_row_index )
```

Get the index of a row within its Section

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_section_row_index(table_row := input_table_row; section_row_index := input_section_row_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.c:293](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L293) · [html_tablerow_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L53)


<a id="method-capi_5c15b3d51787e78c"></a>
## `dom_html_table_row_element_get_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_get_v_align ( dom_html_table_row_element * table , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_get_v_align(table := input_table; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cddb5d3527342110"></a>
## `dom_html_table_row_element_insert_cell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_row_element *` | The dom_html_table_row_element object |
| `index` | `int32_t` | The Index of the Cell node to be inserted |
| `cell` | `dom_html_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_insert_cell ( dom_html_table_row_element * element , int32_t index , dom_html_element * * cell )
```

Insert Cell before the given Index

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_insert_cell(element := input_element; index := input_index; cell := input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.c:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L359) · [html_tablerow_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L64)


<a id="method-capi_39e3b69f1ab564c9"></a>
## `dom_html_table_row_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_set_align ( dom_html_table_row_element * table , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_align(table := input_table; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23a87d7bcefc3f20"></a>
## `dom_html_table_row_element_set_bg_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `bg_color` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_set_bg_color ( dom_html_table_row_element * table , dom_string * bg_color )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_bg_color(table := input_table; bg_color := input_bg_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6089a2411282165e"></a>
## `dom_html_table_row_element_set_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_set_ch ( dom_html_table_row_element * table , dom_string * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch(table := input_table; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cde6fcf4f5237469"></a>
## `dom_html_table_row_element_set_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_set_ch_off ( dom_html_table_row_element * table , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_ch_off(table := input_table; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3a978eaa11178fc"></a>
## `dom_html_table_row_element_set_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `dom_html_table_row_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_row_element_set_v_align ( dom_html_table_row_element * table , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_row_element_set_v_align(table := input_table; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablerow_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e3d4fee4b93ab51"></a>
## `dom_html_table_section_element_delete_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_section_element *` | The dom_html_table_section_element object |
| `index` | `int32_t` | The Index of the Row node to be deleted |

```c
dom_exception dom_html_table_section_element_delete_row ( dom_html_table_section_element * element , int32_t index )
```

Delete Row at given Index

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_delete_row(element := input_element; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.c:290](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L290) · [html_tablesection_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L54)


<a id="method-capi_20d7c17124f43f22"></a>
## `dom_html_table_section_element_get_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_get_align ( dom_html_table_section_element * table_section , dom_string * * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_align(table_section := input_table_section; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_986b151785d76786"></a>
## `dom_html_table_section_element_get_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_get_ch ( dom_html_table_section_element * table_section , dom_string * * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch(table_section := input_table_section; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43d5d72ddba8fd81"></a>
## `dom_html_table_section_element_get_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_get_ch_off ( dom_html_table_section_element * table_section , dom_string * * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_ch_off(table_section := input_table_section; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93dd0a21d9ba0bc3"></a>
## `dom_html_table_section_element_get_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | The dom_html_table_section_element object |
| `rows` | `dom_html_collection * *` | The Status |

```c
dom_exception dom_html_table_section_element_get_rows ( dom_html_table_section_element * table_section , dom_html_collection * * rows )
```

Get the rows collection

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_rows(table_section := input_table_section; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.c:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L207) · [html_tablesection_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L47)


<a id="method-capi_8062387995cf464d"></a>
## `dom_html_table_section_element_get_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_get_v_align ( dom_html_table_section_element * table_section , dom_string * * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_get_v_align(table_section := input_table_section; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e43615b82e8308ca"></a>
## `dom_html_table_section_element_insert_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `element` | `dom_html_table_section_element *` | The dom_html_table_section_element object |
| `index` | `int32_t` | The Index of the Row node to be inserted |
| `new_row` | `dom_html_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_insert_row ( dom_html_table_section_element * element , int32_t index , dom_html_element * * new_row )
```

Insert Row before the given Index

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_insert_row(element := input_element; index := input_index; new_row := input_new_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L223) · [html_tablesection_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L50)


<a id="method-capi_bfed6a2cdfc1bd76"></a>
## `dom_html_table_section_element_set_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_set_align ( dom_html_table_section_element * table_section , dom_string * align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_align(table_section := input_table_section; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73da1feecc841468"></a>
## `dom_html_table_section_element_set_ch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `ch` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_set_ch ( dom_html_table_section_element * table_section , dom_string * ch )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch(table_section := input_table_section; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97d0256dbb2d8e24"></a>
## `dom_html_table_section_element_set_ch_off`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `ch_off` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_set_ch_off ( dom_html_table_section_element * table_section , dom_string * ch_off )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_ch_off(table_section := input_table_section; ch_off := input_ch_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8f6ec26b6fe286b"></a>
## `dom_html_table_section_element_set_v_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table_section` | `dom_html_table_section_element *` | Parameter of the source C declaration. |
| `v_align` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_table_section_element_set_v_align ( dom_html_table_section_element * table_section , dom_string * v_align )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_table_section_element_set_v_align(table_section := input_table_section; v_align := input_v_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_tablesection_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5834803e39f58b3d"></a>
## `dom_html_text_area_element_blur`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | The form object |

```c
dom_exception dom_html_text_area_element_blur ( dom_html_text_area_element * ele )
```

Blur this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_blur(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)


<a id="method-capi_58fa931c5f79750b"></a>
## `dom_html_text_area_element_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | The form object |

```c
dom_exception dom_html_text_area_element_focus ( dom_html_text_area_element * ele )
```

Focus this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_focus(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)


<a id="method-capi_3a4c98494b4f54d1"></a>
## `dom_html_text_area_element_get_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_access_key ( dom_html_text_area_element * text_area , dom_string * * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_access_key(text_area := input_text_area; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5b12ee2bdf69728"></a>
## `dom_html_text_area_element_get_cols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `cols` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_cols ( dom_html_text_area_element * text_area , int32_t * cols )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_cols(text_area := input_text_area; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6ccc14cba74d18b"></a>
## `dom_html_text_area_element_get_default_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `default_value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_default_value ( dom_html_text_area_element * text_area , dom_string * * default_value )
```

Get the defaultValue property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_default_value(text_area := input_text_area; default_value := input_default_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)


<a id="method-capi_849548b24122d699"></a>
## `dom_html_text_area_element_get_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `disabled` | `bool *` | The returned status |

```c
dom_exception dom_html_text_area_element_get_disabled ( dom_html_text_area_element * text_area , bool * disabled )
```

Get the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_disabled(text_area := input_text_area; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)


<a id="method-capi_e0f4f75a52870ea2"></a>
## `dom_html_text_area_element_get_form`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `form` | `dom_html_form_element * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_form ( dom_html_text_area_element * text_area , dom_html_form_element * * form )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_form(text_area := input_text_area; form := input_form)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2aadcf3288c98bc1"></a>
## `dom_html_text_area_element_get_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `name` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_name ( dom_html_text_area_element * text_area , dom_string * * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_name(text_area := input_text_area; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1dffd820ec8353b1"></a>
## `dom_html_text_area_element_get_read_only`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `read_only` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_read_only ( dom_html_text_area_element * text_area , bool * read_only )
```

Get the readOnly property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_read_only(text_area := input_text_area; read_only := input_read_only)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)


<a id="method-capi_f87ca8e1ec325103"></a>
## `dom_html_text_area_element_get_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `rows` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_rows ( dom_html_text_area_element * text_area , int32_t * rows )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_rows(text_area := input_text_area; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a15595e2059bbaa"></a>
## `dom_html_text_area_element_get_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `tab_index` | `int32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_tab_index ( dom_html_text_area_element * text_area , int32_t * tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_tab_index(text_area := input_text_area; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff68915e4fa87800"></a>
## `dom_html_text_area_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_type ( dom_html_text_area_element * text_area , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_type(text_area := input_text_area; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08a066ac532aea5a"></a>
## `dom_html_text_area_element_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `value` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_get_value ( dom_html_text_area_element * text_area , dom_string * * value )
```

Get the value property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_get_value(text_area := input_text_area; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)


<a id="method-capi_d1ba941f6b32a98c"></a>
## `dom_html_text_area_element_select`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_text_area_element *` | The form object |

```c
dom_exception dom_html_text_area_element_select ( dom_html_text_area_element * ele )
```

Select this control

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_select(ele := input_ele)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)


<a id="method-capi_3ced66a9ef5ea515"></a>
## `dom_html_text_area_element_set_access_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `access_key` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_access_key ( dom_html_text_area_element * text_area , dom_string * access_key )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_access_key(text_area := input_text_area; access_key := input_access_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2671760ae9a61793"></a>
## `dom_html_text_area_element_set_cols`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `cols` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_cols ( dom_html_text_area_element * text_area , uint32_t cols )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_cols(text_area := input_text_area; cols := input_cols)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebf24f00a2147ff0"></a>
## `dom_html_text_area_element_set_default_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `default_value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_default_value ( dom_html_text_area_element * text_area , dom_string * default_value )
```

Set the defaultValue property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_default_value(text_area := input_text_area; default_value := input_default_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)


<a id="method-capi_db061440ab21df20"></a>
## `dom_html_text_area_element_set_disabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `disabled` | `bool` | The status |

```c
dom_exception dom_html_text_area_element_set_disabled ( dom_html_text_area_element * text_area , bool disabled )
```

Set the disabled property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_disabled(text_area := input_text_area; disabled := input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)


<a id="method-capi_f5fd45fda6412908"></a>
## `dom_html_text_area_element_set_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `name` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_name ( dom_html_text_area_element * text_area , dom_string * name )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_name(text_area := input_text_area; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9063d959d5bb97d8"></a>
## `dom_html_text_area_element_set_read_only`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `read_only` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_read_only ( dom_html_text_area_element * text_area , bool read_only )
```

Set the readOnly property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_read_only(text_area := input_text_area; read_only := input_read_only)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)


<a id="method-capi_49fdcdefee9fc2d4"></a>
## `dom_html_text_area_element_set_rows`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `rows` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_rows ( dom_html_text_area_element * text_area , uint32_t rows )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_rows(text_area := input_text_area; rows := input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b867f43a4314063"></a>
## `dom_html_text_area_element_set_tab_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | Parameter of the source C declaration. |
| `tab_index` | `uint32_t` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_tab_index ( dom_html_text_area_element * text_area , uint32_t tab_index )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_tab_index(text_area := input_text_area; tab_index := input_tab_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1193afdccb8e0d41"></a>
## `dom_html_text_area_element_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text_area` | `dom_html_text_area_element *` | The dom_html_text_area_element object |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_text_area_element_set_value ( dom_html_text_area_element * text_area , dom_string * value )
```

Set the value property

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_text_area_element_set_value(text_area := input_text_area; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)


<a id="method-capi_69e11e43ba218a39"></a>
## `dom_html_title_element_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_title_element *` | The title element |
| `text` | `dom_string * *` | The returned text |

```c
dom_exception dom_html_title_element_get_text ( dom_html_title_element * ele , dom_string * * text )
```

Get the text of title

**Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_title_element_get_text(ele := input_ele; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_title_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L150) · [html_title_element.h:16](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L16)


<a id="method-capi_7bc11c7bdbc4f44a"></a>
## `dom_html_title_element_set_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_title_element *` | The title element |
| `text` | `dom_string *` | The text data to be set |

```c
dom_exception dom_html_title_element_set_text ( dom_html_title_element * ele , dom_string * text )
```

Set the text of title

**Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_html_title_element_set_text(ele := input_ele; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_title_element.c:163](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_title_element.c#L163) · [html_title_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_title_element.h#L19)


<a id="method-capi_5a21269799c0bc0f"></a>
## `dom_html_u_list_element_get_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | The dom_html_u_list_element object |
| `compact` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_u_list_element_get_compact ( dom_html_u_list_element * ele , bool * compact )
```

Get the compact Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_u_list_element_get_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_ulist_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L87) · [html_ulist_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L17)


<a id="method-capi_0b4dad24fbf5bdd1"></a>
## `dom_html_u_list_element_get_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | Parameter of the source C declaration. |
| `type` | `dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_u_list_element_get_type ( dom_html_u_list_element * ele , dom_string * * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_u_list_element_get_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_ulist_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_421dbc6c33a34347"></a>
## `dom_html_u_list_element_set_compact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | The dom_html_u_list_element object |
| `compact` | `bool` | Parameter of the source C declaration. |

```c
dom_exception dom_html_u_list_element_set_compact ( dom_html_u_list_element * ele , bool compact )
```

Set the compact Property

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_u_list_element_set_compact(ele := input_ele; compact := input_compact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_ulist_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_ulist_element.c#L99) · [html_ulist_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L20)


<a id="method-capi_99a536cc6e6a2cc9"></a>
## `dom_html_u_list_element_set_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `dom_html_u_list_element *` | Parameter of the source C declaration. |
| `type` | `dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_html_u_list_element_set_type ( dom_html_u_list_element * ele , dom_string * type )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_html_u_list_element_set_type(ele := input_ele; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [html_ulist_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_ulist_element.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c8fe2ca89d9eb33"></a>
## `dom_hubbub_fragment_parser_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `dom_hubbub_parser_params *` | The binding creation parameters |
| `document` | `dom_document *` | Pointer to location to receive document. |
| `parser` | `dom_hubbub_parser * *` | Pointer to location to recive instance. |
| `fragment` | `dom_document_fragment * *` | Parameter of the source C declaration. |

```c
dom_hubbub_error dom_hubbub_fragment_parser_create ( dom_hubbub_parser_params * params , dom_document * document , dom_hubbub_parser * * parser , dom_document_fragment * * fragment )
```

Create a Hubbub parser instance for a document fragment

Create a Hubbub parser instance

**Result:** Error code

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_fragment_parser_create(params := input_params; document := input_document; parser := input_parser; fragment := input_fragment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:868](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L868) · [parser.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L73) · [parser.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L74)


<a id="method-capi_ab9d6a0f807683ea"></a>
## `dom_hubbub_parser_completed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | The parser object |

```c
dom_hubbub_error dom_hubbub_parser_completed ( dom_hubbub_parser * parser )
```

Notify parser that datastream is empty

Notify the parser to complete parsing

**Result:** DOM_HUBBUB_OK                          on success,
DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on underlaying parser failure
DOMHUBBUB_UNKNOWN | <lwc_error>        on libwapcaplet failure

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_completed(parser := input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:1031](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1031) · [parser.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L90) · [parser.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L91)


<a id="method-capi_22dd82d4acca2ccb"></a>
## `dom_hubbub_parser_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `dom_hubbub_parser_params *` | The binding creation parameters |
| `parser` | `dom_hubbub_parser * *` | Pointer to location to recive instance. |
| `document` | `dom_document * *` | Pointer to location to receive document. |

```c
dom_hubbub_error dom_hubbub_parser_create ( dom_hubbub_parser_params * params , dom_hubbub_parser * * parser , dom_document * * document )
```

Create a Hubbub parser instance

**Result:** Error code

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_create(params := input_params; parser := input_parser; document := input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L741) · [parser.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L68) · [parser.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L69)


<a id="method-capi_0df3eae5fc69d9d3"></a>
## `dom_hubbub_parser_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | The Hubbub parser object |

```c
void dom_hubbub_parser_destroy ( dom_hubbub_parser * parser )
```

Destroy a Hubbub parser instance

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_destroy(parser := input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:992](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L992) · [parser.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L79) · [parser.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L80)


<a id="method-capi_bf9fbe7b242b8392"></a>
## `dom_hubbub_parser_get_encoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | The parser object |
| `source` | `dom_hubbub_encoding_source *` | The encoding_source |

```c
const char * dom_hubbub_parser_get_encoding ( dom_hubbub_parser * parser , dom_hubbub_encoding_source * source )
```

Retrieve the document's encoding

Retrieve the encoding

**Result:** the encoding name

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_get_encoding(parser := input_parser; source := input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:1055](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1055) · [parser.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L93) · [parser.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L94)


<a id="method-capi_c371a6fadd00e001"></a>
## `dom_hubbub_parser_insert_chunk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | Parameter of the source C declaration. |
| `data` | `const uint8_t *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |

```c
dom_hubbub_error dom_hubbub_parser_insert_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t length )
```

insert data into the parse stream but do not parse it

**Native result:** `dom_hubbub_error`.

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_insert_chunk(parser := input_parser; data := input_data; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L86) · [parser.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L87)


<a id="method-capi_b50c667beada9fea"></a>
## `dom_hubbub_parser_parse_chunk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | The parser object |
| `data` | `const uint8_t *` | The data to be parsed |
| `len` | `size_t` | The length of the data to be parsed |

```c
dom_hubbub_error dom_hubbub_parser_parse_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t len )
```

Parse a chunk of data

Parse data with Hubbub parser

**Result:** DOM_HUBBUB_OK on success,
DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_parse_chunk(parser := input_parser; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.c:1010](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1010) · [parser.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L82) · [parser.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L83)


<a id="method-capi_20f78fe091e31cbc"></a>
## `dom_hubbub_parser_pause`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_hubbub_parser *` | The parser object |
| `pause` | `bool` | The pause state to set. |

```c
dom_hubbub_error dom_hubbub_parser_pause ( dom_hubbub_parser * parser , bool pause )
```

Set the Parse pause state.

**Result:** DOM_HUBBUB_OK on success,
DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

**Call shape:**

```lm2
document\dom\libdom\dom_hubbub_parser_pause(parser := input_parser; pause := input_pause)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [parser.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L97) · [parser.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L105)


<a id="method-capi_f40c68b8b1831ab1"></a>
## `dom_implementation_create_document`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `impl_type` | `uint32_t` | The type of document object to create |
| `namespace` | `const char *` | The namespace URI of the document element |
| `qname` | `const char *` | The qualified name of the document element |
| `doctype` | `struct dom_document_type *` | The type of document to create |
| `daf` | `dom_events_default_action_fetcher` | Parameter of the source C declaration. |
| `daf_ctx` | `void *` | Parameter of the source C declaration. |
| `doc` | `struct dom_document * *` | Pointer to location to receive result |

```c
dom_exception dom_implementation_create_document ( uint32_t impl_type , const char * namespace , const char * qname , struct dom_document_type * doctype , dom_events_default_action_fetcher daf , void * daf_ctx , struct dom_document * * doc )
```

Create a document node

**Result:** DOM_NO_ERR on success,
DOM_INVALID_CHARACTER_ERR if ::qname is invalid,
DOM_NAMESPACE_ERR         if ::qname is malformed, or if ::qname
has a prefix and ::namespace is NULL,
or if ::qname is NULL and ::namespace
is non-NULL, or if ::qname has a prefix
"xml" and ::namespace is not
"http://www.w3.org/XML/1998/namespace",
or if ::impl does not support the "XML"
feature and ::namespace is non-NULL,
DOM_WRONG_DOCUMENT_ERR    if ::doctype is already being used by a
document, or if it was not created by
::impl,
DOM_NOT_SUPPORTED_ERR     if ::impl does not support the feature
"XML" and the language exposed through
Document does not support XML
namespaces.

The document will be referenced, so the client need not do this
explicitly. The client must unref the document once it has
finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_implementation_create_document(impl_type := input_impl_type; namespace := input_namespace; qname := input_qname; doctype := input_doctype; daf := input_daf; daf_ctx := input_daf_ctx; doc := input_doc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [implementation.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L123) · [implementation.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L41)


<a id="method-capi_4488c29556c01d7a"></a>
## `dom_implementation_create_document_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `qname` | `const char *` | The qualified name of the document type |
| `public_id` | `const char *` | The external subset public identifier |
| `system_id` | `const char *` | The external subset system identifier |
| `doctype` | `struct dom_document_type * *` | Pointer to location to receive result |

```c
dom_exception dom_implementation_create_document_type ( const char * qname , const char * public_id , const char * system_id , struct dom_document_type * * doctype )
```

Create a document type node

**Result:** DOM_NO_ERR on success,
DOM_INVALID_CHARACTER_ERR if ::qname is invalid,
DOM_NAMESPACE_ERR         if ::qname is malformed,
DOM_NOT_SUPPORTED_ERR     if ::impl does not support the feature
"XML" and the language exposed through
Document does not support XML
namespaces.

The doctype will be referenced, so the client need not do this
explicitly. The client must unref the doctype once it has
finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_implementation_create_document_type(qname := input_qname; public_id := input_public_id; system_id := input_system_id; doctype := input_doctype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [implementation.c:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L41) · [implementation.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L36)


<a id="method-capi_a9a5c73b94d1466f"></a>
## `dom_implementation_get_feature`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `feature` | `const char *` | The requested feature |
| `version` | `const char *` | The version number of the feature |
| `object` | `void * *` | Pointer to location to receive object |

```c
dom_exception dom_implementation_get_feature ( const char * feature , const char * version , void * * object )
```

Retrieve a specialized object which implements the specified feature and version

**Result:** DOM_NO_ERR.

Any memory allocated by this call should be allocated using
the provided memory (de)allocation function.

**Call shape:**

```lm2
document\dom\libdom\dom_implementation_get_feature(feature := input_feature; version := input_version; object := input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [implementation.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L274) · [implementation.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L49)


<a id="method-capi_57c64d260f55ed06"></a>
## `dom_implementation_has_feature`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `feature` | `const char *` | The feature to test for |
| `version` | `const char *` | The version number of the feature to test for |
| `result` | `bool *` | Pointer to location to receive result |

```c
dom_exception dom_implementation_has_feature ( const char * feature , const char * version , bool * result )
```

Test whether a DOM implementation implements a specific feature and version

**Result:** DOM_NO_ERR.

**Call shape:**

```lm2
document\dom\libdom\dom_implementation_has_feature(feature := input_feature; version := input_version; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [implementation.c:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/implementation.c#L21) · [implementation.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/implementation.h#L32)


<a id="method-capi_a47c62e8957481e9"></a>
## `dom_namednodemap_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Parameter of the source C declaration. |
| `length` | `dom_ulong *` | Parameter of the source C declaration. |

```c
dom_exception dom_namednodemap_get_length ( struct dom_namednodemap * map , dom_ulong * length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_namednodemap_get_length(map := input_map; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [namednodemap.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67b8bb3e99d85297"></a>
## `dom_namednodemap_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Parameter of the source C declaration. |

```c
void dom_namednodemap_ref ( struct dom_namednodemap * map )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_namednodemap_ref(map := input_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [namednodemap.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7ff4f9866357609"></a>
## `dom_namednodemap_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map` | `struct dom_namednodemap *` | Parameter of the source C declaration. |

```c
void dom_namednodemap_unref ( struct dom_namednodemap * map )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_namednodemap_unref(map := input_map)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [namednodemap.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/namednodemap.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1105d10562346f1"></a>
## `dom_namespace_finalise`

### Arguments

No arguments.

```c
extern dom_exception dom_namespace_finalise ( void )
```

Optional client-callable namespace cleanup function

Finalise the namespace component

**Result:** DOM_NO_ERR on success.

**Call shape:**

```lm2
document\dom\libdom\dom_namespace_finalise()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [namespace.c:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/namespace.c#L80) · [dom.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L121) · [dom.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L122)


<a id="method-capi_571e8ede95aa0197"></a>
## `dom_node_append_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `new_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_append_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_append_child(node := input_node; new_child := input_new_child; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:368](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L368)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b36efe0bf5e2dcb2"></a>
## `dom_node_clone_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `deep` | `bool` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_clone_node ( struct dom_node * node , bool deep , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_clone_node(node := input_node; deep := input_deep; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:389](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L389)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56d8e780256e6cb9"></a>
## `dom_node_compare_document_position`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `other` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `uint16_t *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_compare_document_position ( struct dom_node * node , struct dom_node * other , uint16_t * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_compare_document_position(node := input_node; other := input_other; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d040cdf9138fd55"></a>
## `dom_node_get_attributes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_namednodemap * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_attributes ( struct dom_node * node , struct dom_namednodemap * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_attributes(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:310](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L310)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57e039b328d099c5"></a>
## `dom_node_get_base`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_base ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_base(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L458)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_080387c3722b13e5"></a>
## `dom_node_get_child_nodes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_nodelist * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_child_nodes ( struct dom_node * node , struct dom_nodelist * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_child_nodes(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:260](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L260)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa8f78be67036c4d"></a>
## `dom_node_get_feature`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `feature` | `dom_string *` | Parameter of the source C declaration. |
| `version` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `void * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_feature ( struct dom_node * node , dom_string * feature , dom_string * version , void * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_feature(node := input_node; feature := input_feature; version := input_version; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:548](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L548)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0cb5052cd6af8d82"></a>
## `dom_node_get_first_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_first_child ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_first_child(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:269](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab493a2295c1daad"></a>
## `dom_node_get_last_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_last_child ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_last_child(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:279](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b6d881c26fa5589"></a>
## `dom_node_get_local_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_local_name ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_local_name(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:441](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L441)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e71047728b35284c"></a>
## `dom_node_get_namespace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_namespace ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_namespace(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:417](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_093a9868c9a72bb2"></a>
## `dom_node_get_next_sibling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_next_sibling ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_next_sibling(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L300)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_210eafb45f91a1c5"></a>
## `dom_node_get_node_name`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_node_name ( struct dom_node * node , dom_string * * result )
```

All the rest are virtual

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_node_name(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:213](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L213) · [node.h:215](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L215)


<a id="method-capi_73715297532b9ccf"></a>
## `dom_node_get_node_type`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node_type *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_node_type ( struct dom_node * node , dom_node_type * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_node_type(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:241](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa3cabe12f7f5788"></a>
## `dom_node_get_node_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_node_value ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_node_value(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b110d6b32efc671e"></a>
## `dom_node_get_owner_document`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_document * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_owner_document ( struct dom_node * node , struct dom_document * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_owner_document(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:319](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L319)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a25f8615153a5fe"></a>
## `dom_node_get_parent_node`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_parent_node ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_parent_node(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:250](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ee5cc551640cbcc"></a>
## `dom_node_get_prefix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_prefix ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_prefix(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:425](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L425)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8d9980dde4276ee"></a>
## `dom_node_get_previous_sibling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_previous_sibling ( struct dom_node * node , dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_previous_sibling(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:289](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8c3e80beea1d95b"></a>
## `dom_node_get_text_content`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_text_content ( struct dom_node * node , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_text_content(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:479](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0693377e376b43fe"></a>
## `dom_node_get_user_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `const struct dom_node *` | Parameter of the source C declaration. |
| `key` | `const dom_string *` | Parameter of the source C declaration. |
| `result` | `void * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_get_user_data ( const struct dom_node * node , const dom_string * key , void * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_get_user_data(node := input_node; key := input_key; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:570](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c606949e6cd29336"></a>
## `dom_node_has_attributes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_has_attributes ( struct dom_node * node , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_has_attributes(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:449](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L449)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08e217eec0ca2921"></a>
## `dom_node_has_child_nodes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_has_child_nodes ( struct dom_node * node , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_has_child_nodes(node := input_node; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:380](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L380)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38b714e2c2f613c0"></a>
## `dom_node_insert_before`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `new_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `ref_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_insert_before ( struct dom_node * node , struct dom_node * new_child , struct dom_node * ref_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_insert_before(node := input_node; new_child := input_new_child; ref_child := input_ref_child; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:328](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6256046e78004e45"></a>
## `dom_node_is_default_namespace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_is_default_namespace ( struct dom_node * node , dom_string * namespace , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_is_default_namespace(node := input_node; namespace := input_namespace; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:517](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d2b6275dd0e2497"></a>
## `dom_node_is_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `other` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_is_equal ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_is_equal(node := input_node; other := input_other; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:537](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L537)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b39dfce6d99f001d"></a>
## `dom_node_is_same`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `other` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_is_same ( struct dom_node * node , struct dom_node * other , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_is_same(node := input_node; other := input_other; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:497](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c168c97ae03f719"></a>
## `dom_node_is_supported`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `feature` | `dom_string *` | Parameter of the source C declaration. |
| `version` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_is_supported ( struct dom_node * node , dom_string * feature , dom_string * version , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_is_supported(node := input_node; feature := input_feature; version := input_version; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:406](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L406)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a94184cedc083eb4"></a>
## `dom_node_lookup_namespace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `prefix` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_lookup_namespace ( struct dom_node * node , dom_string * prefix , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_lookup_namespace(node := input_node; prefix := input_prefix; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:528](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L528)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b974f96c24c5b2f"></a>
## `dom_node_lookup_prefix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `namespace` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_lookup_prefix ( struct dom_node * node , dom_string * namespace , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_lookup_prefix(node := input_node; namespace := input_namespace; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:508](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fbd6617412bfa2e"></a>
## `dom_node_normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_normalize ( struct dom_node * node )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_normalize(node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L399)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_823b3836420dc3d7"></a>
## `dom_node_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `dom_node *` | Parameter of the source C declaration. |

```c
static inline dom_node * dom_node_ref ( dom_node * node )
```

The ref/unref methods define

**Native result:** `dom_node *`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_ref(node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:176](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L176) · [node.h:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L178)


<a id="method-capi_19e327571e16c6d6"></a>
## `dom_node_remove_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `old_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_remove_child ( struct dom_node * node , struct dom_node * old_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_remove_child(node := input_node; old_child := input_old_child; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e02c5e957c94f6c1"></a>
## `dom_node_replace_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `new_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `old_child` | `struct dom_node *` | Parameter of the source C declaration. |
| `result` | `struct dom_node * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_replace_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * old_child , struct dom_node * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_replace_child(node := input_node; new_child := input_new_child; old_child := input_old_child; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:342](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L342)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88cb3652d4196b50"></a>
## `dom_node_set_node_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `value` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_set_node_value ( struct dom_node * node , dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_set_node_value(node := input_node; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L232)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fdd8d890e9ca551b"></a>
## `dom_node_set_prefix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `prefix` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_set_prefix ( struct dom_node * node , dom_string * prefix )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_set_prefix(node := input_node; prefix := input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:433](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L433)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55e6c234f11bfffb"></a>
## `dom_node_set_text_content`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `content` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_set_text_content ( struct dom_node * node , dom_string * content )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_set_text_content(node := input_node; content := input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:488](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97fea49bd15a7131"></a>
## `dom_node_set_user_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `struct dom_node *` | Parameter of the source C declaration. |
| `key` | `dom_string *` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `handler` | `dom_user_data_handler` | Parameter of the source C declaration. |
| `result` | `void * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_set_user_data ( struct dom_node * node , dom_string * key , void * data , dom_user_data_handler handler , void * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_set_user_data(node := input_node; key := input_key; data := input_data; handler := input_handler; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:558](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L558)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ade14346b2c68f1a"></a>
## `dom_node_try_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `dom_node *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_node_try_destroy ( dom_node * node )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_try_destroy(node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38cef618b3afd847"></a>
## `dom_node_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `dom_node *` | Parameter of the source C declaration. |

```c
static inline void dom_node_unref ( dom_node * node )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_node_unref(node := input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [node.h:195](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/node.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5511ea8dacd187f"></a>
## `dom_nodelist_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_nodelist *` | Parameter of the source C declaration. |
| `length` | `uint32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_nodelist_get_length ( struct dom_nodelist * list , uint32_t * length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_nodelist_get_length(list := input_list; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nodelist.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4acd69265d3223a8"></a>
## `dom_nodelist_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_nodelist *` | Parameter of the source C declaration. |

```c
void dom_nodelist_ref ( struct dom_nodelist * list )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_nodelist_ref(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nodelist.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa536c721f5306ff"></a>
## `dom_nodelist_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_nodelist *` | Parameter of the source C declaration. |

```c
void dom_nodelist_unref ( struct dom_nodelist * list )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_nodelist_unref(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nodelist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/nodelist.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1441c5225c1e03f"></a>
## `dom_string_at`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | Parameter of the source C declaration. |
| `index` | `uint32_t` | The position of the charater |
| `ch` | `uint32_t *` | The UCS4 character |

```c
dom_exception dom_string_at ( dom_string * str , uint32_t index , uint32_t * ch )
```

Get the UCS-4 character at position index, the index should be in [0, length), and length can be get by calling dom_string_length

Get the UCS4 character at position index

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_string_at(str := input_str; index := input_index; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:486](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L486) · [string.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L81) · [string.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L84)


<a id="method-capi_faf6f2a2f9a6c60e"></a>
## `dom_string_byte_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const dom_string *` | The dom_string object |

```c
size_t dom_string_byte_length ( const dom_string * str )
```

Get the byte length of this dom_string

**Native result:** `size_t`.

**Call shape:**

```lm2
document\dom\libdom\dom_string_byte_length(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:906](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L906) · [string.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L78) · [string.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L79)


<a id="method-capi_f84968ec22e590a1"></a>
## `dom_string_caseless_isequal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const dom_string *` | The first string to compare |
| `s2` | `const dom_string *` | The second string to compare |

```c
bool dom_string_caseless_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Case insensitively compare two DOM strings

**Result:** true if strings match, false otherwise

**Call shape:**

```lm2
document\dom\libdom\dom_string_caseless_isequal(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L247) · [string.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L55) · [string.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L56)


<a id="method-capi_d6c081f872517652"></a>
## `dom_string_caseless_lwc_isequal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const dom_string *` | The first string to compare |
| `s2` | `lwc_string *` | The second string to compare |

```c
bool dom_string_caseless_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Case insensitively compare DOM string and lwc_string

Case insensitively compare DOM string with lwc_string

**Result:** true if strings match, false otherwise

Returns false if either are NULL.

**Call shape:**

```lm2
document\dom\libdom\dom_string_caseless_lwc_isequal(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:335](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L335) · [string.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L60) · [string.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L61)


<a id="method-capi_af30744b5e0f119f"></a>
## `dom_string_concat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `dom_string *` | The first string |
| `s2` | `dom_string *` | The second string |
| `result` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_concat ( dom_string * s1 , dom_string * s2 , dom_string * * result )
```

Concatenate two dom strings

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

The returned string will be referenced. The client
should dereference it once it has finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_string_concat(s1 := input_s1; s2 := input_s2; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:533](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L533) · [string.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L87) · [string.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L88)


<a id="method-capi_cc2e0c17fd035f7c"></a>
## `dom_string_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `const uint8_t *` | Pointer to string of characters |
| `len` | `size_t` | Length, in bytes, of string of characters |
| `str` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_create ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Create a DOM string from a string of characters

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

The returned string will already be referenced, so there is no need
to explicitly reference it.

The string of characters passed in will be copied for use by the
returned DOM string.

**Call shape:**

```lm2
document\dom\libdom\dom_string_create(ptr := input_ptr; len := input_len; str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L75) · [string.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L43) · [string.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L44)


<a id="method-capi_cdab38d0e4071443"></a>
## `dom_string_create_interned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `const uint8_t *` | Pointer to string of characters |
| `len` | `size_t` | Length, in bytes, of string of characters |
| `str` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_create_interned ( const uint8_t * ptr , size_t len , dom_string * * str )
```

Create an interned DOM string from a string of characters

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

The returned string will already be referenced, so there is no need
to explicitly reference it.

The string of characters passed in will be copied for use by the
returned DOM string.

**Call shape:**

```lm2
document\dom\libdom\dom_string_create_interned(ptr := input_ptr; len := input_len; str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L123) · [string.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L46)


<a id="method-capi_e3d8eec69efbb889"></a>
## `dom_string_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const dom_string *` | The dom_string object |

```c
const char * dom_string_data ( const dom_string * str )
```

Get the raw character data of the dom_string.

**Result:** The C string pointer

**Call shape:**

```lm2
document\dom\libdom\dom_string_data(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:887](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L887) · [string.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L71) · [string.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L76)


<a id="method-capi_bc4cc39fb54a9833"></a>
## `dom_string_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | Parameter of the source C declaration. |

```c
void dom_string_destroy ( dom_string * str )
```

Destroy a DOM string

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_string_destroy(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L32) · [string.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L33)


<a id="method-capi_d7c906152f506317"></a>
## `dom_string_hash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The string to calculate a hash of |

```c
uint32_t dom_string_hash ( dom_string * str )
```

Calculate a hash value from a dom string

**Result:** The hash value associated with the string

**Call shape:**

```lm2
document\dom\libdom\dom_string_hash(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:844](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L844) · [string.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L113) · [string.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L114)


<a id="method-capi_07ca2307c14f2321"></a>
## `dom_string_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The string to search in |
| `chr` | `uint32_t` | UCS4 value to look for |

```c
uint32_t dom_string_index ( dom_string * str , uint32_t chr )
```

Get the index of the first occurrence of a character in a dom string

**Result:** Character index of found character, or -1 if none found

**Call shape:**

```lm2
document\dom\libdom\dom_string_index(str := input_str; chr := input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:384](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L384) · [string.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L63) · [string.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L64)


<a id="method-capi_113604229fad01e0"></a>
## `dom_string_insert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `dom_string *` | Pointer to string to insert into |
| `source` | `dom_string *` | Pointer to string to insert |
| `offset` | `uint32_t` | Character offset of location to insert at |
| `result` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_insert ( dom_string * target , dom_string * source , uint32_t offset , dom_string * * result )
```

Insert data into a dom string at the given location

**Result:** DOM_NO_ERR          on success,
DOM_NO_MEM_ERR      on memory exhaustion,
DOM_INDEX_SIZE_ERR  if ::offset > len(::target).

The returned string will have its reference count increased. The client
should dereference it once it has finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_string_insert(target := input_target; source := input_source; offset := input_offset; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:647](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L647) · [string.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L95) · [string.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L96)


<a id="method-capi_95246c1e7b569256"></a>
## `dom_string_intern`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The dom_string to be interned |
| `lwcstr` | `struct lwc_string_s * *` | The result lwc_string |

```c
dom_exception dom_string_intern ( dom_string * str , struct lwc_string_s * * lwcstr )
```

Obtain an interned representation of a dom string

Make the dom_string be interned

**Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

**Call shape:**

```lm2
document\dom\libdom\dom_string_intern(str := input_str; lwcstr := input_lwcstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:166](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L166) · [string.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L49) · [string.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L50)


<a id="method-capi_456e4765f59dd6fd"></a>
## `dom_string_isequal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const dom_string *` | The first string to compare |
| `s2` | `const dom_string *` | The second string to compare |

```c
bool dom_string_isequal ( const dom_string * s1 , const dom_string * s2 )
```

Case sensitively compare two DOM strings

**Result:** true if strings match, false otherwise

**Call shape:**

```lm2
document\dom\libdom\dom_string_isequal(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L200) · [string.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L53) · [string.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L54)


<a id="method-capi_5d0f532024de640c"></a>
## `dom_string_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The string to measure the length of |

```c
uint32_t dom_string_length ( dom_string * str )
```

Get the length, in characters, of a dom string

**Result:** The length of the string, in characters

**Call shape:**

```lm2
document\dom\libdom\dom_string_length(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L463) · [string.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L68) · [string.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L69)


<a id="method-capi_f696c731d25c8f1e"></a>
## `dom_string_lwc_isequal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const dom_string *` | The first string to compare |
| `s2` | `lwc_string *` | The second string to compare |

```c
bool dom_string_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )
```

Case sensitively compare DOM string and lwc_string

Case sensitively compare DOM string with lwc_string

**Result:** true if strings match, false otherwise

Returns false if either are NULL.

**Call shape:**

```lm2
document\dom\libdom\dom_string_lwc_isequal(s1 := input_s1; s2 := input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L300) · [string.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L58) · [string.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L59)


<a id="method-capi_00e39f5757f8ffa0"></a>
## `dom_string_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline dom_string * dom_string_ref ( dom_string * str )
```

Claim a reference on a DOM string

**Native result:** `dom_string *`.

**Call shape:**

```lm2
document\dom\libdom\dom_string_ref(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L24) · [string.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L25)


<a id="method-capi_e879e4f0e423a822"></a>
## `dom_string_replace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `target` | `dom_string *` | Pointer to string of which to replace a section |
| `source` | `dom_string *` | Pointer to replacement string |
| `i1` | `uint32_t` | Character index of start of region to replace |
| `i2` | `uint32_t` | Character index of end of region to replace |
| `result` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_replace ( dom_string * target , dom_string * source , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Replace a section of a dom string

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

The returned string will have its reference count increased. The client
should dereference it once it has finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_string_replace(target := input_target; source := input_source; i1 := input_i1; i2 := input_i2; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L741) · [string.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L100) · [string.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L101)


<a id="method-capi_2777e29a91c328b2"></a>
## `dom_string_rindex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The string to search in |
| `chr` | `uint32_t` | UCS4 value to look for |

```c
uint32_t dom_string_rindex ( dom_string * str , uint32_t chr )
```

Get the index of the last occurrence of a character in a dom string

**Result:** Character index of found character, or -1 if none found

**Call shape:**

```lm2
document\dom\libdom\dom_string_rindex(str := input_str; chr := input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:421](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L421) · [string.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L65) · [string.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L66)


<a id="method-capi_02a86612b8add1fc"></a>
## `dom_string_substr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | The string to extract from |
| `i1` | `uint32_t` | The character index of the start of the substring |
| `i2` | `uint32_t` | The character index of the end of the substring |
| `result` | `dom_string * *` | Pointer to location to receive result |

```c
dom_exception dom_string_substr ( dom_string * str , uint32_t i1 , uint32_t i2 , dom_string * * result )
```

Extract a substring from a dom string

**Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

The returned string will have its reference count increased. The client
should dereference it once it has finished with it.

**Call shape:**

```lm2
document\dom\libdom\dom_string_substr(str := input_str; i1 := input_i1; i2 := input_i2; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:588](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L588) · [string.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L91) · [string.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L92)


<a id="method-capi_0f06760317d0337b"></a>
## `dom_string_tolower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `dom_string *` | Parameter of the source C declaration. |
| `ascii_only` | `bool` | Whether to only convert [a-z] to [A-Z] |
| `lower` | `dom_string * *` | Result pointer for lowercase string.  Caller owns ref |

```c
dom_exception dom_string_tolower ( dom_string * source , bool ascii_only , dom_string * * lower )
```

Generate an lowercase version of the given string

Convert the given string to lowercase

**Result:** DOM_NO_ERR on success.

note: Right now, will return DOM_NOT_SUPPORTED_ERR if ascii_only is false.

**Call shape:**

```lm2
document\dom\libdom\dom_string_tolower(source := input_source; ascii_only := input_ascii_only; lower := input_lower)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:966](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L966) · [string.h:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L109) · [string.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L110)


<a id="method-capi_48bd23621b97dfda"></a>
## `dom_string_toupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `dom_string *` | Parameter of the source C declaration. |
| `ascii_only` | `bool` | Whether to only convert [a-z] to [A-Z] |
| `upper` | `dom_string * *` | Result pointer for uppercase string.  Caller owns ref |

```c
dom_exception dom_string_toupper ( dom_string * source , bool ascii_only , dom_string * * upper )
```

Generate an uppercase version of the given string

Convert the given string to uppercase

**Result:** DOM_NO_ERR on success.

note: Right now, will return DOM_NOT_SUPPORTED_ERR if ascii_only is false.

**Call shape:**

```lm2
document\dom\libdom\dom_string_toupper(source := input_source; ascii_only := input_ascii_only; upper := input_upper)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.c:920](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L920) · [string.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L105) · [string.h:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L106)


<a id="method-capi_fa4f38dd0dab1857"></a>
## `dom_string_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `dom_string *` | Parameter of the source C declaration. |

```c
static inline void dom_string_unref ( dom_string * str )
```

Release a reference on a DOM string

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_string_unref(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [string.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L35) · [string.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L36)


<a id="method-capi_3f378121215aeb05"></a>
## `dom_text_get_is_element_content_whitespace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `struct dom_text *` | Parameter of the source C declaration. |
| `result` | `bool *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_text_get_is_element_content_whitespace ( struct dom_text * text , bool * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_text_get_is_element_content_whitespace(text := input_text; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [text.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c86af1b45672283"></a>
## `dom_text_get_whole_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `struct dom_text *` | Parameter of the source C declaration. |
| `result` | `dom_string * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_text_get_whole_text ( struct dom_text * text , dom_string * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_text_get_whole_text(text := input_text; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [text.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8d42cd875f5abd9"></a>
## `dom_text_replace_whole_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `struct dom_text *` | Parameter of the source C declaration. |
| `content` | `dom_string *` | Parameter of the source C declaration. |
| `result` | `struct dom_text * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_text_replace_whole_text ( struct dom_text * text , dom_string * content , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_text_replace_whole_text(text := input_text; content := input_content; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [text.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d04e245d860c7aed"></a>
## `dom_text_split_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `struct dom_text *` | Parameter of the source C declaration. |
| `offset` | `uint32_t` | Parameter of the source C declaration. |
| `result` | `struct dom_text * *` | Parameter of the source C declaration. |

```c
static inline dom_exception dom_text_split_text ( struct dom_text * text , uint32_t offset , struct dom_text * * result )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_text_split_text(text := input_text; offset := input_offset; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [text.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/text.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3345fb6d84dfe3b"></a>
## `dom_tokenlist_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `value` | `struct dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_add ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_add(list := input_list; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e428d7161f9f2d4"></a>
## `dom_tokenlist_contains`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `value` | `struct dom_string *` | Parameter of the source C declaration. |
| `contains` | `bool *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_contains ( struct dom_tokenlist * list , struct dom_string * value , bool * contains )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_contains(list := input_list; value := input_value; contains := input_contains)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9686a29f5088d874"></a>
## `dom_tokenlist_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ele` | `struct dom_element *` | Parameter of the source C declaration. |
| `attr` | `struct dom_string *` | Parameter of the source C declaration. |
| `list` | `dom_tokenlist * *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_create ( struct dom_element * ele , struct dom_string * attr , dom_tokenlist * * list )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_create(ele := input_ele; attr := input_attr; list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83bfb8584b05765b"></a>
## `dom_tokenlist_get_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `length` | `uint32_t *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_get_length ( struct dom_tokenlist * list , uint32_t * length )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_get_length(list := input_list; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b730f70316d7ff2d"></a>
## `dom_tokenlist_get_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `value` | `struct dom_string * *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_get_value ( struct dom_tokenlist * list , struct dom_string * * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_get_value(list := input_list; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_530eef5206da1e52"></a>
## `dom_tokenlist_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |

```c
void dom_tokenlist_ref ( struct dom_tokenlist * list )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_ref(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac9ab0a116bb9364"></a>
## `dom_tokenlist_remove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `value` | `struct dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_remove ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_remove(list := input_list; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5388a42dd20bc23"></a>
## `dom_tokenlist_set_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |
| `value` | `struct dom_string *` | Parameter of the source C declaration. |

```c
dom_exception dom_tokenlist_set_value ( struct dom_tokenlist * list , struct dom_string * value )
```

**Native result:** `dom_exception`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_set_value(list := input_list; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14d39661644dd59e"></a>
## `dom_tokenlist_unref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `list` | `struct dom_tokenlist *` | Parameter of the source C declaration. |

```c
void dom_tokenlist_unref ( struct dom_tokenlist * list )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_tokenlist_unref(list := input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tokenlist.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76fc9df448c63c6b"></a>
## `dom_xml_parser_completed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_xml_parser *` | The XML parser instance to notify |

```c
dom_xml_error dom_xml_parser_completed ( dom_xml_parser * parser )
```

Notify parser that datastream is empty

**Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

This will force any remaining data through the parser

**Call shape:**

```lm2
document\dom\libdom\dom_xml_parser_completed(parser := input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [expat_xmlparser.c:598](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L598) · [xmlparser.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L31) · [xmlparser.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L32)


<a id="method-capi_0540ac296697a9b0"></a>
## `dom_xml_parser_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enc` | `const char *` | Source charset, or NULL |
| `int_enc` | `const char *` | Desired charset of document buffer (UTF-8 or UTF-16) |
| `msg` | `dom_msg` | Informational message function |
| `mctx` | `void *` | Pointer to client-specific private data |
| `document` | `dom_document * *` | DOM Document |

```c
dom_xml_parser * dom_xml_parser_create ( const char * enc , const char * int_enc , dom_msg msg , void * mctx , dom_document * * document )
```

Create an XML parser instance

**Result:** Pointer to instance, or NULL on memory exhaustion

int_enc is ignored due to it being made of bees.

**Call shape:**

```lm2
document\dom\libdom\dom_xml_parser_create(enc := input_enc; int_enc := input_int_enc; msg := input_msg; mctx := input_mctx; document := input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [expat_xmlparser.c:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L466) · [xmlparser.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L20) · [xmlparser.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L21)


<a id="method-capi_0b769c88be061e49"></a>
## `dom_xml_parser_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_xml_parser *` | The parser instance to destroy |

```c
void dom_xml_parser_destroy ( dom_xml_parser * parser )
```

Destroy an XML parser instance

**Native result:** `void`.

**Call shape:**

```lm2
document\dom\libdom\dom_xml_parser_destroy(parser := input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [expat_xmlparser.c:560](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L560) · [xmlparser.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L24) · [xmlparser.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L25)


<a id="method-capi_44c49a2d77b62056"></a>
## `dom_xml_parser_parse_chunk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `dom_xml_parser *` | The XML parser instance to use for parsing |
| `data` | `uint8_t *` | Pointer to data chunk |
| `len` | `size_t` | Byte length of data chunk |

```c
dom_xml_error dom_xml_parser_parse_chunk ( dom_xml_parser * parser , uint8_t * data , size_t len )
```

Parse a chunk of data

**Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

**Call shape:**

```lm2
document\dom\libdom\dom_xml_parser_parse_chunk(parser := input_parser; data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [expat_xmlparser.c:575](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L575) · [xmlparser.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L27) · [xmlparser.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L28)


<a id="method-capi_8a40613bca4daeaf"></a>
## `libdom_treewalk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mask` | `enum dom_walk_enable` | [in] Mask of stages to enable callback for. |
| `cb` | `dom_walk_cb` | [in] The client callback function. |
| `root` | `dom_node *` | [in] Node to start walk from. |
| `pw` | `void *` | [in] The client's private data. |

```c
dom_exception libdom_treewalk ( enum dom_walk_enable mask , dom_walk_cb cb , dom_node * root , void * pw )
```

Walk a DOM subtree.

exported interface documented in include/dom/walk.h

**Result:** false for early termination of walk, true otherwise.

**Call shape:**

```lm2
document\dom\libdom\libdom_treewalk(mask := input_mask; cb := input_cb; root := input_root; pw := input_pw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [walk.c:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/walk.c#L49) · [walk.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L50) · [walk.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/walk.h#L59)
