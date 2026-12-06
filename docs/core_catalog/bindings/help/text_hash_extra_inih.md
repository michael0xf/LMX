# text_hash_extra:inih — method reference

Pinned source version: `63 in upstream Meson; pinned upstream commit`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_a7d97347b980a1f3"></a>
## `ini_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `handler` | `ini_handler` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )
```

Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

For each name=value pair parsed, call handler function with given user
pointer as well as section, name, and value (data only valid for duration
of handler call). Handler should return nonzero on success, zero on error.

Returns 0 on success, line number of first error on parse error (doesn't
stop on first error), -1 on file open error, -2 on memory allocation error
(only when INI_USE_STACK is zero), or -3 on file read error.

See documentation in header file.

**Native result:** `int`.

**Call shape:**

```lm2
document\config\inih\ini_parse(filename := input_filename; handler := input_handler; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ini.c:279](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L279) · [ini.h:69](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L69) · [ini.h:82](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L82)


<a id="method-capi_9a260b6f922c351c"></a>
## `ini_parse_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `FILE *` | Parameter of the source C declaration. |
| `handler` | `ini_handler` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
INI_API int ini_parse_file ( FILE * file , ini_handler handler , void * user )
```

Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

See documentation in header file.

**Native result:** `int`.

**Call shape:**

```lm2
document\config\inih\ini_parse_file(file := input_file; handler := input_handler; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ini.c:272](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L272) · [ini.h:84](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L84) · [ini.h:86](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L86)


<a id="method-capi_40fc52218d9c1768"></a>
## `ini_parse_stream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `reader` | `ini_reader` | Parameter of the source C declaration. |
| `stream` | `void *` | Parameter of the source C declaration. |
| `handler` | `ini_handler` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
INI_API int ini_parse_stream ( ini_reader reader , void * stream , ini_handler handler , void * user )
```

Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

See documentation in header file.

**Native result:** `int`.

**Call shape:**

```lm2
document\config\inih\ini_parse_stream(reader := input_reader; stream := input_stream; handler := input_handler; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ini.c:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L94) · [ini.h:88](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L88) · [ini.h:91](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L91)


<a id="method-capi_1117ef09b39579e4"></a>
## `ini_parse_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `const char *` | Parameter of the source C declaration. |
| `handler` | `ini_handler` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )
```

Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

See documentation in header file.

**Native result:** `int`.

**Call shape:**

```lm2
document\config\inih\ini_parse_string(string := input_string; handler := input_handler; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ini.c:320](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L320) · [ini.h:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L94) · [ini.h:97](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L97)


<a id="method-capi_9e33c6ee265ffd85"></a>
## `ini_parse_string_length`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `handler` | `ini_handler` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )
```

Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

See documentation in header file.

**Native result:** `int`.

**Call shape:**

```lm2
document\config\inih\ini_parse_string_length(string := input_string; length := input_length; handler := input_handler; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ini.c:325](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L325) · [ini.h:99](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L99) · [ini.h:102](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L102)
