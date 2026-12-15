# text_hash_extra:inih — method reference

Pinned source version: `63 in upstream Meson; pinned upstream commit`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `ini_parse_string`

Supply a C string with `[app]` and `[broken` on separate lines. Pass an application context and a handler that accepts all valid entries.

```lm2
ErrorLine:
    const: text :@char
    handler :document\config\inih\ini_handler
    context :@
    return: int
    run:
        return: document\config\inih\ini_parse_string(text handler context)
```

The second header lacks a closing bracket. The parser returns 2, the first erroneous line number.

[`ini_parse_string`](#method-capi_1117ef09b39579e4)

## Practical examples

- [Read INI settings and locate an invalid line](#scenario-more_data_ini_settings)

## Function examples

[`ini_parse_string_length`](#worked-capi_9e33c6ee265ffd85)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a7d97347b980a1f3"></a>
## `ini_parse`

Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `handler` | `ini_handler` | Callback consuming each parsed section, property name and value; zero reports a processing error. † |
| `user` | `@` | Application context passed to the property handler. † |

**LMX result type:** `int`.

```c
INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )
```

**Native result:** `int`.

**Call shape [`ini_parse`](../document.lm2#L22785):**

```lm2
document\config\inih\ini_parse(input_filename input_handler input_user)
```

<details>
<summary>Details from the library documentation</summary>

For each name=value pair parsed, call handler function with given user
pointer as well as section, name, and value (data only valid for duration
of handler call). Handler should return nonzero on success, zero on error.

Returns 0 on success, line number of first error on parse error (doesn't
stop on first error), -1 on file open error, -2 on memory allocation error
(only when INI_USE_STACK is zero), or -3 on file read error.

See documentation in header file.

</details>

**C implementation:** [ini.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-280)

Source: [ini.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-279) · [ini.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-69) · [LMX adapter: document.lm2:22772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22772) · [ini.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-82) · [LMX adapter: document.lm2:22772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22772)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:82 (inih: ini_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-82) · [LMX adapter: document.lm2:22772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22772)


<a id="method-capi_9a260b6f922c351c"></a>
## `ini_parse_file`

Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `handler` | `ini_handler` | Callback consuming each parsed section, property name and value; zero reports a processing error. † |
| `user` | `@` | Application context passed to the property handler. † |

**LMX result type:** `int`.

```c
INI_API int ini_parse_file ( FILE * file , ini_handler handler , void * user )
```

**Native result:** `int`.

**Call shape [`ini_parse_file`](../document.lm2#L22856):**

```lm2
document\config\inih\ini_parse_file(input_file input_handler input_user)
```

<details>
<summary>Details from the library documentation</summary>

See documentation in header file.

</details>

**C implementation:** [ini.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-273)

Source: [ini.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-272) · [ini.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-84) · [LMX adapter: document.lm2:22844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22844) · [ini.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-86) · [LMX adapter: document.lm2:22844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22844)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:86 (inih: ini_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-86) · [LMX adapter: document.lm2:22844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22844)


<a id="method-capi_40fc52218d9c1768"></a>
## `ini_parse_stream`

Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `ini_reader` | Callback reading the next text line from the supplied input stream. † |
| `stream` | `@` | Application input-stream context passed to the custom line reader. † |
| `handler` | `ini_handler` | Callback consuming each parsed section, property name and value; zero reports a processing error. † |
| `user` | `@` | Application context passed to the property handler. † |

**LMX result type:** `int`.

```c
INI_API int ini_parse_stream ( ini_reader reader , void * stream , ini_handler handler , void * user )
```

**Native result:** `int`.

**Call shape [`ini_parse_stream`](../document.lm2#L22839):**

```lm2
document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
```

<details>
<summary>Details from the library documentation</summary>

See documentation in header file.

</details>

**C implementation:** [ini.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-95)

Source: [ini.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-94) · [ini.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-88) · [LMX adapter: document.lm2:22825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825) · [ini.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-91) · [LMX adapter: document.lm2:22825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:91 (inih: ini_parse_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-91) · [LMX adapter: document.lm2:22825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825)


<a id="method-capi_1117ef09b39579e4"></a>
## `ini_parse_string`

Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |
| `handler` | `ini_handler` | Callback consuming each parsed section, property name and value; zero reports a processing error. † |
| `user` | `@` | Application context passed to the property handler. † |

**LMX result type:** `int`.

```c
INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )
```

**Native result:** `int`.

**Call shape [`ini_parse_string`](../document.lm2#L22801):**

```lm2
document\config\inih\ini_parse_string(input_string input_handler input_user)
```

<details>
<summary>Details from the library documentation</summary>

See documentation in header file.

</details>

**C implementation:** [ini.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-321)

Source: [ini.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-320) · [ini.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-94) · [LMX adapter: document.lm2:22789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22789) · [ini.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-97) · [LMX adapter: document.lm2:22789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22789)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:97 (inih: ini_parse_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-97) · [LMX adapter: document.lm2:22789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22789)

<a id="scenario-more_data_ini_settings"></a>
**Read INI settings and locate an invalid line**

Parse a sensor section containing a name and sample rate. The handler receives section, key and value and copies recognized settings into a structure.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/text_hash_extra_inih.lm2"

IniSettings:
    return: int
    run:
        InihNative\Settings: settings
        Standard\memset(@settings, 0, sizeof(settings))
        Standard\assert(document\config\ini_parse_string("[sensor]\nname=north\nrate=42\n", InihNative\settingsCallback(), @settings) = 0)
        Standard\assert(settings\rate = 42 && Standard\strcmp(@(settings\name[0]), "north") = 0 && settings\fields = 2)
        Standard\assert(document\config\ini_parse_string("[sensor]\ninvalid\n", InihNative\settingsCallback(), @settings) = 2)
        Standard\puts("INI sensor north: rate 42; invalid line 2")
        return: 0
```

Check name north, rate 42 and two accepted fields. A second document containing a line without an equals sign reports error line 2.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9e33c6ee265ffd85"></a>
## `ini_parse_string_length`

Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Number of available INI input bytes in the supplied string. † |
| `handler` | `ini_handler` | Callback consuming each parsed section, property name and value; zero reports a processing error. † |
| `user` | `@` | Application context passed to the property handler. † |

**LMX result type:** `int`.

```c
INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )
```

**Native result:** `int`.

**Call shape [`ini_parse_string_length`](../document.lm2#L22820):**

```lm2
document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
```

<a id="worked-capi_9e33c6ee265ffd85"></a>
**LMX example · `ini_parse_string_length`**

Parse an INI buffer of known length. Send each name and value to the handler and keep the first line number that reports an error.

```lm2
int:
    status := document\config\inih\ini_parse_string_length(source byteCount handler context)
    errorLine := 0
if: status > 0
    errorLine := status
```

Success returns 0. A positive result identifies a line with an error. A negative result indicates a failure during reading or processing.

<details>
<summary>Details from the library documentation</summary>

See documentation in header file.

</details>

**C implementation:** [ini.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-326)

Source: [ini.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-325) · [ini.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-99) · [LMX adapter: document.lm2:22806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22806) · [ini.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-102) · [LMX adapter: document.lm2:22806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22806)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:102 (inih: ini_parse_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-102) · [LMX adapter: document.lm2:22806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22806)
