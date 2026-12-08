# text_paths:cwalk — method reference

Pinned source version: `1.2.9`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_69c121dbf7dbe341"></a>
## `cwk_path_change_basename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The original path which will be used for the modified path. |
| `new_basename` | `const_char_ptr` | The new basename which will replace the old one. |
| `buffer` | `@char` | The buffer where the changed path will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer where the changed path is written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_basename ( const char * path , const char * new_basename , char * buffer , size_t buffer_size )
```

Changes the basename of a file path.

This function changes the basename of a file path. This function will not
write out more than the specified buffer can contain. However, the
generated string is always null-terminated - even if not the whole path is
written out. The function returns the total number of characters the
complete buffer would have, even if it was not written out completely. The
path may be the same memory address as the buffer.

**Result:** Returns the size which the complete new path would have if it was
not truncated.

**Call shape [`cwk_path_change_basename`](../os.lm2#L6196):**

```lm2
os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-972)

Source: [cwalk.h:231](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L231) · [cwalk.h:249](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_basename](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)


<a id="method-capi_a8bd7373d7c02b53"></a>
## `cwk_path_change_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be used to make the change. |
| `new_extension` | `const_char_ptr` | The extension which will be placed within the new path. |
| `buffer` | `@char` | The output buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the output buffer where the result will be written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_extension ( const char * path , const char * new_extension , char * buffer , size_t buffer_size )
```

Changes the extension of a file path.

This function changes the extension of a file name. The function will
append an extension if the basename does not have an extension, or use the
extension as a basename if the path does not have a basename. This function
will not write out more than the specified buffer can contain. However, the
generated string is always null-terminated - even if not the whole path is
written out. The function returns the total number of characters the
complete buffer would have, even if it was not written out completely. The
path may be the same memory address as the buffer.

**Result:** Returns the total size which the output would have if it was not
truncated.

**Call shape [`cwk_path_change_extension`](../os.lm2#L6213):**

```lm2
os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1075)

Source: [cwalk.h:294](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L294) · [cwalk.h:315](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)


<a id="method-capi_723ee1a29966d7d8"></a>
## `cwk_path_change_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The original path which will get a new root. |
| `new_root` | `const_char_ptr` | The new root which will be placed in the path. |
| `buffer` | `@char` | The output buffer where the result is written to. |
| `buffer_size` | `size_t` | The size of the output buffer where the result is written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_root ( const char * path , const char * new_root , char * buffer , size_t buffer_size )
```

Changes the root of a path.

This function changes the root of a path. It does not normalize the result.
The result will be written to a buffer, which might be truncated if the
buffer is not large enough to hold the full path. However, the truncated
result will always be null-terminated. The returned value is the amount of
characters which the resulting path would take if it was not truncated
(excluding the null-terminating character).

**Result:** Returns the total amount of characters of the new path.

**Call shape [`cwk_path_change_root`](../os.lm2#L6230):**

```lm2
os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-895)

Source: [cwalk.h:171](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L171) · [cwalk.h:188](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_root](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)


<a id="method-capi_8ee943a741172dff"></a>
## `cwk_path_change_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The segment which will be modifier. |
| `value` | `const_char_ptr` | The new content of the segment. |
| `buffer` | `@char` | The buffer where the modified path will be written to. |
| `buffer_size` | `size_t` | The size of the output buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_segment ( struct cwk_segment * segment , const char * value , char * buffer , size_t buffer_size )
```

Changes the content of a segment.

This function overrides the content of a segment to the submitted value and
outputs the whole new path to the submitted buffer. The result might
require less or more space than before if the new value length differs from
the original length. The output is truncated if the new path is larger than
the submitted buffer size, but it is always null-terminated. The source of
the segment and the submitted buffer may be the same.

**Result:** Returns the total size which would have been written if the output
was not truncated.

**Call shape [`cwk_path_change_segment`](../os.lm2#L6321):**

```lm2
os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1361)

Source: [cwalk.h:426](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L426) · [cwalk.h:443](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)


<a id="method-capi_216201e0298dc98c"></a>
## `cwk_path_get_absolute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `const_char_ptr` | The absolute base path on which the relative path will be applied. |
| `path` | `const_char_ptr` | The relative path which will be applied on the base path. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_absolute ( const char * base , const char * path , char * buffer , size_t buffer_size )
```

Generates an absolute path based on a base.

This function generates an absolute path based on a base path and another
path. It is guaranteed to return an absolute path. If the second submitted
path is absolute, it will override the base path. The result will be
written to a buffer, which might be truncated if the buffer is not large
enough to hold the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

**Result:** Returns the total amount of characters of the new absolute path.

**Call shape [`cwk_path_get_absolute`](../os.lm2#L6162):**

```lm2
os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-681)

Source: [cwalk.h:74](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L74) · [cwalk.h:93](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_absolute](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)


<a id="method-capi_f6ccd4486c2de713"></a>
## `cwk_path_get_basename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `basename` | `const_char_ptr_ptr` | The output of the basename pointer. |
| `length` | `@size_t` | The output of the length of the basename. This may be null if not required. |

```c
CWK_PUBLIC void cwk_path_get_basename ( const char * path , const char * * basename , size_t * length )
```

Gets the basename of a file path.

This function gets the basename of a file path. A pointer to the beginning
of the basename will be returned through the basename parameter. This
pointer will be positioned on the first letter after the separator. The
length of the file path will be returned through the length parameter. The
length will be set to zero and the basename to NULL if there is no basename
available.

**Native result:** `void`.

**Call shape [`cwk_path_get_basename`](../os.lm2#L6112):**

```lm2
os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-947)

Source: [cwalk.h:213](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L213) · [cwalk.h:228](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_basename](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)


<a id="method-capi_1c7dbb91c503421f"></a>
## `cwk_path_get_dirname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `length` | `@size_t` | The length of the dirname. |

```c
CWK_PUBLIC void cwk_path_get_dirname ( const char * path , size_t * length )
```

Gets the dirname of a file path.

This function determines the dirname of a file path and returns the length
up to which character is considered to be part of it. If no dirname is
found, the length will be set to zero. The beginning of the dirname is
always equal to the submitted path pointer.

**Native result:** `void`.

**Call shape [`cwk_path_get_dirname`](../os.lm2#L6274):**

```lm2
os\path\cwalk\cwk_path_get_dirname(input_path input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1021)

Source: [cwalk.h:252](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L252) · [cwalk.h:263](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_dirname](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)


<a id="method-capi_490390dac14bebc0"></a>
## `cwk_path_get_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `extension` | `const_char_ptr_ptr` | The output of the extension pointer. |
| `length` | `@size_t` | The output of the length of the extension. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_extension ( const char * path , const char * * extension , size_t * length )
```

Gets the extension of a file path.

This function extracts the extension portion of a file path. A pointer to
the beginning of the extension will be returned through the extension
parameter if an extension is found and true is returned. This pointer will
be positioned on the dot. The length of the extension name will be returned
through the length parameter. If no extension is found both parameters
won't be touched and false will be returned.

**Result:** Returns true if an extension is found or false otherwise.

**Call shape [`cwk_path_get_extension`](../os.lm2#L6127):**

```lm2
os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1038)

Source: [cwalk.h:265](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L265) · [cwalk.h:280](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)


<a id="method-capi_a3ed9c04ac6e8da5"></a>
## `cwk_path_get_first_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `segment` | `@struct_cwk_segment` | The segment which will be extracted. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_first_segment ( const char * path , struct cwk_segment * segment )
```

Gets the first segment of a path.

This function finds the first segment of a path. The position of the
segment is set to the first character after the separator, and the length
counts all characters until the next separator (excluding the separator).

**Result:** Returns true if there is a segment or false if there is none.

**Call shape [`cwk_path_get_first_segment`](../os.lm2#L6295):**

```lm2
os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1227)

Source: [cwalk.h:357](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L357) · [cwalk.h:368](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_first_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)


<a id="method-capi_4a01ef7cfcfaeab9"></a>
## `cwk_path_get_intersection`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_base` | `const_char_ptr` | The base path which will be compared with the other path. |
| `path_other` | `const_char_ptr` | The other path which will compared with the base path. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_intersection ( const char * path_base , const char * path_other )
```

Finds common portions in two paths.

This function finds common portions in two paths and returns the number
characters from the beginning of the base path which are equal to the other
path.

**Result:** Returns the number of characters which are common in the base path.

**Call shape [`cwk_path_get_intersection`](../os.lm2#L6011):**

```lm2
os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1158)

Source: [cwalk.h:343](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L343) · [cwalk.h:354](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_intersection](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)


<a id="method-capi_d21933e8977a4e19"></a>
## `cwk_path_get_last_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `segment` | `@struct_cwk_segment` | The segment which will be extracted. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_last_segment ( const char * path , struct cwk_segment * segment )
```

Gets the last segment of the path.

This function gets the last segment of a path. This function may return
false if the path doesn't contain any segments, in which case the submitted
segment parameter is not modified. The position of the segment is set to
the first character after the separator, and the length counts all
characters until the end of the path (excluding the separator).

**Result:** Returns true if there is a segment or false if there is none.

**Call shape [`cwk_path_get_last_segment`](../os.lm2#L6303):**

```lm2
os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1242)

Source: [cwalk.h:371](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L371) · [cwalk.h:384](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_last_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)


<a id="method-capi_6cdac48814727d0f"></a>
## `cwk_path_get_next_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The current segment which will be advanced to the next one. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_next_segment ( struct cwk_segment * segment )
```

Advances to the next segment.

This function advances the current segment to the next segment. If there
are no more segments left, the submitted segment structure will stay
unchanged and false is returned.

**Result:** Returns true if another segment was found or false otherwise.

**Call shape [`cwk_path_get_next_segment`](../os.lm2#L6356):**

```lm2
os\path\cwalk\cwk_path_get_next_segment(input_segment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1261)

Source: [cwalk.h:387](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L387) · [cwalk.h:397](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_next_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)


<a id="method-capi_a367a53e0140b6f9"></a>
## `cwk_path_get_previous_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The current segment which will be moved to the previous one. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_previous_segment ( struct cwk_segment * segment )
```

Moves to the previous segment.

This function moves the current segment to the previous segment. If the
current segment is the first one, the submitted segment structure will stay
unchanged and false is returned.

**Result:** Returns true if there is a segment before this one or false
otherwise.

**Call shape [`cwk_path_get_previous_segment`](../os.lm2#L6363):**

```lm2
os\path\cwalk\cwk_path_get_previous_segment(input_segment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1299)

Source: [cwalk.h:399](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L399) · [cwalk.h:410](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_previous_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)


<a id="method-capi_8bdafbb7f8f05bcb"></a>
## `cwk_path_get_relative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base_directory` | `const_char_ptr` | The base path from which the relative path will start. |
| `path` | `const_char_ptr` | The target path where the relative path will point to. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_relative ( const char * base_directory , const char * path , char * buffer , size_t buffer_size )
```

Generates a relative path based on a base.

This function generates a relative path based on a base path and another
path. It determines how to get to the submitted path, starting from the
base directory. The result will be written to a buffer, which might be
truncated if the buffer is not large enough to hold the full path. However,
the truncated result will always be null-terminated. The returned value is
the amount of characters which the resulting path would take if it was not
truncated (excluding the null-terminating character).

**Result:** Returns the total amount of characters of the full path.

**Call shape [`cwk_path_get_relative`](../os.lm2#L6145):**

```lm2
os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-753)

Source: [cwalk.h:96](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L96) · [cwalk.h:114](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_relative](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)


<a id="method-capi_ca73545fb5618350"></a>
## `cwk_path_get_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |
| `length` | `@size_t` | The output of the root length. |

```c
CWK_PUBLIC void cwk_path_get_root ( const char * path , size_t * length )
```

Determines the root of a path.

This function determines the root of a path by finding its length. The
root always starts at the submitted path. If the path has no root, the
length will be set to zero.

**Native result:** `void`.

**Call shape [`cwk_path_get_root`](../os.lm2#L6281):**

```lm2
os\path\cwalk\cwk_path_get_root(input_path input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-884)

Source: [cwalk.h:159](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L159) · [cwalk.h:169](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_root](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)


<a id="method-capi_ba6c3f7205f18531"></a>
## `cwk_path_get_segment_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@const_struct_cwk_segment` | The segment which will be inspected. |

**LMX result type:** `enum_cwk_segment_type`.

```c
CWK_PUBLIC enum cwk_segment_type cwk_path_get_segment_type ( const struct cwk_segment * segment )
```

Gets the type of the submitted path segment.

This function inspects the contents of the segment and determines the type
of it. Currently, there are three types CWK_NORMAL, CWK_CURRENT and
CWK_BACK. A CWK_NORMAL segment is a normal folder or file entry. A
CWK_CURRENT is a "./" and a CWK_BACK a "../" segment.

**Result:** Returns the type of the segment.

**Call shape [`cwk_path_get_segment_type`](../os.lm2#L6344):**

```lm2
os\path\cwalk\cwk_path_get_segment_type(input_segment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1330)

Source: [cwalk.h:412](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L412) · [cwalk.h:423](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_segment_type](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)


<a id="method-capi_825eaee5cbc088aa"></a>
## `cwk_path_get_style`

### Arguments

No arguments.

**LMX result type:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_get_style ( void )
```

Gets the path style configuration.

This function gets the style configuration which is currently used for the
paths. This configuration determines how paths are parsed and generated.

**Result:** Returns the current path style configuration.

**Call shape [`cwk_path_get_style`](../os.lm2#L6332):**

```lm2
os\path\cwalk\cwk_path_get_style()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cwalk.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1475)

Source: [cwalk.h:484](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L484) · [cwalk.h:492](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)


<a id="method-capi_3c35b8300cc05418"></a>
## `cwk_path_guess_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |

**LMX result type:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_guess_style ( const char * path )
```

Guesses the path style.

This function guesses the path style based on a submitted path-string. The
guessing will look at the root and the type of slashes contained in the
path and return the style which is more likely used in the path.

**Result:** Returns the style which is most likely used for the path.

**Call shape [`cwk_path_guess_style`](../os.lm2#L6022):**

```lm2
os\path\cwalk\cwk_path_guess_style(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1414)

Source: [cwalk.h:459](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L459) · [cwalk.h:469](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_guess_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)


<a id="method-capi_3b21db6a7aba0a1a"></a>
## `cwk_path_has_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be inspected. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_has_extension ( const char * path )
```

Determines whether the file path has an extension.

This function determines whether the submitted file path has an extension.
This will evaluate to true if the last segment of the path contains a dot.

**Result:** Returns true if the path has an extension or false otherwise.

**Call shape [`cwk_path_has_extension`](../os.lm2#L6033):**

```lm2
os\path\cwalk\cwk_path_has_extension(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1066)

Source: [cwalk.h:283](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L283) · [cwalk.h:292](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_has_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)


<a id="method-capi_57429dc8c975e83d"></a>
## `cwk_path_is_absolute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be checked. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_absolute ( const char * path )
```

Determine whether the path is absolute or not.

This function checks whether the path is an absolute path or not. A path is
considered to be absolute if the root ends with a separator.

**Result:** Returns true if the path is absolute or false otherwise.

**Call shape [`cwk_path_is_absolute`](../os.lm2#L6040):**

```lm2
os\path\cwalk\cwk_path_is_absolute(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-929)

Source: [cwalk.h:191](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L191) · [cwalk.h:200](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_absolute](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)


<a id="method-capi_373e6cb7184a409a"></a>
## `cwk_path_is_relative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be checked. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_relative ( const char * path )
```

Determine whether the path is relative or not.

This function checks whether the path is a relative path or not. A path is
considered to be relative if the root does not end with a separator.

**Result:** Returns true if the path is relative or false otherwise.

**Call shape [`cwk_path_is_relative`](../os.lm2#L6047):**

```lm2
os\path\cwalk\cwk_path_is_relative(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-941)

Source: [cwalk.h:202](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L202) · [cwalk.h:211](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_relative](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)


<a id="method-capi_670ea66024d36ce0"></a>
## `cwk_path_is_separator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_separator ( const char * str )
```

Checks whether the submitted pointer points to a separator.

This function simply checks whether the submitted pointer points to a
separator, which has to be null-terminated (but not necessarily after the
separator). The function will return true if it is a separator, or false
otherwise.

**Result:** Returns true if it is a separator, or false otherwise.

**Call shape [`cwk_path_is_separator`](../os.lm2#L6058):**

```lm2
os\path\cwalk\cwk_path_is_separator(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1344)

Source: [cwalk.h:446](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L446) · [cwalk.h:457](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_separator](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)


<a id="method-capi_56b69d2109e12f89"></a>
## `cwk_path_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_a` | `const_char_ptr` | The first path which comes first. |
| `path_b` | `const_char_ptr` | The second path which comes after the first. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join ( const char * path_a , const char * path_b , char * buffer , size_t buffer_size )
```

Joins two paths together.

This function generates a new path by combining the two submitted paths. It
will remove double separators, and unlike cwk_path_get_absolute it permits
the use of two relative paths to combine. The result will be written to a
buffer, which might be truncated if the buffer is not large enough to hold
the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

**Result:** Returns the total amount of characters of the full, combined path.

**Call shape [`cwk_path_join`](../os.lm2#L6179):**

```lm2
os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-860)

Source: [cwalk.h:117](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L117) · [cwalk.h:135](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_join](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)


<a id="method-capi_981e5c75a2c15d7d"></a>
## `cwk_path_join_multiple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `paths` | `const_char_ptr_ptr` | An array of paths which will be joined. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join_multiple ( const char * * paths , char * buffer , size_t buffer_size )
```

Joins multiple paths together.

This function generates a new path by joining multiple paths together. It
will remove double separators, and unlike cwk_path_get_absolute it permits
the use of multiple relative paths to combine. The last path of the
submitted string array must be set to NULL. The result will be written to a
buffer, which might be truncated if the buffer is not large enough to hold
the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

**Result:** Returns the total amount of characters of the full, combined path.

**Call shape [`cwk_path_join_multiple`](../os.lm2#L6246):**

```lm2
os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-876)

Source: [cwalk.h:138](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L138) · [cwalk.h:156](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_join_multiple](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)


<a id="method-capi_1470bbef0221734d"></a>
## `cwk_path_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The path which will be normalized. |
| `buffer` | `@char` | The buffer where the new path is written to. |
| `buffer_size` | `size_t` | The size of the buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_normalize ( const char * path , char * buffer , size_t buffer_size )
```

Creates a normalized version of the path.

This function creates a normalized version of the path within the specified
buffer. This function will not write out more than the specified buffer can
contain. However, the generated string is always null-terminated - even if
not the whole path is written out. The function returns the total number of
characters the complete buffer would have, even if it was not written out
completely. The path may be the same memory address as the buffer.

The following will be true for the normalized path:
1) "../" will be resolved.
2) "./" will be removed.
3) double separators will be fixed with a single separator.
4) separator suffixes will be removed.

**Result:** The size which the complete normalized path has if it was not
truncated.

**Call shape [`cwk_path_normalize`](../os.lm2#L6262):**

```lm2
os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1146)

Source: [cwalk.h:318](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L318) · [cwalk.h:340](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_normalize](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)


<a id="method-capi_037b944d5b838ad2"></a>
## `cwk_path_set_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `enum_cwk_path_style` | The style which will be used from now on. |

```c
CWK_PUBLIC void cwk_path_set_style ( enum cwk_path_style style )
```

Configures which path style is used.

This function configures which path style is used. The following styles are
currently supported.

CWK_STYLE_WINDOWS: Use backslashes as a separator and volume for the root.
CWK_STYLE_UNIX: Use slashes as a separator and a slash for the root.

**Native result:** `void`.

**Call shape [`cwk_path_set_style`](../os.lm2#L6088):**

```lm2
os\path\cwalk\cwk_path_set_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cwalk.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1467)

Source: [cwalk.h:471](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L471) · [cwalk.h:482](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_set_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)
