# documents:ezxml — method reference

Pinned source version: `0.8.6`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_5e5993d402406093"></a>
## `ezxml_add_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `off` | `size_t` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )
```

Adds a child tag. off is the offset of the child tag relative to the start of the parent tag's character content. Returns the child tag.

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_add_child(xml := input_xml; name := input_name; off := input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124) · [ezxml.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L126)


<a id="method-capi_d40db43917262b03"></a>
## `ezxml_attr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `attr` | `const char *` | Parameter of the source C declaration. |

```c
const char * ezxml_attr ( ezxml_t xml , const char * attr )
```

returns the value of the requested tag attribute, or NULL if not found

returns the value of the requested tag attribute or NULL if not found

**Native result:** `const char *`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_attr(xml := input_xml; attr := input_attr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93) · [ezxml.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L94)


<a id="method-capi_992928b90745f64e"></a>
## `ezxml_child`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_child ( ezxml_t xml , const char * name )
```

returns the first child tag (one level deeper) with the given name or NULL if not found

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_child(xml := input_xml; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)


<a id="method-capi_23e3cb58bf89e52b"></a>
## `ezxml_cut`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_cut ( ezxml_t xml )
```

removes a tag along with its subtags without freeing its memory

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_cut(xml := input_xml)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150) · [ezxml.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L151)


<a id="method-capi_faee904cba24c597"></a>
## `ezxml_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |

```c
const char * ezxml_error ( ezxml_t xml )
```

returns parser error message or empty string if none

return parser error message or empty string if none

**Native result:** `const char *`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_error(xml := input_xml)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115) · [ezxml.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L116)


<a id="method-capi_29727c81456c35c2"></a>
## `ezxml_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |

```c
void ezxml_free ( ezxml_t xml )
```

frees the memory allocated for an ezxml structure

free the memory allocated for the ezxml structure

**Native result:** `void`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_free(xml := input_xml)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112) · [ezxml.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L113)


<a id="method-capi_e15635c914c8e95e"></a>
## `ezxml_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
ezxml_t ezxml_get ( ezxml_t xml , ... )
```

Traverses the ezxml sturcture to retrieve a specific subtag. Takes a variable length list of tag names and indexes. The argument list must be terminated by either an index of -1 or an empty string tag name. Example: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); This retrieves the title of the 3rd book on the 1st shelf of library. Returns NULL if not found.

**Native result:** `ezxml_t`.

**Call form:** variadic arguments require a finite typed specialization

Source: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)


<a id="method-capi_e808c9fb7010b0a3"></a>
## `ezxml_idx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `idx` | `int` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_idx ( ezxml_t xml , int idx )
```

Returns the Nth tag with the same name in the same section at the same depth or NULL if not found. An index of 0 returns the tag given.

returns the Nth tag with the same name in the same subsection or NULL if not
found

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_idx(xml := input_xml; idx := input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83) · [ezxml.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L85)


<a id="method-capi_6f2046823b043242"></a>
## `ezxml_insert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `dest` | `ezxml_t` | Parameter of the source C declaration. |
| `off` | `size_t` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_insert ( ezxml_t xml , ezxml_t dest , size_t off )
```

inserts an existing tag into an ezxml structure

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_insert(xml := input_xml; dest := input_dest; off := input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153) · [ezxml.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L154)


<a id="method-capi_9bc2d779acaa09fb"></a>
## `ezxml_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_new ( const char * name )
```

returns a new empty ezxml structure with the given root tag name

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_new(name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118) · [ezxml.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L119)


<a id="method-capi_e05c0ef009c8dde9"></a>
## `ezxml_parse_fd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_parse_fd ( int fd )
```

A wrapper for ezxml_parse_str() that accepts a file descriptor. First attempts to mem map the file. Failing that, reads the file into memory. Returns NULL on failure.

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_parse_fd(fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62) · [ezxml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L65)


<a id="method-capi_465a455d60beba97"></a>
## `ezxml_parse_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `const char *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_parse_file ( const char * file )
```

a wrapper for ezxml_parse_fd() that accepts a file name

a wrapper for ezxml_parse_fd that accepts a file name

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_parse_file(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67) · [ezxml.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L68)


<a id="method-capi_1db9d26b8a0fa878"></a>
## `ezxml_parse_fp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_parse_fp ( FILE * fp )
```

Wrapper for ezxml_parse_str() that accepts a file stream. Reads the entire stream into memory and then parses it. For xml files, use ezxml_parse_file() or ezxml_parse_fd()

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_parse_fp(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70) · [ezxml.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L73)


<a id="method-capi_fda3a8e750816438"></a>
## `ezxml_parse_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_parse_str ( char * s , size_t len )
```

Given a string of xml data and its length, parses it and creates an ezxml structure. For efficiency, modifies the data by adding null terminators and decoding ampersand sequences. If you don't want this, copy the data and pass in the copy. Returns NULL on failure.

parse the given xml string and return an ezxml structure

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_parse_str(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56) · [ezxml.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L60)


<a id="method-capi_98090be0e798bf9f"></a>
## `ezxml_pi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `target` | `const char *` | Parameter of the source C declaration. |

```c
const char * * ezxml_pi ( ezxml_t xml , const char * target )
```

returns a NULL terminated array of processing instructions for the given target

returns a null terminated array of processing instructions for the given
target

**Native result:** `const char * *`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_pi(xml := input_xml; target := input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108) · [ezxml.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L110)


<a id="method-capi_de5b4a1fa60dd301"></a>
## `ezxml_set_attr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )
```

Sets the given tag attribute or adds a new attribute if not found. A value of NULL will remove the specified attribute. Returns the tag given.

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_set_attr(xml := input_xml; name := input_name; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139) · [ezxml.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L141)


<a id="method-capi_bbe2b58e6c125af7"></a>
## `ezxml_set_flag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `flag` | `short` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_set_flag ( ezxml_t xml , short flag )
```

sets a flag for the given tag and returns the tag

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_set_flag(xml := input_xml; flag := input_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147) · [ezxml.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L148)


<a id="method-capi_d1e703225cac16c7"></a>
## `ezxml_set_txt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |
| `txt` | `const char *` | Parameter of the source C declaration. |

```c
ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )
```

sets the character content for the given tag and returns the tag

**Native result:** `ezxml_t`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_set_txt(xml := input_xml; txt := input_txt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132) · [ezxml.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L133)


<a id="method-capi_3f78ca0b18a71760"></a>
## `ezxml_toxml`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | Parameter of the source C declaration. |

```c
char * ezxml_toxml ( ezxml_t xml )
```

Converts an ezxml structure back to xml. Returns a string of xml data that must be freed.

**Native result:** `char *`.

**Call shape:**

```lm2
document\markup\ezxml\ezxml_toxml(xml := input_xml)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104) · [ezxml.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L106)
