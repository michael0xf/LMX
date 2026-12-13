# text_paths:cwalk — method reference

Pinned source version: `1.2.9`. License: MIT.

<a id="example"></a>
## LMX example · `cwk_path_normalize`

Use Unix path rules. Provide C string `/a/./b/../c` and a separate eight-byte output buffer.

```lm2
SimplifyPath:
    const: @char: path
    @char: buffer
    return: size_t
    run:
        size_t: capacity := 8
        return: os\path\cwalk\cwk_path_normalize(path buffer capacity)
```

The dot keeps the current directory and `..` cancels the step into `b`. The result `/a/c` has length 4 excluding its terminator.

[`cwk_path_normalize`](#method-capi_1470bbef0221734d)

## Practical examples

- [Change an output file extension](#scenario-data_path_extension)
- [Normalize a path](#scenario-data_path_normalize)
- [Construct a relative link](#scenario-data_path_relative)

## Function examples

[`cwk_path_has_extension`](#worked-capi_3b21db6a7aba0a1a) · [`cwk_path_is_absolute`](#worked-capi_57429dc8c975e83d) · [`cwk_path_is_separator`](#worked-capi_670ea66024d36ce0)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_69c121dbf7dbe341"></a>
## `cwk_path_change_basename`

Changes the basename of a file path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The original path which will be used for the modified path. |
| `new_basename` | `const: @char` | The new basename which will replace the old one. |
| `buffer` | `@char` | The buffer where the changed path will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer where the changed path is written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_basename ( const char * path , const char * new_basename , char * buffer , size_t buffer_size )
```

**Result:** Returns the size which the complete new path would have if it was
not truncated.

**Call shape [`cwk_path_change_basename`](../os.lm2#L6364):**

```lm2
os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function changes the basename of a file path. This function will not
write out more than the specified buffer can contain. However, the
generated string is always null-terminated - even if not the whole path is
written out. The function returns the total number of characters the
complete buffer would have, even if it was not written out completely. The
path may be the same memory address as the buffer.

</details>

**C implementation:** [cwalk.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-972)

Source: [cwalk.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-231) · [LMX adapter: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6352) · [cwalk.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-249) · [LMX adapter: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6352)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:249 (cwalk: cwk_path_change_basename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-249) · [LMX adapter: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6352)


<a id="method-capi_a8bd7373d7c02b53"></a>
## `cwk_path_change_extension`

Changes the extension of a file path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be used to make the change. |
| `new_extension` | `const: @char` | The extension which will be placed within the new path. |
| `buffer` | `@char` | The output buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the output buffer where the result will be written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_extension ( const char * path , const char * new_extension , char * buffer , size_t buffer_size )
```

**Result:** Returns the total size which the output would have if it was not
truncated.

**Call shape [`cwk_path_change_extension`](../os.lm2#L6380):**

```lm2
os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function changes the extension of a file name. The function will
append an extension if the basename does not have an extension, or use the
extension as a basename if the path does not have a basename. This function
will not write out more than the specified buffer can contain. However, the
generated string is always null-terminated - even if not the whole path is
written out. The function returns the total number of characters the
complete buffer would have, even if it was not written out completely. The
path may be the same memory address as the buffer.

</details>

**C implementation:** [cwalk.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1075)

Source: [cwalk.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-294) · [LMX adapter: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6368) · [cwalk.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-315) · [LMX adapter: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6368)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:315 (cwalk: cwk_path_change_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-315) · [LMX adapter: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6368)

<a id="scenario-data_path_extension"></a>
**Change an output file extension**

Derive an output filename by replacing the input extension. Retrieve the new extension separately to check it without parsing the path by hand.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathExtension:
    return: int
    run:
        []char:
            sourcePath := "archive/report.csv\0"
            newExtension := ".json\0"
        @char:
            output := Standard\malloc(128)
            extension := 0
        size_t: length := 0
        Standard\assert(output != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        Standard\assert(os\path\cwk_path_change_extension(@sourcePath[0], @newExtension[0], output, 128) < 128)
        Standard\assert(Standard\strcmp(output, "archive/report.json") = 0)
        Standard\assert(os\path\cwk_path_get_extension(output, @extension, @length))
        Standard\assert(length = 5 && Standard\memcmp(extension, ".json", length) = 0)
        Standard\puts(output)
        Standard\free(output)
        return: 0
```

archive/report.csv becomes archive/report.json; the extension is .json, five bytes long. It refers into the output buffer and is not freed separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.lm3&lang=en&ref=main#line-1)


<a id="method-capi_723ee1a29966d7d8"></a>
## `cwk_path_change_root`

Changes the root of a path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The original path which will get a new root. |
| `new_root` | `const: @char` | The new root which will be placed in the path. |
| `buffer` | `@char` | The output buffer where the result is written to. |
| `buffer_size` | `size_t` | The size of the output buffer where the result is written to. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_root ( const char * path , const char * new_root , char * buffer , size_t buffer_size )
```

**Result:** Returns the total amount of characters of the new path.

**Call shape [`cwk_path_change_root`](../os.lm2#L6396):**

```lm2
os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function changes the root of a path. It does not normalize the result.
The result will be written to a buffer, which might be truncated if the
buffer is not large enough to hold the full path. However, the truncated
result will always be null-terminated. The returned value is the amount of
characters which the resulting path would take if it was not truncated
(excluding the null-terminating character).

</details>

**C implementation:** [cwalk.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-895)

Source: [cwalk.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-171) · [LMX adapter: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6384) · [cwalk.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-188) · [LMX adapter: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6384)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:188 (cwalk: cwk_path_change_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-188) · [LMX adapter: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6384)


<a id="method-capi_8ee943a741172dff"></a>
## `cwk_path_change_segment`

Changes the content of a segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The segment which will be modifier. |
| `value` | `const: @char` | The new content of the segment. |
| `buffer` | `@char` | The buffer where the modified path will be written to. |
| `buffer_size` | `size_t` | The size of the output buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_segment ( struct cwk_segment * segment , const char * value , char * buffer , size_t buffer_size )
```

**Result:** Returns the total size which would have been written if the output
was not truncated.

**Call shape [`cwk_path_change_segment`](../os.lm2#L6487):**

```lm2
os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function overrides the content of a segment to the submitted value and
outputs the whole new path to the submitted buffer. The result might
require less or more space than before if the new value length differs from
the original length. The output is truncated if the new path is larger than
the submitted buffer size, but it is always null-terminated. The source of
the segment and the submitted buffer may be the same.

</details>

**C implementation:** [cwalk.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1361)

Source: [cwalk.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-426) · [LMX adapter: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6474) · [cwalk.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-443) · [LMX adapter: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6474)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:443 (cwalk: cwk_path_change_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-443) · [LMX adapter: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6474)


<a id="method-capi_216201e0298dc98c"></a>
## `cwk_path_get_absolute`

Generates an absolute path based on a base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `const: @char` | The absolute base path on which the relative path will be applied. |
| `path` | `const: @char` | The relative path which will be applied on the base path. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_absolute ( const char * base , const char * path , char * buffer , size_t buffer_size )
```

**Result:** Returns the total amount of characters of the new absolute path.

**Call shape [`cwk_path_get_absolute`](../os.lm2#L6332):**

```lm2
os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function generates an absolute path based on a base path and another
path. It is guaranteed to return an absolute path. If the second submitted
path is absolute, it will override the base path. The result will be
written to a buffer, which might be truncated if the buffer is not large
enough to hold the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

</details>

**C implementation:** [cwalk.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-681)

Source: [cwalk.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-74) · [LMX adapter: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6320) · [cwalk.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-93) · [LMX adapter: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6320)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:93 (cwalk: cwk_path_get_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-93) · [LMX adapter: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6320)


<a id="method-capi_f6ccd4486c2de713"></a>
## `cwk_path_get_basename`

Gets the basename of a file path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `basename` | `const: @@char` | The output of the basename pointer. |
| `length` | `@size_t` | The output of the length of the basename. This may be null if not required. |

```c
CWK_PUBLIC void cwk_path_get_basename ( const char * path , const char * * basename , size_t * length )
```

**Native result:** `void`.

**Call shape [`cwk_path_get_basename`](../os.lm2#L6284):**

```lm2
os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function gets the basename of a file path. A pointer to the beginning
of the basename will be returned through the basename parameter. This
pointer will be positioned on the first letter after the separator. The
length of the file path will be returned through the length parameter. The
length will be set to zero and the basename to NULL if there is no basename
available.

</details>

**C implementation:** [cwalk.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-947)

Source: [cwalk.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-213) · [LMX adapter: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6275) · [cwalk.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-228) · [LMX adapter: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6275)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:228 (cwalk: cwk_path_get_basename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-228) · [LMX adapter: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6275)


<a id="method-capi_1c7dbb91c503421f"></a>
## `cwk_path_get_dirname`

Gets the dirname of a file path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `length` | `@size_t` | The length of the dirname. |

```c
CWK_PUBLIC void cwk_path_get_dirname ( const char * path , size_t * length )
```

**Native result:** `void`.

**Call shape [`cwk_path_get_dirname`](../os.lm2#L6440):**

```lm2
os\path\cwalk\cwk_path_get_dirname(input_path input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function determines the dirname of a file path and returns the length
up to which character is considered to be part of it. If no dirname is
found, the length will be set to zero. The beginning of the dirname is
always equal to the submitted path pointer.

</details>

**C implementation:** [cwalk.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1021)

Source: [cwalk.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-252) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433) · [cwalk.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-263) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:263 (cwalk: cwk_path_get_dirname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-263) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433)


<a id="method-capi_490390dac14bebc0"></a>
## `cwk_path_get_extension`

Gets the extension of a file path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `extension` | `const: @@char` | The output of the extension pointer. |
| `length` | `@size_t` | The output of the length of the extension. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_extension ( const char * path , const char * * extension , size_t * length )
```

**Result:** Returns true if an extension is found or false otherwise.

**Call shape [`cwk_path_get_extension`](../os.lm2#L6299):**

```lm2
os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function extracts the extension portion of a file path. A pointer to
the beginning of the extension will be returned through the extension
parameter if an extension is found and true is returned. This pointer will
be positioned on the dot. The length of the extension name will be returned
through the length parameter. If no extension is found both parameters
won't be touched and false will be returned.

</details>

**C implementation:** [cwalk.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1038)

Source: [cwalk.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-265) · [LMX adapter: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6288) · [cwalk.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-280) · [LMX adapter: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6288)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:280 (cwalk: cwk_path_get_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-280) · [LMX adapter: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6288)


<a id="method-capi_a3ed9c04ac6e8da5"></a>
## `cwk_path_get_first_segment`

Gets the first segment of a path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `segment` | `@struct_cwk_segment` | The segment which will be extracted. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_first_segment ( const char * path , struct cwk_segment * segment )
```

**Result:** Returns true if there is a segment or false if there is none.

**Call shape [`cwk_path_get_first_segment`](../os.lm2#L6461):**

```lm2
os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
```

<details>
<summary>Details from the library documentation</summary>

This function finds the first segment of a path. The position of the
segment is set to the first character after the separator, and the length
counts all characters until the next separator (excluding the separator).

</details>

**C implementation:** [cwalk.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1227)

Source: [cwalk.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-357) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452) · [cwalk.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-368) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:368 (cwalk: cwk_path_get_first_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-368) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452)


<a id="method-capi_4a01ef7cfcfaeab9"></a>
## `cwk_path_get_intersection`

Finds common portions in two paths.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_base` | `const: @char` | The base path which will be compared with the other path. |
| `path_other` | `const: @char` | The other path which will compared with the base path. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_intersection ( const char * path_base , const char * path_other )
```

**Result:** Returns the number of characters which are common in the base path.

**Call shape [`cwk_path_get_intersection`](../os.lm2#L6189):**

```lm2
os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
```

<details>
<summary>Details from the library documentation</summary>

This function finds common portions in two paths and returns the number
characters from the beginning of the base path which are equal to the other
path.

</details>

**C implementation:** [cwalk.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1158)

Source: [cwalk.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-343) · [LMX adapter: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6181) · [cwalk.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-354) · [LMX adapter: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6181)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:354 (cwalk: cwk_path_get_intersection)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-354) · [LMX adapter: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6181)


<a id="method-capi_d21933e8977a4e19"></a>
## `cwk_path_get_last_segment`

Gets the last segment of the path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `segment` | `@struct_cwk_segment` | The segment which will be extracted. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_last_segment ( const char * path , struct cwk_segment * segment )
```

**Result:** Returns true if there is a segment or false if there is none.

**Call shape [`cwk_path_get_last_segment`](../os.lm2#L6469):**

```lm2
os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
```

<details>
<summary>Details from the library documentation</summary>

This function gets the last segment of a path. This function may return
false if the path doesn't contain any segments, in which case the submitted
segment parameter is not modified. The position of the segment is set to
the first character after the separator, and the length counts all
characters until the end of the path (excluding the separator).

</details>

**C implementation:** [cwalk.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1242)

Source: [cwalk.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-371) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452) · [cwalk.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-384) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:384 (cwalk: cwk_path_get_last_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-384) · [LMX adapter: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6452)


<a id="method-capi_6cdac48814727d0f"></a>
## `cwk_path_get_next_segment`

Advances to the next segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The current segment which will be advanced to the next one. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_next_segment ( struct cwk_segment * segment )
```

**Result:** Returns true if another segment was found or false otherwise.

**Call shape [`cwk_path_get_next_segment`](../os.lm2#L6522):**

```lm2
os\path\cwalk\cwk_path_get_next_segment(input_segment)
```

<details>
<summary>Details from the library documentation</summary>

This function advances the current segment to the next segment. If there
are no more segments left, the submitted segment structure will stay
unchanged and false is returned.

</details>

**C implementation:** [cwalk.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1261)

Source: [cwalk.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-387) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515) · [cwalk.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-397) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:397 (cwalk: cwk_path_get_next_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-397) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515)


<a id="method-capi_a367a53e0140b6f9"></a>
## `cwk_path_get_previous_segment`

Moves to the previous segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `@struct_cwk_segment` | The current segment which will be moved to the previous one. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_previous_segment ( struct cwk_segment * segment )
```

**Result:** Returns true if there is a segment before this one or false
otherwise.

**Call shape [`cwk_path_get_previous_segment`](../os.lm2#L6529):**

```lm2
os\path\cwalk\cwk_path_get_previous_segment(input_segment)
```

<details>
<summary>Details from the library documentation</summary>

This function moves the current segment to the previous segment. If the
current segment is the first one, the submitted segment structure will stay
unchanged and false is returned.

</details>

**C implementation:** [cwalk.c:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1299)

Source: [cwalk.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-399) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515) · [cwalk.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-410) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:410 (cwalk: cwk_path_get_previous_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-410) · [LMX adapter: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6515)


<a id="method-capi_8bdafbb7f8f05bcb"></a>
## `cwk_path_get_relative`

Generates a relative path based on a base.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base_directory` | `const: @char` | The base path from which the relative path will start. |
| `path` | `const: @char` | The target path where the relative path will point to. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_relative ( const char * base_directory , const char * path , char * buffer , size_t buffer_size )
```

**Result:** Returns the total amount of characters of the full path.

**Call shape [`cwk_path_get_relative`](../os.lm2#L6316):**

```lm2
os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function generates a relative path based on a base path and another
path. It determines how to get to the submitted path, starting from the
base directory. The result will be written to a buffer, which might be
truncated if the buffer is not large enough to hold the full path. However,
the truncated result will always be null-terminated. The returned value is
the amount of characters which the resulting path would take if it was not
truncated (excluding the null-terminating character).

</details>

**C implementation:** [cwalk.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-753)

Source: [cwalk.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-96) · [LMX adapter: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6304) · [cwalk.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-114) · [LMX adapter: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6304)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:114 (cwalk: cwk_path_get_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-114) · [LMX adapter: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6304)

<a id="scenario-data_path_relative"></a>
**Construct a relative link**

Find the path from a page directory to an image in a sibling directory. Resolve that relative link back to an absolute path to verify its base directory.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathRelative:
    return: int
    run:
        []char:
            basePath := "/srv/site/pages\0"
            imagePath := "/srv/site/assets/logo.svg\0"
        @char:
            relative := Standard\malloc(128)
            restored := Standard\malloc(128)
        Standard\assert(relative != 0 && restored != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        Standard\assert(os\path\cwk_path_get_relative(@basePath[0], @imagePath[0], relative, 128) < 128)
        Standard\assert(Standard\strcmp(relative, "../assets/logo.svg") = 0)
        Standard\assert(os\path\cwk_path_get_absolute(@basePath[0], relative, restored, 128) < 128)
        Standard\assert(Standard\strcmp(restored, "/srv/site/assets/logo.svg") = 0)
        Standard\assert(Standard\strcmp(relative "../assets/logo.svg") = 0)
        Standard\puts("link: ../assets/logo.svg")
        Standard\free(restored)
        Standard\free(relative)
        return: 0
```

The link from /srv/site/pages is ../assets/logo.svg. Resolving it against the page directory restores /srv/site/assets/logo.svg.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.lm3&lang=en&ref=main#line-1)


<a id="method-capi_ca73545fb5618350"></a>
## `cwk_path_get_root`

Determines the root of a path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |
| `length` | `@size_t` | The output of the root length. |

```c
CWK_PUBLIC void cwk_path_get_root ( const char * path , size_t * length )
```

**Native result:** `void`.

**Call shape [`cwk_path_get_root`](../os.lm2#L6447):**

```lm2
os\path\cwalk\cwk_path_get_root(input_path input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function determines the root of a path by finding its length. The
root always starts at the submitted path. If the path has no root, the
length will be set to zero.

</details>

**C implementation:** [cwalk.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-884)

Source: [cwalk.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-159) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433) · [cwalk.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-169) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:169 (cwalk: cwk_path_get_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-169) · [LMX adapter: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6433)


<a id="method-capi_ba6c3f7205f18531"></a>
## `cwk_path_get_segment_type`

Gets the type of the submitted path segment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `segment` | `const: @struct_cwk_segment` | The segment which will be inspected. |

**LMX result type:** `enum_cwk_segment_type`.

```c
CWK_PUBLIC enum cwk_segment_type cwk_path_get_segment_type ( const struct cwk_segment * segment )
```

**Result:** Returns the type of the segment.

**Call shape [`cwk_path_get_segment_type`](../os.lm2#L6510):**

```lm2
os\path\cwalk\cwk_path_get_segment_type(input_segment)
```

<details>
<summary>Details from the library documentation</summary>

This function inspects the contents of the segment and determines the type
of it. Currently, there are three types CWK_NORMAL, CWK_CURRENT and
CWK_BACK. A CWK_NORMAL segment is a normal folder or file entry. A
CWK_CURRENT is a "./" and a CWK_BACK a "../" segment.

</details>

**C implementation:** [cwalk.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1330)

Source: [cwalk.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-412) · [LMX adapter: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6503) · [cwalk.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-423) · [LMX adapter: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6503)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:423 (cwalk: cwk_path_get_segment_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-423) · [LMX adapter: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6503)


<a id="method-capi_825eaee5cbc088aa"></a>
## `cwk_path_get_style`

Gets the path style configuration.

### Arguments

No arguments.

**LMX result type:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_get_style ( void )
```

**Result:** Returns the current path style configuration.

**Call shape [`cwk_path_get_style`](../os.lm2#L6498):**

```lm2
os\path\cwalk\cwk_path_get_style()
```

<details>
<summary>Details from the library documentation</summary>

This function gets the style configuration which is currently used for the
paths. This configuration determines how paths are parsed and generated.

</details>

**C implementation:** [cwalk.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1475)

Source: [cwalk.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-484) · [LMX adapter: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6491) · [cwalk.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-492) · [LMX adapter: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6491)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:492 (cwalk: cwk_path_get_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-492) · [LMX adapter: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6491)


<a id="method-capi_3c35b8300cc05418"></a>
## `cwk_path_guess_style`

Guesses the path style.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |

**LMX result type:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_guess_style ( const char * path )
```

**Result:** Returns the style which is most likely used for the path.

**Call shape [`cwk_path_guess_style`](../os.lm2#L6200):**

```lm2
os\path\cwalk\cwk_path_guess_style(input_path)
```

<details>
<summary>Details from the library documentation</summary>

This function guesses the path style based on a submitted path-string. The
guessing will look at the root and the type of slashes contained in the
path and return the style which is more likely used in the path.

</details>

**C implementation:** [cwalk.c:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1414)

Source: [cwalk.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-459) · [LMX adapter: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6193) · [cwalk.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-469) · [LMX adapter: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6193)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:469 (cwalk: cwk_path_guess_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-469) · [LMX adapter: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6193)


<a id="method-capi_3b21db6a7aba0a1a"></a>
## `cwk_path_has_extension`

Determines whether the file path has an extension.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be inspected. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_has_extension ( const char * path )
```

**Result:** Returns true if the path has an extension or false otherwise.

**Call shape [`cwk_path_has_extension`](../os.lm2#L6211):**

```lm2
os\path\cwalk\cwk_path_has_extension(input_path)
```

<a id="worked-capi_3b21db6a7aba0a1a"></a>
**LMX example · `cwk_path_has_extension`**

Record the answer from `cwk_path_has_extension` and count true results.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_has_extension(path)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

This function determines whether the submitted file path has an extension.
This will evaluate to true if the last segment of the path contains a dot.

</details>

**C implementation:** [cwalk.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1066)

Source: [cwalk.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-283) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204) · [cwalk.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-292) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:292 (cwalk: cwk_path_has_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-292) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)


<a id="method-capi_57429dc8c975e83d"></a>
## `cwk_path_is_absolute`

Determine whether the path is absolute or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be checked. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_absolute ( const char * path )
```

**Result:** Returns true if the path is absolute or false otherwise.

**Call shape [`cwk_path_is_absolute`](../os.lm2#L6218):**

```lm2
os\path\cwalk\cwk_path_is_absolute(input_path)
```

<a id="worked-capi_57429dc8c975e83d"></a>
**LMX example · `cwk_path_is_absolute`**

Record the answer from `cwk_path_is_absolute` and count true results.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_is_absolute(path)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

This function checks whether the path is an absolute path or not. A path is
considered to be absolute if the root ends with a separator.

</details>

**C implementation:** [cwalk.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-929)

Source: [cwalk.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-191) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204) · [cwalk.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-200) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:200 (cwalk: cwk_path_is_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-200) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)


<a id="method-capi_373e6cb7184a409a"></a>
## `cwk_path_is_relative`

Determine whether the path is relative or not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be checked. |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_relative ( const char * path )
```

**Result:** Returns true if the path is relative or false otherwise.

**Call shape [`cwk_path_is_relative`](../os.lm2#L6225):**

```lm2
os\path\cwalk\cwk_path_is_relative(input_path)
```

<details>
<summary>Details from the library documentation</summary>

This function checks whether the path is a relative path or not. A path is
considered to be relative if the root does not end with a separator.

</details>

**C implementation:** [cwalk.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-941)

Source: [cwalk.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-202) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204) · [cwalk.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-211) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:211 (cwalk: cwk_path_is_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-211) · [LMX adapter: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6204)


<a id="method-capi_670ea66024d36ce0"></a>
## `cwk_path_is_separator`

Checks whether the submitted pointer points to a separator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_separator ( const char * str )
```

**Result:** Returns true if it is a separator, or false otherwise.

**Call shape [`cwk_path_is_separator`](../os.lm2#L6236):**

```lm2
os\path\cwalk\cwk_path_is_separator(input_str)
```

<a id="worked-capi_670ea66024d36ce0"></a>
**LMX example · `cwk_path_is_separator`**

Record the answer from `cwk_path_is_separator` and count true results.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_is_separator(str)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

This function simply checks whether the submitted pointer points to a
separator, which has to be null-terminated (but not necessarily after the
separator). The function will return true if it is a separator, or false
otherwise.

</details>

**C implementation:** [cwalk.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1344)

Source: [cwalk.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-446) · [LMX adapter: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6229) · [cwalk.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-457) · [LMX adapter: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6229)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:457 (cwalk: cwk_path_is_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-457) · [LMX adapter: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6229)


<a id="method-capi_56b69d2109e12f89"></a>
## `cwk_path_join`

Joins two paths together.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_a` | `const: @char` | The first path which comes first. |
| `path_b` | `const: @char` | The second path which comes after the first. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join ( const char * path_a , const char * path_b , char * buffer , size_t buffer_size )
```

**Result:** Returns the total amount of characters of the full, combined path.

**Call shape [`cwk_path_join`](../os.lm2#L6348):**

```lm2
os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function generates a new path by combining the two submitted paths. It
will remove double separators, and unlike cwk_path_get_absolute it permits
the use of two relative paths to combine. The result will be written to a
buffer, which might be truncated if the buffer is not large enough to hold
the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

</details>

**C implementation:** [cwalk.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-860)

Source: [cwalk.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-117) · [LMX adapter: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6336) · [cwalk.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-135) · [LMX adapter: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6336)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:135 (cwalk: cwk_path_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-135) · [LMX adapter: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6336)


<a id="method-capi_981e5c75a2c15d7d"></a>
## `cwk_path_join_multiple`

Joins multiple paths together.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `paths` | `const: @@char` | An array of paths which will be joined. |
| `buffer` | `@char` | The buffer where the result will be written to. |
| `buffer_size` | `size_t` | The size of the result buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join_multiple ( const char * * paths , char * buffer , size_t buffer_size )
```

**Result:** Returns the total amount of characters of the full, combined path.

**Call shape [`cwk_path_join_multiple`](../os.lm2#L6412):**

```lm2
os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This function generates a new path by joining multiple paths together. It
will remove double separators, and unlike cwk_path_get_absolute it permits
the use of multiple relative paths to combine. The last path of the
submitted string array must be set to NULL. The result will be written to a
buffer, which might be truncated if the buffer is not large enough to hold
the full path. However, the truncated result will always be
null-terminated. The returned value is the amount of characters which the
resulting path would take if it was not truncated (excluding the
null-terminating character).

</details>

**C implementation:** [cwalk.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-876)

Source: [cwalk.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-138) · [LMX adapter: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6401) · [cwalk.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-156) · [LMX adapter: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6401)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:156 (cwalk: cwk_path_join_multiple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-156) · [LMX adapter: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6401)


<a id="method-capi_1470bbef0221734d"></a>
## `cwk_path_normalize`

Creates a normalized version of the path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | The path which will be normalized. |
| `buffer` | `@char` | The buffer where the new path is written to. |
| `buffer_size` | `size_t` | The size of the buffer. |

**LMX result type:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_normalize ( const char * path , char * buffer , size_t buffer_size )
```

**Result:** The size which the complete normalized path has if it was not
truncated.

**Call shape [`cwk_path_normalize`](../os.lm2#L6428):**

```lm2
os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [cwalk.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1146)

Source: [cwalk.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-318) · [LMX adapter: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6417) · [cwalk.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-340) · [LMX adapter: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6417)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:340 (cwalk: cwk_path_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-340) · [LMX adapter: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6417)

<a id="scenario-data_path_normalize"></a>
**Normalize a path**

Select Unix separators and remove the current-directory and parent-directory segments. This is a string operation and does not require the file to exist.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathNormalize:
    return: int
    run:
        []char: sourcePath := "/home/ana/./notes/../report.txt\0"
        @char: normalized := Standard\malloc(128)
        Standard\assert(normalized != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        size_t: length := os\path\cwk_path_normalize(@sourcePath[0], normalized, 128)
        Standard\assert(length < 128 && length = Standard\strlen(normalized))
        Standard\assert(Standard\strcmp(normalized, "/home/ana/report.txt") = 0)
        Standard\puts(normalized)
        Standard\free(normalized)
        return: 0
```

/home/ana/./notes/../report.txt becomes /home/ana/report.txt. Check the result length and release the buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.lm3&lang=en&ref=main#line-1)


<a id="method-capi_037b944d5b838ad2"></a>
## `cwk_path_set_style`

Configures which path style is used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `enum_cwk_path_style` | The style which will be used from now on. |

```c
CWK_PUBLIC void cwk_path_set_style ( enum cwk_path_style style )
```

**Native result:** `void`.

**Call shape [`cwk_path_set_style`](../os.lm2#L6258):**

```lm2
os\path\cwalk\cwk_path_set_style(input_style)
```

<details>
<summary>Details from the library documentation</summary>

This function configures which path style is used. The following styles are
currently supported.

CWK_STYLE_WINDOWS: Use backslashes as a separator and volume for the root.
CWK_STYLE_UNIX: Use slashes as a separator and a slash for the root.

</details>

**C implementation:** [cwalk.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1467)

Source: [cwalk.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-471) · [LMX adapter: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6253) · [cwalk.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-482) · [LMX adapter: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6253)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [C source: cwalk.h:482 (cwalk: cwk_path_set_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=en#line-482) · [LMX adapter: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6253)
