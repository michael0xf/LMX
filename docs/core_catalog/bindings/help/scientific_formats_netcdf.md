# scientific_formats:netcdf — method reference

Pinned source version: `4.10.1`. License: UCAR/Unidata permissive AND MIT AND Unicode-DFS-2015 AND Zlib AND bzip2-1.0.6 (retained embedded C components).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_e35390824b54e6ef"></a>
## `NCJaddstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@c.NCjson` | — |
| `sort` | `int` | — |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJaddstring ( NCjson * json , int sort , const char * s )
```

Append an atomic value to an array or dict object.

**Native result:** `int`.

**Call shape [`NCJaddstring`](../document.lm2#L60412):**

```lm2
document\json\netcdf\NCJaddstring(input_json input_sort input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L98) · [ncjson.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L99)


<a id="method-capi_661e470e6a3e732d"></a>
## `NCJappend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `value` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJappend ( NCjson * object , NCjson * value )
```

Append value to an array or dict object.

**Native result:** `int`.

**Call shape [`NCJappend`](../document.lm2#L60474):**

```lm2
document\json\netcdf\NCJappend(input_object input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1052) · [ncjson.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L101) · [ncjson.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L102)


<a id="method-capi_da1d17e1f998d296"></a>
## `NCJappendint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `n` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | — |

```c
OPTEXPORT int NCJappendint ( NCjson * object , long long n )
```

Append int value to an array or dict object.

Append int value into an array/dict object.

**Native result:** `int`.

**Call shape [`NCJappendint`](../document.lm2#L60338):**

```lm2
document\json\netcdf\NCJappendint(input_object input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1088) · [ncjson.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L107) · [ncjson.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L108)


<a id="method-capi_7068552461a41a37"></a>
## `NCJappendstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `sort` | `int` | — |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJappendstring ( NCjson * object , int sort , const char * s )
```

Append string value to an array or dict object.

**Native result:** `int`.

**Call shape [`NCJappendstring`](../document.lm2#L60426):**

```lm2
document\json\netcdf\NCJappendstring(input_object input_sort input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1069) · [ncjson.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L104) · [ncjson.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L105)


<a id="method-capi_cbd23dda9812a0d9"></a>
## `NCJclone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `clonep` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJclone ( const NCjson * json , NCjson * * clonep )
```

Deep clone a json object

**Native result:** `int`.

**Call shape [`NCJclone`](../document.lm2#L60223):**

```lm2
document\json\netcdf\NCJclone(input_json input_clonep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L125) · [ncjson.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L126)


<a id="method-capi_9c5f6c395dde1360"></a>
## `NCJcvt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `outsort` | `int` | — |
| `output` | `c.lmx_scientific_formats_netcdf_struct_NCJconst_32cf339f6d` | — |

```c
OPTEXPORT int NCJcvt ( const NCjson * value , int outsort , struct NCJconst * output )
```

Convert one json sort to value of another type; don't use union so we can know when to reclaim sval

Convert a JSON value to an equivalent value of a specified sort

**Native result:** `int`.

**Call shape [`NCJcvt`](../document.lm2#L60210):**

```lm2
document\json\netcdf\NCJcvt(input_value input_outsort input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L729) · [ncjson.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L95) · [ncjson.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L96)


<a id="method-capi_4c6c927347fc31d1"></a>
## `NCJdictget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `valuep` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_3d87fe42aa` | — |

```c
OPTEXPORT int NCJdictget ( const NCjson * dict , const char * key , const NCjson * * valuep )
```

Get dict key value by name

**Native result:** `int`.

**Call shape [`NCJdictget`](../document.lm2#L60195):**

```lm2
document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L89) · [ncjson.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L90)


<a id="method-capi_fa8736fb2695f30a"></a>
## `NCJdictlookup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT NCjson * NCJdictlookup ( const NCjson * dict , const char * key )
```

Functional version of NCJdictget

**Native result:** `NCjson *`.

**Call shape [`NCJdictlookup`](../document.lm2#L60180):**

```lm2
document\json\netcdf\NCJdictlookup(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L647) · [ncjson.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L92) · [ncjson.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L93)


<a id="method-capi_454e151352c9664b"></a>
## `NCJdictsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jdict` | `@c.NCjson` | — |

```c
extern void NCJdictsort ( NCjson * jdict )
```

Sort a dictionary by key

**Native result:** `void`.

**Call shape [`NCJdictsort`](../document.lm2#L60453):**

```lm2
document\json\netcdf\NCJdictsort(input_jdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L136) · [ncjson.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L137)


<a id="method-capi_73f88ac109857adb"></a>
## `NCJdump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |
| `arg3` | `@c.FILE` | — |

```c
OPTEXPORT void NCJdump ( const NCjson * json , unsigned flags , FILE * )
```

dump NCjson* object to output file

**Native result:** `void`.

**Call shape [`NCJdump`](../document.lm2#L60250):**

```lm2
document\json\netcdf\NCJdump(input_json input_flags input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L130) · [ncjson.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L131)


<a id="method-capi_c3fae8addd96309b"></a>
## `NCJinsert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jvalue` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJinsert ( NCjson * object , const char * key , NCjson * jvalue )
```

Insert (string)key-(NCjson*)value pair into a dict object. key will be copied; jvalue will not

Insert key-value pair into a dict object. key will be strdup'd, jvalue will be used without copying.
If key already exists, then it's value is overwritten

**Native result:** `int`.

**Call shape [`NCJinsert`](../document.lm2#L60383):**

```lm2
document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L973) · [ncjson.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L110) · [ncjson.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L111)


<a id="method-capi_423059d24ca92e9a"></a>
## `NCJinsertint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `n` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | — |

```c
OPTEXPORT int NCJinsertint ( NCjson * object , const char * key , long long n )
```

Insert key-value pair into a dict object. key and value will be copied

Insert key-value pair into a dict object. key will be strdup'd

**Native result:** `int`.

**Call shape [`NCJinsertint`](../document.lm2#L60353):**

```lm2
document\json\netcdf\NCJinsertint(input_object input_key input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1031) · [ncjson.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L119) · [ncjson.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L120)


<a id="method-capi_9e6b722a66fac293"></a>
## `NCJinsertstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int NCJinsertstring ( NCjson * object , const char * key , const char * value )
```

Insert key-value pair into a dict object. key and value will be copied

Insert key-value pair into a dict object. key will be strdup'd

**Native result:** `int`.

**Call shape [`NCJinsertstring`](../document.lm2#L60368):**

```lm2
document\json\netcdf\NCJinsertstring(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1014) · [ncjson.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L113) · [ncjson.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L114)


<a id="method-capi_226285a09c93e559"></a>
## `NCJnew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sort` | `int` | — |
| `objectp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnew ( int sort , NCjson * * objectp )
```

Create a new JSON node of a given sort

Build Functions

**Native result:** `int`.

**Call shape [`NCJnew`](../document.lm2#L60308):**

```lm2
document\json\netcdf\NCJnew(input_sort input_objectp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L566) · [ncjson.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L80) · [ncjson.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L81)


<a id="method-capi_4839f8bbb92435c6"></a>
## `NCJnewstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sort` | `int` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnewstring ( int sort , const char * value , NCjson * * jsonp )
```

Create new json object with given string content

**Native result:** `int`.

**Call shape [`NCJnewstring`](../document.lm2#L60295):**

```lm2
document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L83) · [ncjson.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L84)


<a id="method-capi_7f3f63a2957bff6d"></a>
## `NCJnewstringn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sort` | `int` | — |
| `len` | `size_t` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJnewstringn ( int sort , size_t len , const char * value , NCjson * * jsonp )
```

Create new json object with given counted string content

**Native result:** `int`.

**Call shape [`NCJnewstringn`](../document.lm2#L60325):**

```lm2
document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L86) · [ncjson.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L87)


<a id="method-capi_e847800ca78f9c91"></a>
## `NCJoverwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.NCjson` | — |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@c.NCjson` | — |

```c
OPTEXPORT int NCJoverwrite ( NCjson * object , const char * key , NCjson * value )
```

Overwrite key-value pair in a dict object. Act like NCJinsert if key not found

Overwrite key-value pair in a dict object.
If key does not exist, then act like NCJinsert().

**Native result:** `int`.

**Call shape [`NCJoverwrite`](../document.lm2#L60397):**

```lm2
document\json\netcdf\NCJoverwrite(input_object input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1104) · [ncjson.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L116) · [ncjson.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L117)


<a id="method-capi_c9bf49a1a6b15e60"></a>
## `NCJparse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `flags` | `unsigned` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJparse ( const char * text , unsigned flags , NCjson * * jsonp )
```

Parse a string to NCjson

**Native result:** `int`.

**Call shape [`NCJparse`](../document.lm2#L60280):**

```lm2
document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L71) · [ncjson.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L72)


<a id="method-capi_528ac750b599817b"></a>
## `NCJparsen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `size_t` | — |
| `text` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `flags` | `unsigned` | — |
| `jsonp` | `@@c.NCjson` | — |

```c
OPTEXPORT int NCJparsen ( size_t len , const char * text , unsigned flags , NCjson * * jsonp )
```

Parse a counted string to NCjson

**Native result:** `int`.

**Call shape [`NCJparsen`](../document.lm2#L60443):**

```lm2
document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L74) · [ncjson.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L75)


<a id="method-capi_09723d711859db97"></a>
## `NCJreclaim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@c.NCjson` | — |

```c
OPTEXPORT void NCJreclaim ( NCjson * json )
```

Reclaim a JSON tree

**Native result:** `void`.

**Call shape [`NCJreclaim`](../document.lm2#L60462):**

```lm2
document\json\netcdf\NCJreclaim(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L77) · [ncjson.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L78)


<a id="method-capi_efe9d103c1218070"></a>
## `NCJtotext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |

```c
OPTEXPORT const char * NCJtotext ( const NCjson * json , unsigned flags )
```

convert NCjson* object to output string

**Native result:** `const char *`.

**Call shape [`NCJtotext`](../document.lm2#L60236):**

```lm2
document\json\netcdf\NCJtotext(input_json input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L133) · [ncjson.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L134)


<a id="method-capi_63f397ee83c8f1ab"></a>
## `NCJunparse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `c.lmx_scientific_formats_netcdf_readonly_NCjson_89b18a75d7` | — |
| `flags` | `unsigned` | — |
| `textp` | `@@char` | — |

```c
OPTEXPORT int NCJunparse ( const NCjson * json , unsigned flags , char * * textp )
```

Unparser to convert NCjson object to text in buffer

**Native result:** `int`.

**Call shape [`NCJunparse`](../document.lm2#L60265):**

```lm2
document\json\netcdf\NCJunparse(input_json input_flags input_textp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncjson.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1140) · [ncjson.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L122) · [ncjson.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L123)


<a id="method-capi_feeadc2aedcec297"></a>
## `NC_NOOP_inq_filter_avail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `id` | `unsigned` | Ignored. |

```c
EXTERNL int NC_NOOP_inq_filter_avail ( int ncid , unsigned id )
```

No-op for filter availability check. Always returns NC_ENOFILTER.

**Result:** ::NC_ENOFILTER No filter available.

**Call shape [`NC_NOOP_inq_filter_avail`](../document.lm2#L71221):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_filter_avail(input_ncid input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L147) · [netcdf_dispatch.h.in:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L194)


<a id="method-capi_855542a0a7d4e68e"></a>
## `NC_NOOP_inq_var_filter_ids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `nfilters` | `@size_t` | Gets 0 if non-NULL. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Ignored. |

```c
EXTERNL int NC_NOOP_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

No-op for filter inquiry. Reports zero filters.

**Result:** ::NC_NOERR No error.

**Call shape [`NC_NOOP_inq_var_filter_ids`](../document.lm2#L70385):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L110) · [netcdf_dispatch.h.in:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L192)


<a id="method-capi_1b166bce154036a1"></a>
## `NC_NOOP_inq_var_filter_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `id` | `unsigned` | Ignored. |
| `nparams` | `@size_t` | Ignored. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Ignored. |

```c
EXTERNL int NC_NOOP_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

No-op for filter info inquiry. Always returns NC_ENOFILTER.

**Result:** ::NC_ENOFILTER No filter defined.

**Call shape [`NC_NOOP_inq_var_filter_info`](../document.lm2#L70517):**

```lm2
document\netcdf\netcdf\NC_NOOP_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L128) · [netcdf_dispatch.h.in:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L193)


<a id="method-capi_89dd6b64e108e650"></a>
## `NC_NOTNC3_get_varm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Ignored. |
| `edges` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Ignored. |
| `stride` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Ignored. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Ignored. |
| `value0` | `@` | Ignored. |
| `memtype` | `c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC3_get_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , void * value0 , nc_type memtype )
```

These functions are for dispatch layers that don't want to implement the deprecated varm functions. They return NC_ENOTNC3.

This function only does anything for netcdf-3 files.

**Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

**Call shape [`NC_NOTNC3_get_varm`](../document.lm2#L68822):**

```lm2
document\netcdf\netcdf\NC_NOTNC3_get_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc3.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L12) · [netcdf_dispatch.h.in:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L240) · [netcdf_dispatch.h.in:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L243)


<a id="method-capi_e4bdd0f8ad60c9ba"></a>
## `NC_NOTNC3_put_varm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Ignored. |
| `edges` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Ignored. |
| `stride` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Ignored. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | Ignored. |
| `value0` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |
| `memtype` | `c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC3_put_varm ( int ncid , int varid , const size_t * start , const size_t * edges , const ptrdiff_t * stride , const ptrdiff_t * imapp , const void * value0 , nc_type memtype )
```

This function only does anything for netcdf-3 files.

**Result:** ::NC_ENOTNC3 Not a netCDF classic format file.

**Call shape [`NC_NOTNC3_put_varm`](../document.lm2#L68239):**

```lm2
document\netcdf\netcdf\NC_NOTNC3_put_varm(input_ncid input_varid input_start input_edges input_stride input_imapp input_value0 input_memtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc3.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc3.c#L35) · [netcdf_dispatch.h.in:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L246)


<a id="method-capi_c0529f17f8dc8680"></a>
## `NC_NOTNC4_def_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `size_t` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `@c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_compound ( int , size_t , const char * , nc_type * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_compound`](../document.lm2#L71123):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_compound(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L195) · [netcdf_dispatch.h.in:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L198)


<a id="method-capi_e38cdd833fbfd494"></a>
## `NC_NOTNC4_def_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `@c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_enum ( int , nc_type , const char * , nc_type * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_enum`](../document.lm2#L65121):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_enum(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L331) · [netcdf_dispatch.h.in:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L209)


<a id="method-capi_44b1de52e0b98cd2"></a>
## `NC_NOTNC4_def_grp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_grp ( int , const char * , int * )
```

Not allowed for classic model.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_grp`](../document.lm2#L64889):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_grp(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L164) · [netcdf_dispatch.h.in:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L196)


<a id="method-capi_cbdfc65f3d5e527c"></a>
## `NC_NOTNC4_def_opaque`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `size_t` | — |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `@c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_opaque ( int , size_t , const char * , nc_type * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_opaque`](../document.lm2#L71133):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_opaque(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L295) · [netcdf_dispatch.h.in:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L213)


<a id="method-capi_f6e0e3f51e5678df"></a>
## `NC_NOTNC4_def_var_chunking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_chunking ( int , int , int , const size_t * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_var_chunking`](../document.lm2#L69623):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_chunking(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L515) · [netcdf_dispatch.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L216)


<a id="method-capi_72097f93d3f1d6c9"></a>
## `NC_NOTNC4_def_var_deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `int` | Ignored. |
| `arg5` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_deflate ( int , int , int , int , int )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_var_deflate`](../document.lm2#L63697):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_deflate(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L480) · [netcdf_dispatch.h.in:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L214)


<a id="method-capi_53ac984006016a4b"></a>
## `NC_NOTNC4_def_var_endian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_endian ( int , int , int )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_var_endian`](../document.lm2#L63643):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_endian(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L533) · [netcdf_dispatch.h.in:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L217)


<a id="method-capi_b7ad7bba2cd8b6f9"></a>
## `NC_NOTNC4_def_var_filter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `unsigned` | Ignored. |
| `arg4` | `size_t` | Ignored. |
| `arg5` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_filter ( int , int , unsigned int , size_t , const unsigned int * )
```

These functions are for dispatch layers that don't implement the enhanced model. They return NC_ENOTNC4.

Not implemented in some dispatch tables

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

**Call shape [`NC_NOTNC4_def_var_filter`](../document.lm2#L70562):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_filter(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L57) · [netcdf_dispatch.h.in:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L186) · [netcdf_dispatch.h.in:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L188)


<a id="method-capi_72b8729ee81e3a99"></a>
## `NC_NOTNC4_def_var_fletcher32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_fletcher32 ( int , int , int )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_var_fletcher32`](../document.lm2#L63652):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_fletcher32(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L499) · [netcdf_dispatch.h.in:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L215)


<a id="method-capi_4c844d6239b7445c"></a>
## `NC_NOTNC4_def_var_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_var_quantize ( int , int , int , int )
```

Not implemented in some dispatch tables

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

**Call shape [`NC_NOTNC4_def_var_quantize`](../document.lm2#L63678):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L22) · [netcdf_dispatch.h.in:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L232)


<a id="method-capi_52277822afabf028"></a>
## `NC_NOTNC4_def_vlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `base_typeid` | `c.nc_type` | Ignored. |
| `arg4` | `@c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC4_def_vlen ( int , const char * , nc_type base_typeid , nc_type * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_def_vlen`](../document.lm2#L64788):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_def_vlen(input_arg1 input_arg2 input_base_typeid input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L313) · [netcdf_dispatch.h.in:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L206)


<a id="method-capi_dd43b7680f3ed37a"></a>
## `NC_NOTNC4_get_var_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `@size_t` | Ignored. |
| `arg4` | `@size_t` | Ignored. |
| `arg5` | `@float` | Ignored. |

```c
EXTERNL int NC_NOTNC4_get_var_chunk_cache ( int , int , size_t * , size_t * , float * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_get_var_chunk_cache`](../document.lm2#L70428):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_get_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L461) · [netcdf_dispatch.h.in:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L219)


<a id="method-capi_e0c5f9110dca339a"></a>
## `NC_NOTNC4_get_vlen_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |
| `arg4` | `@size_t` | Ignored. |
| `arg5` | `@` | Ignored. |

```c
EXTERNL int NC_NOTNC4_get_vlen_element ( int , int , const void * , size_t * , void * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_get_vlen_element`](../document.lm2#L69485):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_get_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L423) · [netcdf_dispatch.h.in:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L208)


<a id="method-capi_3ec35f1c12418fed"></a>
## `NC_NOTNC4_inq_compound_field`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `@char` | Ignored. |
| `arg5` | `@size_t` | Ignored. |
| `arg6` | `@c.nc_type` | — |
| `arg7` | `@int` | Ignored. |
| `arg8` | `@int` | — |

```c
EXTERNL int NC_NOTNC4_inq_compound_field ( int , nc_type , int , char * , size_t * , nc_type * , int * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_compound_field`](../document.lm2#L65475):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_compound_field(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L253) · [netcdf_dispatch.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L203)


<a id="method-capi_ea5393407a92a016"></a>
## `NC_NOTNC4_inq_compound_fieldindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_compound_fieldindex ( int , nc_type , const char * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_compound_fieldindex`](../document.lm2#L65290):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_compound_fieldindex(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L276) · [netcdf_dispatch.h.in:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L205)


<a id="method-capi_af37fe006abf7a3c"></a>
## `NC_NOTNC4_inq_dimids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@int` | Ignored. |
| `arg3` | `@int` | Ignored. |
| `arg4` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_dimids ( int , int * , int * , int )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_dimids`](../document.lm2#L70936):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_dimids(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L675) · [netcdf_dispatch.h.in:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L228)


<a id="method-capi_297595b3a5ff39cf"></a>
## `NC_NOTNC4_inq_enum_ident`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | Ignored. |
| `arg4` | `@char` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_enum_ident ( int , nc_type , long long , char * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_enum_ident`](../document.lm2#L65085):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_enum_ident(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L350) · [netcdf_dispatch.h.in:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L212)


<a id="method-capi_b856df72b2e345ec"></a>
## `NC_NOTNC4_inq_enum_member`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `@char` | Ignored. |
| `arg5` | `@` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_enum_member ( int , nc_type , int , char * , void * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_enum_member`](../document.lm2#L65429):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_enum_member(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L367) · [netcdf_dispatch.h.in:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L211)


<a id="method-capi_05d74f994fee11ac"></a>
## `NC_NOTNC4_inq_grp_full_ncid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_grp_full_ncid ( int , const char * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_grp_full_ncid`](../document.lm2#L64898):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grp_full_ncid(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L643) · [netcdf_dispatch.h.in:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L226)


<a id="method-capi_aedc5d43267e906f"></a>
## `NC_NOTNC4_inq_grp_parent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_grp_parent ( int , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_grp_parent`](../document.lm2#L70692):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grp_parent(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L628) · [netcdf_dispatch.h.in:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L225)


<a id="method-capi_1f280f2b70f77a9d"></a>
## `NC_NOTNC4_inq_grpname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@char` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_grpname ( int , char * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_grpname`](../document.lm2#L70651):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grpname(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L597) · [netcdf_dispatch.h.in:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L223)


<a id="method-capi_f45c5427ba04ff01"></a>
## `NC_NOTNC4_inq_grpname_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@size_t` | Ignored. |
| `arg3` | `@char` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_grpname_full ( int , size_t * , char * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_grpname_full`](../document.lm2#L71075):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grpname_full(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L612) · [netcdf_dispatch.h.in:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L224)


<a id="method-capi_7810f125bc9826db"></a>
## `NC_NOTNC4_inq_grps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@int` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_grps ( int , int * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_grps`](../document.lm2#L70817):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_grps(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L581) · [netcdf_dispatch.h.in:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L222)


<a id="method-capi_2cc33b6dc1943f53"></a>
## `NC_NOTNC4_inq_ncid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_ncid ( int , const char * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_ncid`](../document.lm2#L64907):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_ncid(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L565) · [netcdf_dispatch.h.in:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L221)


<a id="method-capi_5c41036cbd5a3589"></a>
## `NC_NOTNC4_inq_typeid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg3` | `@c.nc_type` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_typeid ( int , const char * , nc_type * )
```

Get the id of a type from the name.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_typeid`](../document.lm2#L64857):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_typeid(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L729) · [netcdf_dispatch.h.in:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L202)


<a id="method-capi_70f063beb029a845"></a>
## `NC_NOTNC4_inq_typeids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@int` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_typeids ( int , int * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_typeids`](../document.lm2#L70826):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_typeids(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L692) · [netcdf_dispatch.h.in:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L229)


<a id="method-capi_014567aa24d74df8"></a>
## `NC_NOTNC4_inq_user_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `@char` | Ignored. |
| `arg4` | `@size_t` | Ignored. |
| `arg5` | `@c.nc_type` | Ignored. |
| `arg6` | `@size_t` | Ignored. |
| `arg7` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_user_type ( int , nc_type , char * , size_t * , nc_type * , size_t * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_user_type`](../document.lm2#L65736):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_user_type(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L708) · [netcdf_dispatch.h.in:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L230)


<a id="method-capi_f0a90662feade137"></a>
## `NC_NOTNC4_inq_var_filter_ids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `nfilters` | `@size_t` | Ignored. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

**Call shape [`NC_NOTNC4_inq_var_filter_ids`](../document.lm2#L70395):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L75) · [netcdf_dispatch.h.in:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L190)


<a id="method-capi_7121ac3c167f796c"></a>
## `NC_NOTNC4_inq_var_filter_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `id` | `unsigned` | Ignored. |
| `nparams` | `@size_t` | Ignored. |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

**Call shape [`NC_NOTNC4_inq_var_filter_info`](../document.lm2#L70528):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L92) · [netcdf_dispatch.h.in:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L191)


<a id="method-capi_44e006f847da6eb3"></a>
## `NC_NOTNC4_inq_var_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `@int` | Ignored. |
| `arg4` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_var_quantize ( int , int , int * , int * )
```

Not implemented in some dispatch tables

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table

**Call shape [`NC_NOTNC4_inq_var_quantize`](../document.lm2#L70178):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_var_quantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L39) · [netcdf_dispatch.h.in:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L233)


<a id="method-capi_869a5ee4046bb2bc"></a>
## `NC_NOTNC4_inq_varids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `@int` | Ignored. |
| `arg3` | `@int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_inq_varids ( int , int * , int * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_inq_varids`](../document.lm2#L70835):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_inq_varids(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L659) · [netcdf_dispatch.h.in:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L227)


<a id="method-capi_09aedf363e5a516b"></a>
## `NC_NOTNC4_insert_array_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `c.nc_type` | — |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `arg4` | `size_t` | — |
| `arg5` | `c.nc_type` | — |
| `arg6` | `int` | — |
| `arg7` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | — |

```c
EXTERNL int NC_NOTNC4_insert_array_compound ( int , nc_type , const char * , size_t , nc_type , int , const int * )
```

**Native result:** `int`.

**Call shape [`NC_NOTNC4_insert_array_compound`](../document.lm2#L65245):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_array_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_dispatch.h.in:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f5fa5bd082cc381"></a>
## `NC_NOTNC4_insert_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `size_t` | Ignored. |
| `arg5` | `c.nc_type` | — |

```c
EXTERNL int NC_NOTNC4_insert_compound ( int , nc_type , const char * , size_t , nc_type )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_insert_compound`](../document.lm2#L65162):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_compound(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L212) · [netcdf_dispatch.h.in:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L199)


<a id="method-capi_904759afdb0b14f5"></a>
## `NC_NOTNC4_insert_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.nc_type` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |

```c
EXTERNL int NC_NOTNC4_insert_enum ( int , nc_type , const char * , const void * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_insert_enum`](../document.lm2#L65202):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_insert_enum(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L386) · [netcdf_dispatch.h.in:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L210)


<a id="method-capi_75c2c788e1ed3430"></a>
## `NC_NOTNC4_put_vlen_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `@` | Ignored. |
| `arg4` | `size_t` | Ignored. |
| `arg5` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |

```c
EXTERNL int NC_NOTNC4_put_vlen_element ( int , int , void * , size_t , const void * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not a netCDF-4 file.

**Call shape [`NC_NOTNC4_put_vlen_element`](../document.lm2#L69793):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_put_vlen_element(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L404) · [netcdf_dispatch.h.in:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L207)


<a id="method-capi_480f0ae1e09540e4"></a>
## `NC_NOTNC4_rename_grp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |

```c
EXTERNL int NC_NOTNC4_rename_grp ( int , const char * )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_rename_grp`](../document.lm2#L64660):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_rename_grp(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L180) · [netcdf_dispatch.h.in:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L197)


<a id="method-capi_653cf386f607aa5f"></a>
## `NC_NOTNC4_set_var_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `size_t` | Ignored. |
| `arg4` | `size_t` | Ignored. |
| `arg5` | `float` | Ignored. |

```c
EXTERNL int NC_NOTNC4_set_var_chunk_cache ( int , int , size_t , size_t , float )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_set_var_chunk_cache`](../document.lm2#L70473):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_set_var_chunk_cache(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L442) · [netcdf_dispatch.h.in:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L218)


<a id="method-capi_1239948be6926fa9"></a>
## `NC_NOTNC4_var_par_access`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |

```c
EXTERNL int NC_NOTNC4_var_par_access ( int , int , int )
```

Not implemented for a dispatch table.

**Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

**Call shape [`NC_NOTNC4_var_par_access`](../document.lm2#L63661):**

```lm2
document\netcdf\netcdf\NC_NOTNC4_var_par_access(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dnotnc4.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L549) · [netcdf_dispatch.h.in:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L220)


<a id="method-capi_9d3ee5b5091df00f"></a>
## `NC_RO__enddef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `h_minfree` | `size_t` | Ignored. |
| `v_align` | `size_t` | Ignored. |
| `v_minfree` | `size_t` | Ignored. |
| `r_align` | `size_t` | Ignored. |

```c
EXTERNL int NC_RO__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO__enddef`](../document.lm2#L71195):**

```lm2
document\netcdf\netcdf\NC_RO__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L204) · [netcdf_dispatch.h.in:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L167)


<a id="method-capi_76348b0f03daed75"></a>
## `NC_RO_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `cmode` | `int` | Ignored. |
| `initialsz` | `size_t` | Ignored. |
| `basepe` | `int` | Ignored. |
| `chunksizehintp` | `@size_t` | Ignored. |
| `parameters` | `@` | Ignored. |
| `arg7` | `c.lmx_scientific_formats_netcdf_readonly_NC_Dispatch_f0d99e906e` | Ignored. |
| `arg8` | `int` | Ignored. |

```c
EXTERNL int NC_RO_create ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , void * parameters , const NC_Dispatch * , int )
```

Read-only dispatch layers can use these functions to return NC_EPERM to all attempts to modify a file.

Not allowed for read-only access.

**Result:** ::NC_EPERM Cannot create files.

**Call shape [`NC_RO_create`](../document.lm2#L64409):**

```lm2
document\netcdf\netcdf\NC_RO_create(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_parameters input_arg7 input_arg8)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L237) · [netcdf_dispatch.h.in:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L161) · [netcdf_dispatch.h.in:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L163)


<a id="method-capi_9447a924fe72ca1d"></a>
## `NC_RO_def_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `len` | `size_t` | Ignored. |
| `idp` | `@int` | Ignored. |

```c
EXTERNL int NC_RO_def_dim ( int ncid , const char * name , size_t len , int * idp )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_def_dim`](../document.lm2#L65022):**

```lm2
document\netcdf\netcdf\NC_RO_def_dim(input_ncid input_name input_len input_idp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L67) · [netcdf_dispatch.h.in:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L182)


<a id="method-capi_a9ce9e32baddc26f"></a>
## `NC_RO_def_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `xtype` | `c.nc_type` | Ignored. |
| `ndims` | `int` | Ignored. |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Ignored. |
| `varidp` | `@int` | Ignored. |

```c
EXTERNL int NC_RO_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_def_var`](../document.lm2#L64748):**

```lm2
document\netcdf\netcdf\NC_RO_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L100) · [netcdf_dispatch.h.in:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L176)


<a id="method-capi_349173e1120e5b38"></a>
## `NC_RO_def_var_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Ignored. |
| `arg2` | `int` | Ignored. |
| `arg3` | `int` | Ignored. |
| `arg4` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |

```c
EXTERNL int NC_RO_def_var_fill ( int , int , int , const void * )
```

Not allowed for classic model access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_def_var_fill`](../document.lm2#L69672):**

```lm2
document\netcdf\netcdf\NC_RO_def_var_fill(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L121) · [netcdf_dispatch.h.in:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L170)


<a id="method-capi_5e6c2d94647a7e11"></a>
## `NC_RO_del_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `arg3` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |

```c
EXTERNL int NC_RO_del_att ( int ncid , int varid , const char * )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_del_att`](../document.lm2#L66499):**

```lm2
document\netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L30) · [netcdf_dispatch.h.in:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L173)


<a id="method-capi_959176b3a72a5430"></a>
## `NC_RO_put_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `datatype` | `c.nc_type` | Ignored. |
| `len` | `size_t` | Ignored. |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Ignored. |
| `arg7` | `c.nc_type` | — |

```c
EXTERNL int NC_RO_put_att ( int ncid , int varid , const char * name , nc_type datatype , size_t len , const void * value , nc_type )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_put_att`](../document.lm2#L66424):**

```lm2
document\netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L46) · [netcdf_dispatch.h.in:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L174)


<a id="method-capi_2a9b435e0f2014c0"></a>
## `NC_RO_put_vara`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `varid` | `int` | — |
| `start` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | — |
| `count` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | — |
| `arg6` | `c.nc_type` | — |

```c
EXTERNL int NC_RO_put_vara ( int ncid , int varid , const size_t * start , const size_t * count , const void * value , nc_type )
```

**Native result:** `int`.

**Call shape [`NC_RO_put_vara`](../document.lm2#L68882):**

```lm2
document\netcdf\netcdf\NC_RO_put_vara(input_ncid input_varid input_start input_count input_value input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_dispatch.h.in:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a52372ebf3f8af0"></a>
## `NC_RO_redef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |

```c
EXTERNL int NC_RO_redef ( int ncid )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_redef`](../document.lm2#L63721):**

```lm2
document\netcdf\netcdf\NC_RO_redef(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L190) · [netcdf_dispatch.h.in:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L166)


<a id="method-capi_4e6bf0e50a261b9a"></a>
## `NC_RO_rename_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `varid` | `int` | Ignored. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |

```c
EXTERNL int NC_RO_rename_att ( int ncid , int varid , const char * name , const char * newname )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_rename_att`](../document.lm2#L65889):**

```lm2
document\netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L13) · [netcdf_dispatch.h.in:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L171)


<a id="method-capi_507b30d7d43f08ce"></a>
## `NC_RO_rename_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |
| `dimid` | `int` | Ignored. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Ignored. |

```c
EXTERNL int NC_RO_rename_dim ( int ncid , int dimid , const char * name )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_rename_dim`](../document.lm2#L66463):**

```lm2
document\netcdf\netcdf\NC_RO_rename_dim(input_ncid input_dimid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L84) · [netcdf_dispatch.h.in:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L183)


<a id="method-capi_7eb0ebe92b787783"></a>
## `NC_RO_rename_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | New name of the variable. |

```c
EXTERNL int NC_RO_rename_var ( int ncid , int varid , const char * name )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_rename_var`](../document.lm2#L66514):**

```lm2
document\netcdf\netcdf\NC_RO_rename_var(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L138) · [netcdf_dispatch.h.in:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L178)


<a id="method-capi_358e8a32148ae5e7"></a>
## `NC_RO_set_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File and group ID. |
| `fillmode` | `int` | File mode. |
| `old_modep` | `@int` | Pointer that gets old mode. Ignored if NULL. |

```c
EXTERNL int NC_RO_set_fill ( int ncid , int fillmode , int * old_modep )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_set_fill`](../document.lm2#L70029):**

```lm2
document\netcdf\netcdf\NC_RO_set_fill(input_ncid input_fillmode input_old_modep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L174) · [netcdf_dispatch.h.in:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L184)


<a id="method-capi_887618405f44f786"></a>
## `NC_RO_sync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | Ignored. |

```c
EXTERNL int NC_RO_sync ( int ncid )
```

Not allowed for read-only access.

**Result:** ::NC_EPERM Not allowed.

**Call shape [`NC_RO_sync`](../document.lm2#L63728):**

```lm2
document\netcdf\netcdf\NC_RO_sync(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dreadonly.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L223) · [netcdf_dispatch.h.in:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L169)


<a id="method-capi_3f15c36ca4a938b3"></a>
## `nc__create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The file name of the new netCDF dataset. |
| `cmode` | `int` | The creation mode flag, the same as in nc_create(). |
| `initialsz` | `size_t` | On some systems, and with custom I/O layers, it may be advantageous to set the size of the output file at creation time. This parameter sets the initial size of the file at creation time. This only applies to classic CDF-1, 2, and 5 files.  The special value NC_SIZEHINT_DEFAULT (which is the value 0), lets the netcdf library choose a suitable initial size. |
| `chunksizehintp` | `@size_t` | A pointer to the chunk size hint, which controls a space versus time tradeoff, memory allocated in the netcdf library versus number of system calls. Because of internal requirements, the value may not be set to exactly the value requested. The actual value chosen is returned by reference. Using a NULL pointer or having the pointer point to the value NC_SIZEHINT_DEFAULT causes the library to choose a default. How the system chooses the default depends on the system. On many systems, the "preferred I/O block size" is available from the stat() system call, struct stat member st_blksize. If this is available it is used. Lacking that, twice the system pagesize is used. Lacking a call to discover the system pagesize, we just set default bufrsize to 8192. The bufrsize is a property of a given open netcdf descriptor ncid, it is not a persistent property of the netcdf dataset. This only applies to classic files. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc__create ( const char * path , int cmode , size_t initialsz , size_t * chunksizehintp , int * ncidp )
```

Create a netCDF file with some extra parameters controlling classic file caching.

Like nc_create(), this function creates a netCDF file.

**Result:** ::NC_NOERR No error.
::NC_ENOMEM System out of memory.
::NC_EHDFERR HDF5 error (netCDF-4 files only).
::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
HDF5 file. (netCDF-4 files only).
::NC_EDISKLESS if there was an error in creating the
in-memory file.

<h1>Examples</h1>

In this example we create a netCDF dataset named foo_large.nc; we
want the dataset to be created in the current directory only if a
dataset with that name does not already exist. We also specify that
bufrsize and initial size for the file.

note: This function uses the same return codes as the nc_create()
function.

**Upstream example:**

```c
 #include <netcdf.h>
 ...
 int status = NC_NOERR;
 int ncid;
 int intialsz = 2048;
 int *bufrsize;
 ...
bufrsize = 1024;
 status = nc__create("foo.nc", NC_NOCLOBBER, initialsz, bufrsize, &ncid);
 if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc__create`](../document.lm2#L64468):**

```lm2
document\netcdf\netcdf\nc__create(input_path input_cmode input_initialsz input_chunksizehintp input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L433) · [netcdf.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L649)


<a id="method-capi_eaf33541d77a35cb"></a>
## `nc__create_mp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | File name. |
| `cmode` | `int` | Create mode. |
| `initialsz` | `size_t` | Initial size of metadata region for classic files, ignored for other files. |
| `basepe` | `int` | Deprecated parameter from the Cray days. |
| `chunksizehintp` | `@size_t` | A pointer to the chunk size hint. This only applies to classic files. |
| `ncidp` | `@int` | Pointer that gets ncid. |

```c
EXTERNL int nc__create_mp ( const char * path , int cmode , size_t initialsz , int basepe , size_t * chunksizehintp , int * ncidp )
```

The following functions were written to accommodate the old Cray systems. Modern HPC systems do not use these functions any more, but use the nc_open_par()/nc_create_par() functions instead. These functions are retained for backward compatibibility. These functions work as advertised, but you can only use "processor element" 0.

Create a file with special (deprecated) Cray settings.

**Result:** ::NC_NOERR No error.

deprecated: This function was used in the old days with the Cray at
NCAR. The Cray is long gone, and this call is supported only for
backward compatibility. Use nc_create() instead.

**Call shape [`nc__create_mp`](../document.lm2#L64433):**

```lm2
document\netcdf\netcdf\nc__create_mp(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L553) · [netcdf.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1963) · [netcdf.h:1973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1973)


<a id="method-capi_6c066dc0d275b99a"></a>
## `nc__enddef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `h_minfree` | `size_t` | Sets the pad at the end of the "header" section. |
| `v_align` | `size_t` | Controls the alignment of the beginning of the data section for fixed size variables. |
| `v_minfree` | `size_t` | Sets the pad at the end of the data section for fixed size variables. |
| `r_align` | `size_t` | Controls the alignment of the beginning of the data section for variables which have an unlimited dimension (record variables). |

```c
EXTERNL int nc__enddef ( int ncid , size_t h_minfree , size_t v_align , size_t v_minfree , size_t r_align )
```

Is this ever used? Convert to parameter form

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid ncid passed.

**Upstream example:**

```c
    nc_enddef(ncid);
```

Example included in the pinned source documentation; not executed here.

**Upstream example:**

```c
    nc__enddef(ncid, 0, 4, 0, 4);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc__enddef`](../document.lm2#L71207):**

```lm2
document\netcdf\netcdf\nc__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1066) · [netcdf.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1051) · [netcdf.h:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1053)


<a id="method-capi_99ad0d15b4ed6f15"></a>
## `nc__open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | File name for netCDF dataset to be opened. When DAP support is enabled, then the path may be an OPeNDAP URL rather than a file path. |
| `mode` | `int` | The open mode flag may include NC_WRITE (for read/write access) and NC_SHARE as in nc_open(). |
| `chunksizehintp` | `@size_t` | A size hint for the classic library. Only applies to classic files. See below for more information. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored.  <h1>The chunksizehintp Parameter</h1>  The argument referenced by bufrsizehintp controls a space versus time tradeoff, memory allocated in the netcdf library versus number of system calls.  Because of internal requirements, the value may not be set to exactly the value requested. The actual value chosen is returned by reference.  Using a NULL pointer or having the pointer point to the value NC_SIZEHINT_DEFAULT causes the library to choose a default. How the system chooses the default depends on the system. On many systems, the "preferred I/O block size" is available from the stat() system call, struct stat member st_blksize. If this is available it is used. Lacking that, twice the system pagesize is used.  Lacking a call to discover the system pagesize, we just set default bufrsize to 8192.  The bufrsize is a property of a given open netcdf descriptor ncid, it is not a persistent property of the netcdf dataset. |

```c
EXTERNL int nc__open ( const char * path , int mode , size_t * chunksizehintp , int * ncidp )
```

**Result:** ::NC_NOERR No error.

::NC_ENOMEM Out of memory.

::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)

::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
files only.)

**Call shape [`nc__open`](../document.lm2#L64383):**

```lm2
document\netcdf\netcdf\nc__open(input_path input_mode input_chunksizehintp input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L699) · [netcdf.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L656)


<a id="method-capi_362da34bf8e407c2"></a>
## `nc__open_mp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The file name of the new netCDF dataset. |
| `mode` | `int` | Open mode. |
| `basepe` | `int` | Deprecated parameter from the Cray days. |
| `chunksizehintp` | `@size_t` | A pointer to the chunk size hint. This only applies to classic files. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc__open_mp ( const char * path , int mode , int basepe , size_t * chunksizehintp , int * ncidp )
```

Open a netCDF file with extra parameters for Cray.

**Result:** ::NC_NOERR

deprecated: This function was used in the old days with the Cray at
NCAR. The Cray is long gone, and this call is supported only for
backward compatibility. Use nc_open() instead.

**Call shape [`nc__open_mp`](../document.lm2#L64182):**

```lm2
document\netcdf\netcdf\nc__open_mp(input_path input_mode input_basepe input_chunksizehintp input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L885) · [netcdf.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1977)


<a id="method-capi_ec7e4b862b136104"></a>
## `nc_abort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |

```c
EXTERNL int nc_abort ( int ncid )
```

**Result:** ::NC_NOERR No error.

<h1>Example</h1>

Here is an example using nc_abort to back out of redefinitions of a
dataset named foo.nc:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int ncid, status, latid;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_redef(ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_def_dim(ncid, "lat", 18L, &latid);
    if (status != NC_NOERR) {
    handle_error(status);
    status = nc_abort(ncid);
    if (status != NC_NOERR) handle_error(status);
    }
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_abort`](../document.lm2#L63735):**

```lm2
document\netcdf\netcdf\nc_abort(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1233) · [netcdf.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1063)


<a id="method-capi_3f0e83a88e0a1a8b"></a>
## `nc_advise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cdf_routine_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `err` | `int` | error code |
| `fmt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | pointer to a char array containing string format |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
EXTERNL void nc_advise ( const char * cdf_routine_name , int err , const char * fmt , ... )
```

**Native result:** `void`.

**Call form `nc_advise`:** variadic arguments require a finite typed specialization

Source: [netcdf.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2032) · [dv2i.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L461) · [dv2i.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L462)


<a id="method-capi_f1bbc81e42c605ea"></a>
## `nc_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |

```c
EXTERNL int nc_close ( int ncid )
```

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid id passed.

::NC_EBADGRPID ncid did not contain the root group id of this
file. (NetCDF-4 only).

<h1>Example</h1>

Here is an example using nc_close to finish the definitions of a new
netCDF dataset named foo.nc and release its netCDF ID:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...   create dimensions, variables, attributes

    status = nc_close(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_close`](../document.lm2#L63743):**

```lm2
document\netcdf\netcdf\nc_close(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1289) · [netcdf.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1066)


<a id="method-capi_d08bc35e06f48d4e"></a>
## `nc_close_memio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `info` | `@c.NC_memio` | a pointer to an NC_memio object into which the final valid memory size and memory will be returned. |

```c
EXTERNL int nc_close_memio ( int ncid , NC_memio * info )
```

Close memory file and return the final memory state

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid id passed.

::NC_ENOMEM Out of memory.

::NC_EDISKLESS if the file was not created as an inmemory file.

::NC_EBADGRPID ncid did not contain the root group id of this
file. (NetCDF-4 only).

<h1>Example</h1>

Here is an example using nc_close_mem to finish the definitions of a new
netCDF dataset named foo.nc, return the final memory,
and release its netCDF ID:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    NC_memio finalmem;
    size_t initialsize = 65000;
    ...
    status = nc_create_mem("foo.nc", NC_NOCLOBBER, initialsize, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...   create dimensions, variables, attributes
    status = nc_close_memio(ncid,&finalmem);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_close_memio`](../document.lm2#L70637):**

```lm2
document\netcdf\netcdf\nc_close_memio(input_ncid input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1346) · [netcdf_mem.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L43) · [netcdf_mem.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L44)


<a id="method-capi_432dc4b2bdbb89f9"></a>
## `nc_copy_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid_in` | `int` | File ID to copy from. |
| `varid_in` | `int` | Variable ID to copy from. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Name of attribute to copy. |
| `ncid_out` | `int` | File ID to copy to. |
| `varid_out` | `int` | Variable ID to copy to. |

```c
EXTERNL int nc_copy_att ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )
```

Copy an attribute from one open file to another.

Special programming challenge: this function must work even if one
of the other of the files is a netcdf version 1.0 file (i.e. not
HDF5). So only use top level netcdf api functions.

From the netcdf-3 docs: The output netCDF dataset should be in
define mode if the attribute to be copied does not already exist
for the target variable, or if it would cause an existing target
attribute to grow.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_copy_att`](../document.lm2#L66588):**

```lm2
document\netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcopy.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L565) · [netcdf.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1135)


<a id="method-capi_478c57de784adbac"></a>
## `nc_copy_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | root id |
| `xtypeid` | `c.nc_type` | type id |
| `memory` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | ptr to top-level memory to copy |
| `count` | `size_t` | number of instances of the type in memory block |
| `copy` | `@` | top-level space into which to copy the instance |

```c
EXTERNL int nc_copy_data ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * copy )
```

Copy vector of arbitrary type instances. This recursively walks the top-level instances to copy any nested data such as vlen or strings or such.

Assumes it is passed a pointer to count instances of xtype.
WARNING: nc_copy_data does not copy the top-level memory, but
assumes a block of proper size was passed in.  However
nc_copy_data_all does allocate top-level memory copy.

Should work for any netcdf format.

**Result:** error code

**Call shape [`nc_copy_data`](../document.lm2#L65329):**

```lm2
document\netcdf\netcdf\nc_copy_data(input_ncid input_xtypeid input_memory input_count input_copy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dinstance.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L157) · [netcdf.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1883) · [netcdf.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1896)


<a id="method-capi_80febe0712c8e96a"></a>
## `nc_copy_data_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | root id |
| `xtypeid` | `c.nc_type` | type id |
| `memory` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | ptr to top-level memory to copy |
| `count` | `size_t` | number of instances of the type in memory block |
| `copyp` | `@@` | pointer into which the allocated top-level space is stored. |

```c
EXTERNL int nc_copy_data_all ( int ncid , nc_type xtypeid , const void * memory , size_t count , void * * copyp )
```

**Result:** error code

**Call shape [`nc_copy_data_all`](../document.lm2#L65348):**

```lm2
document\netcdf\netcdf\nc_copy_data_all(input_ncid input_xtypeid input_memory input_count input_copyp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dinstance.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L211) · [netcdf.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1897)


<a id="method-capi_d82a0b4864b355a5"></a>
## `nc_copy_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid_in` | `int` | File ID to copy from. |
| `varid` | `int` | Variable ID to copy. |
| `ncid_out` | `int` | File ID to copy to. |

```c
EXTERNL int nc_copy_var ( int ncid_in , int varid , int ncid_out )
```

This will copy a variable that is an array of primitive type and its attributes from one file to another, assuming dimensions in the output file are already defined and have same dimension IDs and length. However it doesn't work for copying netCDF-4 variables of type string or a user-defined type.

This function works even if the files are different formats,
(for example, one netcdf classic, the other netcdf-4).

If you're copying into a classic-model file, from a netcdf-4 file,
you must be copying a variable of one of the six classic-model
types, and similarly for the attributes.

For large netCDF-3 files, this can be a very inefficient way to
copy data from one file to another, because adding a new variable
to the target file may require more space in the header and thus
result in moving data for other variables in the target file. This
is not a problem for netCDF-4 files, which support efficient
addition of variables without moving data for other variables.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_copy_var`](../document.lm2#L63833):**

```lm2
document\netcdf\netcdf\nc_copy_var(input_ncid_in input_varid input_ncid_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcopy.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L253) · [netcdf.h:1271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1271)


<a id="method-capi_1e904b975530482c"></a>
## `nc_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The file name of the new netCDF dataset. |
| `cmode` | `int` | The creation mode flag. The following flags are available: NC_CLOBBER (overwrite existing file), NC_NOCLOBBER (do not overwrite existing file), NC_SHARE (limit write caching - netcdf classic files only), NC_64BIT_OFFSET (create 64-bit offset file), NC_64BIT_DATA (alias NC_CDF5) (create CDF-5 file), NC_NETCDF4 (create netCDF-4/HDF5 file), NC_CLASSIC_MODEL (enforce netCDF classic mode on netCDF-4/HDF5 files), NC_DISKLESS (store data in memory), and NC_PERSIST (force the NC_DISKLESS data from memory to a file), NC_MMAP (use MMAP for NC_DISKLESS instead of NC_INMEMORY -- deprecated). See discussion below. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored.  <h2>The cmode Flag</h2>  The cmode flag is used to control the type of file created, and some aspects of how it may be used.  Setting NC_NOCLOBBER means you do not want to clobber (overwrite) an existing dataset; an error (NC_EEXIST) is returned if the specified dataset already exists.  The NC_SHARE flag is appropriate when one process may be writing the dataset and one or more other processes reading the dataset concurrently; it means that dataset accesses are not buffered and caching is limited. Since the buffering scheme is optimized for sequential access, programs that do not access data sequentially may see some performance improvement by setting the NC_SHARE flag. This flag is ignored for netCDF-4 files.  Setting NC_64BIT_OFFSET causes netCDF to create a 64-bit offset format file, instead of a netCDF classic format file. The 64-bit offset format imposes far fewer restrictions on very large (i.e. over 2 GB) data files. See Large File Support.  Setting NC_64BIT_DATA (alias NC_CDF5) causes netCDF to create a CDF-5 file format that supports large files (i.e. over 2GB) and large variables (over 2B array elements.). See Large File Support.  A zero value (defined for convenience as NC_CLOBBER) specifies the default behavior: overwrite any existing dataset with the same file name and buffer and cache accesses for efficiency. The dataset will be in netCDF classic format. See NetCDF Classic Format Limitations.  Setting NC_NETCDF4 causes netCDF to create a HDF5/NetCDF-4 file.  Setting NC_CLASSIC_MODEL causes netCDF to enforce the classic data model in this file. (This only has effect for netCDF-4/HDF5 files, as CDF-1, 2 and 5 files always use the classic model.) When used with NC_NETCDF4, this flag ensures that the resulting netCDF-4/HDF5 file may never contain any new constructs from the enhanced data model. That is, it cannot contain groups, user defined types, multiple unlimited dimensions, or new atomic types. The advantage of this restriction is that such files are guaranteed to work with existing netCDF software.  Setting NC_DISKLESS causes netCDF to create the file only in memory and to optionally write the final contents to the correspondingly named disk file. This allows for the use of files that have no long term purpose. Operating on an existing file in memory may also be faster. The decision on whether or not to "persist" the memory contents to a disk file is described in detail in the file docs/inmemory.md, which is definitive.  By default, closing a diskless fill will cause it's contents to be lost.  If NC_DISKLESS is going to be used for creating a large classic file, it behooves one to use nc__create and specify an appropriately large value of the initialsz parameter to avoid to many extensions to the in-memory space for the file.  This flag applies to files in classic format and to file in extended format (netcdf-4).  Note that nc_create(path,cmode,ncidp) is equivalent to the invocation of nc__create(path,cmode,NC_SIZEHINT_DEFAULT,NULL,ncidp). |

```c
EXTERNL int nc_create ( const char * path , int cmode , int * ncidp )
```

**Result:** ::NC_NOERR No error.
::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to create files.
::NC_ENOMEM System out of memory.
::NC_ENFILE Too many files open.
::NC_EHDFERR HDF5 error (netCDF-4 files only).
::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
HDF5 file. (netCDF-4 files only).
::NC_EDISKLESS if there was an error in creating the
in-memory file.

note: When creating a netCDF-4 file HDF5 error reporting is turned
off, if it is on. This doesn't stop the HDF5 error stack from
recording the errors, it simply stops their display to the user
through stderr.

<h1>Examples</h1>

In this example we create a netCDF dataset named foo.nc; we want the
dataset to be created in the current directory only if a dataset with
that name does not already exist:

In this example we create a netCDF dataset named foo_large.nc. It will
be in the 64-bit offset format.

In this example we create a netCDF dataset named foo_HDF5.nc. It will
be in the HDF5 format.

In this example we create a netCDF dataset named
foo_HDF5_classic.nc. It will be in the HDF5 format, but will not allow
the use of any netCDF-4 advanced features. That is, it will conform to
the classic netCDF-3 data model.

In this example we create an in-memory netCDF classic dataset named
diskless.nc whose content will be lost when nc_close() is called.

In this example we create a in-memory netCDF classic dataset named
diskless.nc and specify that it should be made persistent
in a file named diskless.nc when nc_close() is called.

A variant of nc_create(), nc__create() (note the double underscore) allows
users to specify two tuning parameters for the file that it is
creating.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
     int status = NC_NOERR;
     int ncid;
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
     int status = NC_NOERR;
     int ncid;
     ...
     status = nc_create("foo_large.nc", NC_NOCLOBBER|NC_64BIT_OFFSET, &ncid);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_create`](../document.lm2#L64306):**

```lm2
document\netcdf\netcdf\nc_create(input_path input_cmode input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L234) · [netcdf.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L653)


<a id="method-capi_8a6d7bbdb15dd32f"></a>
## `nc_create_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Must be non-null, but otherwise only used to set the dataset name. |
| `mode` | `int` | the mode flags; Note that this procedure uses a limited set of flags because it forcibly sets NC_INMEMORY. |
| `initialsize` | `size_t` | (advisory) size to allocate for the created file |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc_create_mem ( const char * path , int mode , size_t initialsize , int * ncidp )
```

**Result:** ::NC_NOERR No error.

::NC_ENOMEM Out of memory.

::NC_EDISKLESS diskless io is not enabled for fails.

::NC_EINVAL, etc. other errors also returned by nc_open.

<h1>Examples</h1>

In this example we use nc_create_mem() to create a classic netCDF dataset
named foo.nc. The initial size is set to 4096.

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    int mode = 0;
    size_t initialsize = 4096;
    ...
    status = nc_create_mem("foo.nc", mode, initialsize, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_create_mem`](../document.lm2#L64512):**

```lm2
document\netcdf\netcdf\nc_create_mem(input_path input_mode input_initialsize input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L507) · [netcdf_mem.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L36)


<a id="method-capi_1308e124b309749a"></a>
## `nc_create_par`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The file name of the new netCDF dataset. |
| `cmode` | `int` | The creation mode flag. The following flags are available: NC_CLOBBER (overwrite existing file), NC_NOCLOBBER (do not overwrite existing file), NC_NETCDF4 (create netCDF-4/HDF5 file), NC_CLASSIC_MODEL (enforce netCDF classic mode on netCDF-4/HDF5 files), NC_64BIT_OFFSET (create CDF-2 file), NC_64BIT_DATA (create CDF-5 file). |
| `comm` | `c.MPI_Comm` | the MPI communicator specifying the processes participating the parallel I/O to this file. |
| `info` | `c.MPI_Info` | MPI info object containing I/O hints or MPI_INFO_NULL. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc_create_par ( const char * path , int cmode , MPI_Comm comm , MPI_Info info , int * ncidp )
```

Create a file and enable parallel I/O.

Create a netCDF file for parallel I/O.

This function creates a new netCDF file for parallel I/O access.

Parallel I/O access is only available in library build which support
parallel I/O. To support parallel I/O, netCDF must be built with
netCDF-4 enabled (configure options --enable-netcdf-4 and --enable-parallel4)
and with a HDF5 library that supports parallel I/O, or with support for the
PnetCDF library via the --enable-pnetcdf option.
This function is collective, i.e. must be called by all MPI processes defined
in the MPI communicator, argument comm. In addition,
values of arguments of this function must be the same among all MPI processes.

See nc_create() for a fuller discussion of file creation.

nc_create_par_example Example

In this example from nc_test4/tst_parallel.c, a file is created for
parallel I/O.

**Result:** ::NC_NOERR No error.
::NC_ENOPAR Library was not built with parallel I/O features.
::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
::NC_ENOTBUILT Library was not built with NETCDF4 or PnetCDF.
::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
::NC_EINVAL Invalid input parameters.
::NC_ENOMEM System out of memory.
::NC_EHDFERR HDF5 error (netCDF-4 files only).
::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
HDF5 file. (netCDF-4 files only).

note: When opening a netCDF-4 file HDF5 error reporting is turned off,
if it is on. This doesn't stop the HDF5 error stack from recording the
errors, it simply stops their display to the user through stderr.

**Upstream example:**

```c
    int mpi_size, mpi_rank;
    MPI_Comm comm = MPI_COMM_WORLD;
    MPI_Info info = MPI_INFO_NULL;
    int ncid, v1id, dimids[NDIMS];
    char file_name[NC_MAX_NAME + 1];

    MPI_Init(&argc,&argv);
    MPI_Comm_size(MPI_COMM_WORLD, &mpi_size);
    MPI_Comm_rank(MPI_COMM_WORLD, &mpi_rank);

    snprintf(file_name, sizeof(file_name), "%s/%s", TEMP_LARGE, FILE);
    if ((res = nc_create_par(file_name, NC_NETCDF4, comm, info, &ncid))) ERR;

    if (nc_def_dim(ncid, "d1", DIMSIZE, dimids)) ERR;
    if (nc_def_dim(ncid, "d2", DIMSIZE, &dimids[1])) ERR;
    if (nc_def_dim(ncid, "d3", NUM_SLABS, &dimids[2])) ERR;

    if ((res = nc_def_var(ncid, "v1", NC_INT, NDIMS, dimids, &v1id))) ERR;

        ... use collective I/O
    err = nc_var_par_access(ncid, v1id, NC_COLLECTIVE); ERR

    if ((res = nc_enddef(ncid))) ERR;

    ...

    if ((res = nc_close(ncid))) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_create_par`](../document.lm2#L64136):**

```lm2
document\netcdf\netcdf\nc_create_par(input_path input_cmode input_comm input_info input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dparallel.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L14) · [netcdf_par.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L34) · [netcdf_par.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L36)


<a id="method-capi_3b49cefdf0a58c00"></a>
## `nc_create_par_fortran`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The file name of the new netCDF dataset. |
| `cmode` | `int` | The creation mode flag. The following flags are available: NC_CLOBBER (overwrite existing file), NC_NOCLOBBER (do not overwrite existing file), NC_NETCDF4 (create netCDF-4/HDF5 file), NC_CLASSIC_MODEL (enforce netCDF classic mode on netCDF-4/HDF5 files), NC_64BIT_OFFSET (create CDF-2 file) NC_64BIT_DATA (create CDF-5 file) |
| `comm` | `int` | the MPI communicator specifying the processes participating the parallel I/O to this file. |
| `info` | `int` | MPI info object containing I/O hints or MPI_INFO_NULL. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc_create_par_fortran ( const char * path , int cmode , int comm , int info , int * ncidp )
```

Create a netCDF file for parallel access from the Fortran API.

This function calls nc_create_par() after converting the MPI comm and
info from Fortran to C, if necessary.

**Result:** ::NC_NOERR No error.
::NC_ENOPAR Library was not built with parallel I/O features.
::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
::NC_EINVAL Invalid input parameters.
::NC_ENOMEM System out of memory.
::NC_ENOTNC Binary format could not be determined.
::NC_EHDFERR HDF5 error (netCDF-4 files only).
::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
HDF5 file. (netCDF-4 files only).

**Call shape [`nc_create_par_fortran`](../document.lm2#L64209):**

```lm2
document\netcdf\netcdf\nc_create_par_fortran(input_path input_cmode input_comm input_info input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dparallel.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L399) · [netcdf_par.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L50)


<a id="method-capi_fb1b34b00856f485"></a>
## `nc_def_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `size` | `size_t` | The size, in bytes, of the compound type. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of the created type. |
| `typeidp` | `@c.nc_type` | The type ID of the new type is copied here. |

```c
EXTERNL int nc_def_compound ( int ncid , size_t size , const char * name , nc_type * typeidp )
```

Create a compound type.

nc_def_compound_example Example

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
::NC_ENOTNC4 This file was created with the strict netcdf-3 flag, therefore netcdf-4 operations are not allowed. (see nc_open).
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Upstream example:**

```c
struct s1
{
int i1;
int i2;
};
struct s1 data[DIM_LEN], data_in[DIM_LEN];

if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
if (nc_def_compound(ncid, sizeof(struct s1), SVC_REC, &typeid)) ERR;
if (nc_insert_compound(ncid, typeid, BATTLES_WITH_KLINGONS,
HOFFSET(struct s1, i1), NC_INT)) ERR;
if (nc_insert_compound(ncid, typeid, DATES_WITH_ALIENS,
HOFFSET(struct s1, i2), NC_INT)) ERR;
if (nc_def_dim(ncid, STARDATE, DIM_LEN, &dimid)) ERR;
if (nc_def_var(ncid, SERVICE_RECORD, typeid, 1, dimids, &varid)) ERR;
if (nc_put_var(ncid, varid, data)) ERR;
if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_compound`](../document.lm2#L71155):**

```lm2
document\netcdf\netcdf\nc_def_compound(input_ncid input_size input_name input_typeidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L14) · [netcdf.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L730) · [netcdf.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L732)


<a id="method-capi_8e5e7d16ab9e1475"></a>
## `nc_def_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Name of the dimension to be created. |
| `len` | `size_t` | Length of the dimension to be created. Use NC_UNLIMITED for unlimited dimensions. |
| `idp` | `@int` | Pointer where dimension ID will be stored. |

```c
EXTERNL int nc_def_dim ( int ncid , const char * name , size_t len , int * idp )
```

Begin _dim

Define a new dimension. The function nc_def_dim() adds a new
dimension to an open netCDF dataset in define mode. It returns (as an
argument) a dimension ID, given the netCDF ID, the dimension name, and
the dimension length. At most one unlimited length dimension, called
the record dimension, may be defined for each classic or 64-bit offset
netCDF dataset. NetCDF-4 datasets may have multiple unlimited
dimensions.

nc_def_dim_example Example

Here is an example using nc_def_dim() to create a dimension named lat of
length 18 and a unlimited dimension named rec in a new netCDF dataset
named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Not a valid ID.
::NC_EMAXNAME Name is too long.
::NC_EBADNAME Name breaks netCDF name rules.
::NC_EINVAL Invalid input.
::NC_ENOTINDEFINE Not in define mode.
::NC_EDIMSIZE Invalid dimension size.
::NC_EUNLIMIT NC_UNLIMITED size already in use
::NC_EMAXDIMS NC_MAX_DIMS exceeded [not enforced after 4.5.0]
::NC_ENAMEINUSE String match to name in use
::NC_ENOMEM Memory allocation (malloc) failure
::NC_EPERM Write to read only

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   ...
   status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_def_dim(ncid, "lat", 18L, &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "rec", NC_UNLIMITED, &recid);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_dim`](../document.lm2#L65037):**

```lm2
document\netcdf\netcdf\nc_def_dim(input_ncid input_name input_len input_idp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L67) · [netcdf.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1095) · [netcdf.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1098)


<a id="method-capi_7fb5e3d705f4c8e8"></a>
## `nc_def_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `base_typeid` | `c.nc_type` | The base integer type for this enum. Must be one of: ::NC_BYTE, ::NC_UBYTE, ::NC_SHORT, ::NC_USHORT, ::NC_INT, ::NC_UINT, ::NC_INT64, ::NC_UINT64. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of new type. |
| `typeidp` | `@c.nc_type` | A pointer to an nc_type. The typeid of the new type will be placed there. |

```c
EXTERNL int nc_def_enum ( int ncid , nc_type base_typeid , const char * name , nc_type * typeidp )
```

Create an enum type. Provide a base type and a name. At the moment only ints are accepted as base types.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_def_enum`](../document.lm2#L65142):**

```lm2
document\netcdf\netcdf\nc_def_enum(input_ncid input_base_typeid input_name input_typeidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [denum.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L13) · [netcdf.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L854) · [netcdf.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L857)


<a id="method-capi_b7baa4439793bca6"></a>
## `nc_def_grp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent_ncid` | `int` | [in] The ncid of the parent for the group. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Name of the new group. |
| `new_ncid` | `@int` | [out] Pointer to memory to hold the new ncid. |

```c
EXTERNL int nc_def_grp ( int parent_ncid , const char * name , int * new_ncid )
```

Create a group. its ncid is returned in the new_ncid pointer.

nc_def_grp_example Example

Here is an example using nc_def_grp() to create a new group and
define a variable in it.

**Result:** ::NC_NOERR No error.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ENOTINDEFINE Not in define mode.
::NC_ESTRICTNC3 Not permissible in nc4 classic mode.
::NC_EPERM Write to read only.
::NC_ENOMEM Memory allocation (malloc) failure.
::NC_ENAMEINUSE String match to name in use.

**Upstream example:**

```c
  #include <netcdf.h>
  ...
  int ncid, grpid, varid, dimid;

  if (nc_create("foo.nc", NC_NETCDF4, &ncid)) ERR;

  if (nc_def_grp(ncid, "my_group", &grpid)) ERR;

  if (nc_def_dim(grpid, "x", 10, &dimid)) ERR;
  if (nc_def_var(grpid, "data", NC_INT, 1, &dimid, &varid)) ERR;

  if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_grp`](../document.lm2#L65004):**

```lm2
document\netcdf\netcdf\nc_def_grp(input_parent_ncid input_name input_new_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L253) · [netcdf.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L720) · [netcdf.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L722)


<a id="method-capi_69e2a39e28bf605e"></a>
## `nc_def_opaque`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `size` | `size_t` | The size of each opaque object in bytes. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of the new type. |
| `xtypep` | `@c.nc_type` | Pointer where the new typeid for this type is returned. |

```c
EXTERNL int nc_def_opaque ( int ncid , size_t size , const char * name , nc_type * xtypep )
```

Create an opaque type. Provide a size and a name.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_def_opaque`](../document.lm2#L71175):**

```lm2
document\netcdf\netcdf\nc_def_opaque(input_ncid input_size input_name input_xtypep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dopaque.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L13) · [netcdf.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L888) · [netcdf.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L890)


<a id="method-capi_4419b7bcba0a89ef"></a>
## `nc_def_user_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode_flag` | `int` | NC_UDF0 or NC_UDF1 |
| `dispatch_table` | `@c.NC_Dispatch` | Pointer to dispatch table to use for this user format. |
| `magic_number` | `@char` | Magic number used to identify file. Ignored if NULL. |

```c
EXTERNL int nc_def_user_format ( int mode_flag , NC_Dispatch * dispatch_table , char * magic_number )
```

Add handling of user-defined format.

User-defined formats allow users to write a library which can read
their own proprietary format as if it were netCDF. This allows
existing netCDF codes to work on non-netCDF data formats.

User-defined formats work by specifying a netCDF dispatch
table. The dispatch table is a struct of (mostly) C function
pointers. It contains pointers to the key functions of the netCDF
API. Once these functions are provided, and the dispatch table is
specified, the netcdf-c library can read any format.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid input.

note: Unlike the public netCDF API, the dispatch table may not be
backward compatible between netCDF releases. Instead, it contains a
dispatch version number. If this number is not correct (i.e. does
not match the current dispatch table version), then ::NC_EINVAL
will be returned.

**Call shape [`nc_def_user_format`](../document.lm2#L70619):**

```lm2
document\netcdf\netcdf\nc_def_user_format(input_mode_flag input_dispatch_table input_magic_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L136) · [netcdf.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L627)


<a id="method-capi_d37cf70c99e74823"></a>
## `nc_def_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Variable `object_name`. |
| `xtype` | `c.nc_type` | (Data type)[https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type] of the variable. |
| `ndims` | `int` | Number of dimensions for the variable. For example, 2 specifies a matrix, 1 specifies a vector, and 0 means the variable is a scalar with no dimensions. Must not be negative or greater than the predefined constant ::NC_MAX_VAR_DIMS. In netCDF-4/HDF5 files, may not exceed the HDF5 maximum number of dimensions (32). |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Vector of ndims dimension IDs corresponding to the variable dimensions. For classic model netCDF files, if the ID of the unlimited dimension is included, it must be first. This argument is ignored if ndims is 0. For expanded model netCDF4/HDF5 files, there may be any number of unlimited dimensions, and they may be used in any element of the dimids array. |
| `varidp` | `@int` | Pointer to location for the returned variable ID. |

```c
EXTERNL int nc_def_var ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp , int * varidp )
```

Begin _var

Define a new variable.

This function adds a new variable to an open netCDF dataset or group.
It returns (as an argument) a variable ID, given the netCDF ID,
the variable name, the variable type, the number of dimensions, and a
list of the dimension IDs.

nc_def_var_example Example

Here is an example using nc_def_var to create a variable named rh of
type double with three dimensions, time, lat, and lon in a new netCDF
dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTINDEFINE Not in define mode.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3 netcdf-4 file.
::NC_EMAXVARS NC_MAX_VARS exceeded [Not enforced after 4.5.0]
::NC_EBADTYPE Bad type.
::NC_EINVAL Invalid input.
::NC_ENAMEINUSE Name already in use.
::NC_EPERM Attempt to create object in read-only file.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int  status;
   int  ncid;
   int  lat_dim, lon_dim, time_dim;
   int  rh_id;
   int  rh_dimids[3];
   ...
   status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...

   status = nc_def_dim(ncid, "lat", 5L, &lat_dim);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "lon", 10L, &lon_dim);
   if (status != NC_NOERR) handle_error(status);
   status = nc_def_dim(ncid, "time", NC_UNLIMITED, &time_dim);
   if (status != NC_NOERR) handle_error(status);
   ...

   rh_dimids[0] = time_dim;
   rh_dimids[1] = lat_dim;
   rh_dimids[2] = lon_dim;
   status = nc_def_var (ncid, "rh", NC_DOUBLE, 3, rh_dimids, &rh_id);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_var`](../document.lm2#L64770):**

```lm2
document\netcdf\netcdf\nc_def_var(input_ncid input_name input_xtype input_ndims input_dimidsp input_varidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L141) · [netcdf.h:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1239) · [netcdf.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1242)


<a id="method-capi_b09f7ce46d6e96a3"></a>
## `nc_def_var_blosc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `subcompressor` | `unsigned` | The subcompressor. |
| `level` | `unsigned` | The level setting. |
| `blocksize` | `unsigned` | The block size. |
| `addshuffle` | `unsigned` | If non-zero, turn on shuffle. |

```c
EXTERNL int nc_def_var_blosc ( int ncid , int varid , unsigned subcompressor , unsigned level , unsigned blocksize , unsigned addshuffle )
```

Turn on blosc for a variable.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_def_var_blosc`](../document.lm2#L70603):**

```lm2
document\netcdf\netcdf\nc_def_var_blosc(input_ncid input_varid input_subcompressor input_level input_blocksize input_addshuffle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L374) · [netcdf_filter.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L110)


<a id="method-capi_9ead0530927b2205"></a>
## `nc_def_var_bzip2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `level` | `int` | From 1 to 9. Set the block size to 100k, 200k ... 900k when compressing. (bzip2 default level is 9). |

```c
EXTERNL int nc_def_var_bzip2 ( int ncid , int varid , int level )
```

Functions for accessing standardized filters

Turn on bzip2 compression for a variable.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_def_var_bzip2`](../document.lm2#L63901):**

```lm2
document\netcdf\netcdf\nc_def_var_bzip2(input_ncid input_varid input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L224) · [netcdf_filter.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L101) · [netcdf_filter.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L103)


<a id="method-capi_00e531642dc6ec99"></a>
## `nc_def_var_chunking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `varid` | `int` | Variable ID. |
| `storage` | `int` | If ::NC_CONTIGUOUS or ::NC_COMPACT, then contiguous or compact storage is used for this variable. Variables with one or more unlimited dimensions cannot use contiguous or compact storage. If contiguous or compact storage is turned on, the chunksizes parameter is ignored. If ::NC_CHUNKED, then chunked storage is used for this variable. Chunk sizes may be specified with the chunksizes parameter or default sizes will be used if that parameter is NULL. |
| `chunksizesp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | A pointer to an array list of chunk sizes. The array must have one chunksize for each dimension of the variable. If ::NC_CONTIGUOUS storage is set, then the chunksizes parameter is ignored. Ignored if NULL. |

```c
EXTERNL int nc_def_var_chunking ( int ncid , int varid , int storage , const size_t * chunksizesp )
```

Define chunking for a variable. This must be done after nc_def_var and before nc_enddef.

Define storage and, if chunked storage is used, chunking parameters
for a variable

The storage may be set to NC_CONTIGUOUS, NC_COMPACT, or NC_CHUNKED.

Contiguous storage means the variable is stored as one block of
data in the file. This is the default storage.

Compact storage means the variable is stored in the header record
of the file. This can have large performance benefits on HPC system
running many processors. Compact storage is only available for
variables whose data are 64 KB or less. Attempting to turn on
compact storage for a variable that is too large will result in the
::NC_EVARSIZE error.

Chunked storage means the data are stored as chunks, of
user-configurable size. Chunked storage is required for variable
with one or more unlimited dimensions, or variable which use
compression, or any other filter.

The total size of a chunk must be less than 4 GiB. That is, the
product of all chunksizes and the size of the data (or the size of
nc_vlen_t for VLEN types) must be less than 4 GiB.

This function may only be called after the variable is defined, but
before nc_enddef is called. Once the chunking parameters are set for a
variable, they cannot be changed.

nc_def_var_chunking_example Example

In this example from libsrc4/tst_vars2.c, chunksizes are set with
nc_var_def_chunking, and checked with nc_var_inq_chunking.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ID.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ELATEDEF This variable has already been the subject of
a nc_enddef call.  In netCDF-4 files nc_enddef will be called
automatically for any data read or write. Once nc_enddef has been
called after the nc_def_var call for a variable, it is impossible
to set the chunking for that variable.
::NC_ENOTINDEFINE Not in define mode.  This is returned for
netCDF classic or 64-bit offset files, or for netCDF-4 files, when
they were created with ::NC_CLASSIC_MODEL flag by nc_create().
::NC_EPERM Attempt to create object in read-only file.
::NC_EBADCHUNK Returns if the chunk size specified for a
variable is larger than the length of the dimensions associated with
variable.
::NC_EVARSIZE Compact storage attempted for variable bigger
than 64 KB.
::NC_EINVAL Attempt to set contiguous or compact storage
for var with one or more unlimited dimensions, or chunking for a
scalar var.

note: Scalar variables may have a storage of NC_CONTIGUOUS or
NC_COMPACT. Attempts to set chunking on a scalar variable will
cause ::NC_EINVAL to be returned. Only non-scalar variables can
have chunking.

**Upstream example:**

```c
   printf("**** testing chunking...");
   {
   #define NDIMS5 1
   #define DIM5_NAME "D5"
   #define VAR_NAME5 "V5"
   #define DIM5_LEN 1000

   int dimids[NDIMS5], dimids_in[NDIMS5];
   int varid;
   int ndims, nvars, natts, unlimdimid;
   nc_type xtype_in;
   char name_in[NC_MAX_NAME + 1];
   int data[DIM5_LEN], data_in[DIM5_LEN];
   size_t chunksize[NDIMS5] = {5};
   size_t chunksize_in[NDIMS5];
   int storage_in;
   int i, d;

   for (i = 0; i < DIM5_LEN; i++)
   data[i] = i;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM5_NAME, DIM5_LEN, &dimids[0])) ERR;
   if (nc_def_var(ncid, VAR_NAME5, NC_INT, NDIMS5, dimids, &varid)) ERR;
   if (nc_def_var_chunking(ncid, varid, NC_CHUNKED, chunksize)) ERR;
   if (nc_put_var_int(ncid, varid, data)) ERR;

   if (nc_inq_var_chunking(ncid, varid, &storage_in, chunksize_in)) ERR;
   for (d = 0; d < NDIMS5; d++)
   if (chunksize[d] != chunksize_in[d]) ERR;
   if (storage_in != NC_CHUNKED) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_var_chunking`](../document.lm2#L69654):**

```lm2
document\netcdf\netcdf\nc_def_var_chunking(input_ncid input_varid input_storage input_chunksizesp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L620) · [netcdf.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L987) · [netcdf.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L990)


<a id="method-capi_4c58eea15c9cc8d5"></a>
## `nc_def_var_deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `shuffle` | `int` | True to turn on the shuffle filter. The shuffle filter can assist with the compression of data by changing the byte order in the data stream. It makes no sense to use the shuffle filter without setting a deflate level. |
| `deflate` | `int` | True to turn on deflation for this variable. |
| `deflate_level` | `int` | A number between 0 (no compression) and 9 (maximum compression). |

```c
EXTERNL int nc_def_var_deflate ( int ncid , int varid , int shuffle , int deflate , int deflate_level )
```

Set compression settings for a variable. Lower is faster, higher is better. Must be called after nc_def_var and before nc_enddef.

Set the zlib compression and shuffle settings for a variable in an
netCDF/HDF5 file.

This function must be called after nc_def_var and before nc_enddef
or any functions which writes data to the file.

Deflation and shuffle are only available for HDF5 files. Attempting
to set them on non-HDF5 files will return ::NC_ENOTNC4.

Deflation and shuffle require chunked data. If this function is
called on a variable with contiguous data, then the data is changed
to chunked data, with default chunksizes. Use nc_def_var_chunking()
to tune performance with user-defined chunksizes.

If this function is called on a scalar variable, ::NC_EINVAL is
returned. Only chunked variables may use filters.

Zlib compression cannot be used with szip compression. If this
function is called on a variable which already has szip compression
turned on, ::NC_EINVAL is returned.

nc_def_var_deflate_example Example

Here is an example from /examples/C/simple_xy_nc4_wr.c using
nc_def_var_deflate to create a variable and then turn on the shuffle
filter and compression.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
not netCDF-4/HDF5.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
netcdf-4 file.
::NC_ELATEDEF Too late to change settings for this variable.
::NC_ENOTINDEFINE Not in define mode.
::NC_EPERM File is read only.
::NC_ESTRICTNC3 Attempting to create netCDF-4 type var in
classic model file
::NC_EHDFERR Error returned by HDF5 layer.
::NC_EINVAL Invalid input. Deflate can't be set unless
variable storage is NC_CHUNK.

note: Parallel I/O reads work with compressed data. Parallel I/O
writes work with compressed data in netcdf-c-4.7.4 and later
releases, using hdf5-1.10.3 and later releases. Using the zlib,
shuffle (or any other) filter requires that collective access be
used with the variable. Turning on deflate and/or shuffle for a
variable in a file opened for parallel I/O will automatically
switch the access for that variable to collective access.

note: The HDF5 manual has this to say about shuffle:

The shuffle filter de-interlaces a block of data by reordering
the bytes. All the bytes from one consistent byte position of
each data element are placed together in one block; all bytes
from a second consistent byte position of each data element are
placed together a second block; etc. For example, given three
data elements of a 4-byte datatype stored as 012301230123,
shuffling will re-order data as 000111222333. This can be a
valuable step in an effective compression algorithm because the
bytes in each byte position are often closely related to each
other and putting them together can increase the compression
ratio.

As implied above, the primary value of the shuffle filter lies
in its coordinated use with a compression filter; it does not
provide data compression when used alone. When the shuffle
filter is applied to a dataset immediately prior to the use of a
compression filter, the compression ratio achieved is often
superior to that achieved by the use of a compression filter
without the shuffle filter.

note: The shuffle and deflate flags are ambiguous.

In most cases, if the shuffle or deflate flag is zero, then it is interpreted
to mean that shuffle or deflate should not be set. However, if the variable
already has shuffle or deflate turned on, then it is unclear if a flag
value of zero means leave the state as it is, or if it means
that it should be turned off. Since currently no other filters can be
disabled, it is assumed here that a zero value means to leave the
state as it is.

**Upstream example:**

```c
   #include <netcdf.h>
   #define NDIMS 2
   #define NX 6
   #define NY 12

   int ncid, x_dimid, y_dimid, varid;
   int dimids[NDIMS];
   int shuffle, deflate, deflate_level;
   int data_out[NX][NY];
   int x, y, retval;

   shuffle = NC_SHUFFLE;
   deflate = 1;
   deflate_level = 1;
   ...
   if ((retval = nc_create(FILE_NAME, NC_NETCDF4, &ncid)))
   ERR(retval);

   if ((retval = nc_def_dim(ncid, "x", NX, &x_dimid)))
   ERR(retval);
   if ((retval = nc_def_dim(ncid, "y", NY, &y_dimid)))
   ERR(retval);

   dimids[0] = x_dimid;
   dimids[1] = y_dimid;

   if ((retval = nc_def_var(ncid, "data", NC_INT, NDIMS,
   dimids, &varid)))
   ERR(retval);

   ...

   if ((retval = nc_def_var_deflate(ncid, varid, shuffle, deflate,
   deflate_level)))
   ERR(retval);
   ...
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_var_deflate`](../document.lm2#L64008):**

```lm2
document\netcdf\netcdf\nc_def_var_deflate(input_ncid input_varid input_shuffle input_deflate input_deflate_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L326) · [netcdf.h:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L959) · [netcdf.h:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L962)


<a id="method-capi_8c239c93b87a15a8"></a>
## `nc_def_var_endian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `varid` | `int` | Variable ID. |
| `endian` | `int` | ::NC_ENDIAN_NATIVE to select the native endianness of the platform (the default), ::NC_ENDIAN_LITTLE to use little-endian, ::NC_ENDIAN_BIG to use big-endian. |

```c
EXTERNL int nc_def_var_endian ( int ncid , int varid , int endian )
```

Define the endianness of a variable.

Define endianness of a variable.

With this function the endianness (i.e. order of bytes in integers) can
be changed on a per-variable basis. By default, the endianness is the
same as the default endianness of the platform. But with
nc_def_var_endianness the endianness can be explicitly set for a
variable.

Warning: this function is only defined if the type of the variable
is an atomic integer or float type.

This function may only be called after the variable is defined, but
before nc_enddef is called.

nc_def_var_endian_example Example

In this example from libsrc4/tst_vars2.c, a variable is created, and
the endianness set to ::NC_ENDIAN_BIG.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ID.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ELATEDEF This variable has already been the subject of a
nc_enddef call. In netCDF-4 files nc_enddef will be called
automatically for any data read or write. Once nc_enddef has been
called after the nc_def_var call for a variable, it is impossible to
set the chunking for that variable.
::NC_ENOTINDEFINE Not in define mode. This is returned for
netCDF classic or 64-bit offset files, or for netCDF-4 files, when
they were created with ::NC_CLASSIC_MODEL flag by nc_create().
::NC_EPERM Attempt to create object in read-only file.

**Upstream example:**

```c
   #define NDIMS4 1
   #define DIM4_NAME "Joe"
   #define VAR_NAME4 "Ed"
   #define DIM4_LEN 10
   {
   int dimids[NDIMS4], dimids_in[NDIMS4];
   int varid;
   int ndims, nvars, natts, unlimdimid;
   nc_type xtype_in;
   char name_in[NC_MAX_NAME + 1];
   int data[DIM4_LEN], data_in[DIM4_LEN];
   int endian_in;
   int i;

   for (i = 0; i < DIM4_LEN; i++)
   data[i] = i;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM4_NAME, DIM4_LEN, &dimids[0])) ERR;
   if (dimids[0] != 0) ERR;
   if (nc_def_var(ncid, VAR_NAME4, NC_INT, NDIMS4, dimids, &varid)) ERR;
   if (nc_def_var_endian(ncid, varid, NC_ENDIAN_BIG)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_var_endian`](../document.lm2#L63867):**

```lm2
document\netcdf\netcdf\nc_def_var_endian(input_ncid input_varid input_endian)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L741) · [netcdf.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1005) · [netcdf.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1007)


<a id="method-capi_362115b1a5bbb586"></a>
## `nc_def_var_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `varid` | `int` | Variable ID. |
| `no_fill` | `int` | Set to ::NC_NOFILL to turn off fill mode for this variable. Set to ::NC_FILL (the default) to turn on fill mode for the variable. |
| `fill_value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | the fill value to be used for this variable. Must be the same type as the variable. This must point to enough free memory to hold one element of the data type of the variable. (For example, an ::NC_INT will require 4 bytes for it's fill value, which is also an ::NC_INT.) |

```c
EXTERNL int nc_def_var_fill ( int ncid , int varid , int no_fill , const void * fill_value )
```

Define fill value behavior for a variable. This must be done after nc_def_var and before nc_enddef.

Set the fill value for a variable.

nc_def_var_fill_example Example

In this example from libsrc4/tst_vars.c, a variable is defined, and
the fill mode turned off. Then nc_inq_fill() is used to check that
the setting is correct. Then some data are written to the
variable. Since the data that are written do not cover the full
extent of the variable, the missing values will just be random. If
fill value mode was turned on, the missing values would get the
fill value.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ID.
::NC_ENOTINDEFINE Not in define mode.  This is returned for
netCDF classic, 64-bit offset, or 64-bit data files, or for
netCDF-4 files, when they were created with ::NC_CLASSIC_MODEL flag by
nc_create().
::NC_EPERM Attempt to create object in read-only file.
::NC_ELATEDEF (NetCDF-4 only). Returned when user attempts
to set fill value after data are written.
::NC_EGLOBAL Attempt to set fill value on NC_GLOBAL.

Warning: Using a vlen type as the fill value may lead to a memory
leak.

note: For netCDF classic, 64-bit offset, and CDF5 formats, it is
allowed (but not good practice) to set the fill value after data
have been written to the variable. In this case, unless the
variable has been completely specified (without gaps in the data),
any existing filled values will not be recognized as fill values by
applications reading the data. Best practice is to set the fill
value after the variable has been defined, but before any data have
been written to that variable. In NetCDF-4 files, this is enforced
by the HDF5 library. For netCDF-4 files, an error is returned if
the user attempts to set the fill value after writing data to the
variable.

**Upstream example:**

```c
   #define DIM7_LEN 2
   #define DIM7_NAME "dim_7_from_Indiana"
   #define VAR7_NAME "var_7_from_Idaho"
   #define NDIMS 1
   int dimids[NDIMS];
   size_t index[NDIMS];
   int varid;
   int no_fill;
   unsigned short ushort_data = 42, ushort_data_in, fill_value_in;

   if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM7_NAME, DIM7_LEN, &dimids[0])) ERR;
   if (nc_def_var(ncid, VAR7_NAME, NC_USHORT, NDIMS, dimids,
   &varid)) ERR;
   if (nc_def_var_fill(ncid, varid, 1, NULL)) ERR;

   if (nc_inq_var_fill(ncid, varid, &no_fill, &fill_value_in)) ERR;
   if (!no_fill) ERR;

   index[0] = 1;
   if (nc_put_var1_ushort(ncid, varid, index, &ushort_data)) ERR;

   index[0] = 0;
   if (nc_get_var1_ushort(ncid, varid, index, &ushort_data_in)) ERR;

   if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_def_var_fill`](../document.lm2#L69696):**

```lm2
document\netcdf\netcdf\nc_def_var_fill(input_ncid input_varid input_no_fill input_fill_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L229) · [netcdf.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L996) · [netcdf.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L999)


<a id="method-capi_c1bf7a7826c9acf8"></a>
## `nc_def_var_filter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File and group ID. |
| `varid` | `int` | Variable ID. |
| `id` | `unsigned` | Filter ID. |
| `nparams` | `size_t` | Number of filter parameters. |
| `parms` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | Filter parameters. |

```c
EXTERNL int nc_def_var_filter ( int ncid , int varid , unsigned int id , size_t nparams , const unsigned int * parms )
```

Define a filter for a variable

Define a new variable filter
Assumes HDF5 format using unsigned ints.
Only variables with chunked storage can use filters.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Variable must be chunked.
::NC_EBADID Bad ID.

**Call shape [`nc_def_var_filter`](../document.lm2#L70581):**

```lm2
document\netcdf\netcdf\nc_def_var_filter(input_ncid input_varid input_id input_nparams input_parms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L108) · [netcdf.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1013) · [netcdf.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1015)


<a id="method-capi_e621a9a185d11660"></a>
## `nc_def_var_fletcher32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `fletcher32` | `int` | True to turn on Fletcher32 checksums for this variable. |

```c
EXTERNL int nc_def_var_fletcher32 ( int ncid , int varid , int fletcher32 )
```

Set fletcher32 checksum for a var. This must be done after nc_def_var and before nc_enddef.

Set checksum for a var.

This function must be called after nc_def_var and before nc_enddef
or any functions which writes data to the file.

Checksums require chunked data. If this function is called on a
variable with contiguous data, then the data is changed to chunked
data, with default chunksizes. Use nc_def_var_chunking() to tune
performance with user-defined chunksizes.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
not netCDF-4/HDF5.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
netcdf-4 file.
::NC_ELATEDEF Too late to change settings for this variable.
::NC_EINVAL Invalid input

note: Parallel I/O reads work with fletcher32 encoded
data. Parallel I/O writes work with fletcher32 in netcdf-c-4.7.4
and later releases, using hdf5-1.10.2 and later releases. Using the
fletcher32 (or any) filter requires that collective access be used
with the variable. Turning on fletcher32 for a variable in a file
opened for parallel I/O will automatically switch the access for
that variable to collective access.

**Call shape [`nc_def_var_fletcher32`](../document.lm2#L63885):**

```lm2
document\netcdf\netcdf\nc_def_var_fletcher32(input_ncid input_varid input_fletcher32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L574) · [netcdf.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L978) · [netcdf.h:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L981)


<a id="method-capi_161b8e5f04a4fa21"></a>
## `nc_def_var_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. ::NC_GLOBAL may not be used. |
| `quantize_mode` | `int` | Quantization mode. May be ::NC_NOQUANTIZE or ::NC_QUANTIZE_BITGROOM or ::NC_QUANTIZE_GRANULARBR or ::NC_QUANTIZE_BITROUND. |
| `nsd` | `int` | Number of significant digits (either decimal or binary). May be any integer from 1 to ::NC_QUANTIZE_MAX_FLOAT_NSD (for variables of type ::NC_FLOAT) or ::NC_QUANTIZE_MAX_DOUBLE_NSD (for variables of type ::NC_DOUBLE) for mode ::NC_QUANTIZE_BITGROOM and mode ::NC_QUANTIZE_GRANULARBR. May be any integer from 1 to ::NC_QUANTIZE_MAX_FLOAT_NSB (for variables of type ::NC_FLOAT) or ::NC_QUANTIZE_MAX_DOUBLE_NSB (for variables of type ::NC_DOUBLE) for mode ::NC_QUANTIZE_BITROUND. Ignored if quantize_mode = NC_NOQUANTIZE. |

```c
EXTERNL int nc_def_var_quantize ( int ncid , int varid , int quantize_mode , int nsd )
```

Set quantization settings for a variable. Quantizing data improves later compression. Must be called after nc_def_var and before nc_enddef.

Turn on quantization for a variable.

The data are quantized by setting unneeded bits to zeros or ones
so that they may compress well. BitGroom sets bits alternately to 1/0,
while BitRound and Granular BitRound (GBR) round (more) bits to zeros
Quantization is lossy (data are irretrievably altered), and it
improves the compression ratio provided by a subsequent lossless
compression filter. Quantization alone will not reduce the data size.
Lossless compression like zlib must also be used (see nc_def_var_deflate()).

Producers of large datasets may find that using quantize with
compression will result in significant improvement in the final data
size.

A notable feature of all the quantization algorithms is data remain
in IEEE754 format afterwards. Therefore quantization algorithms do
nothing when data are read.

Quantization is only available for variables of type NC_FLOAT or
NC_DOUBLE. Attempts to set quantization for other variable
types return an error (NC_EINVAL).

Variables that use quantize will have added an attribute with name
NC_QUANTIZE_[ALGORITHM_NAME]_ATT_NAME, which will contain the
number of significant digits. Users should not delete or change this
attribute. This is the only record that quantize has been applied
to the data.

Quantization is not applied to values equal to the value of the
_FillValue attribute, if any. If the _FillValue attribute is not
set, then quantization is not applied to values matching the
default fill value.

Quantization may be applied to scalar variables.

When type conversion takes place during a write, then it occurs
before quantization is applied. For example, if nc_put_var_double()
is called on a variable of type NC_FLOAT, which has quantize
turned on, then the data are first converted from double to float,
then quantization is applied to the float values.

As with the deflate settings, quantize settings may only be
modified before the first call to nc_enddef(). Once nc_enddef() is
called for the file, quantize settings for any variable in the file
may not be changed.

Use of quantization is fully backwards compatible with existing
versions and packages that can read compressed netCDF data. A
variable which has been quantized is readable to older versions of
the netCDF libraries, and to netCDF-Java.

For more information about quantization and the BitGroom filter,
see `quantize`.

**Result:** ::NC_NOERR No error.
::NC_EGLOBAL Can't use ::NC_GLOBAL with this function.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
not netCDF-4/HDF5.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
netcdf-4 file.
::NC_ELATEDEF Too late to change settings for this variable.
::NC_EINVAL Invalid input.

note: Users new to quantization should start with Granular Bit
Round, which results in the best compression. The Bit Groom
algorithm is not as effective when compressing, but is faster than
Granular Bit Round. The Bit Round algorithm accepts a number of
bits to maintain, rather than a number of decimal digits, and is
provided for users who are already performing some bit-based
quantization, and wish to turn this task over to the netCDF
library.

since: 4.9.0

**Call shape [`nc_def_var_quantize`](../document.lm2#L63980):**

```lm2
document\netcdf\netcdf\nc_def_var_quantize(input_ncid input_varid input_quantize_mode input_nsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L471) · [netcdf.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L949) · [netcdf.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L953)


<a id="method-capi_40c8e1c80552f50c"></a>
## `nc_def_var_szip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `options_mask` | `int` | The options mask. Can be ::NC_SZIP_EC or ::NC_SZIP_NN. |
| `pixels_per_block` | `int` | Pixels per block. Must be even and not greater than 32, with typical values being 8, 10, 16, or 32. This parameter affects compression ratio; the more pixel values vary, the smaller this number should be to achieve better performance. If pixels_per_block is bigger than the total number of elements in a dataset chunk, ::NC_EINVAL will be returned. |

```c
EXTERNL int nc_def_var_szip ( int ncid , int varid , int options_mask , int pixels_per_block )
```

Set szip compression for a variable.

Set szip compression settings on a variable. Szip is an
implementation of the extended-Rice lossless compression algorithm;
it is reported to provide fast and effective compression. Szip is
only available to netCDF if HDF5 was built with szip support.

SZIP compression cannot be applied to variables with any
user-defined type.

If zlib compression has already be turned on for a variable, then
this function will return ::NC_EINVAL.

To learn the szip settings for a variable, use nc_inq_var_szip().

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ENOTNC4 Attempting netcdf-4 operation on file that is
not netCDF-4/HDF5.
::NC_ELATEDEF Too late to change settings for this variable.
::NC_ENOTINDEFINE Not in define mode.
::NC_EINVAL Invalid input, or zlib filter already applied
to this var.

note: The options_mask parameter may be either ::NC_SZIP_EC (entropy
coding) or ::NC_SZIP_NN (nearest neighbor):
* The entropy coding method is best suited for data that has been
processed. The EC method works best for small numbers.
* The nearest neighbor coding method preprocesses the data then the
applies EC method as above.

For more information about HDF5 and szip, see
https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetSzip
and
https://support.hdfgroup.org/doc_resource/SZIP/index.html.

since: 4.0.0

**Call shape [`nc_def_var_szip`](../document.lm2#L63936):**

```lm2
document\netcdf\netcdf\nc_def_var_szip(input_ncid input_varid input_options_mask input_pixels_per_block)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L818) · [netcdf.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L970) · [netcdf.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L971)


<a id="method-capi_eb7561ffadab822d"></a>
## `nc_def_var_zstandard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `level` | `int` | From -131072 to 22 (depends on Zstandard version). when compressing. Regular compression levels are from 1 up to 19. Use levels >= 20, labeled `--ultra`, cautiously: they require more memory. Negative compression levels that extend the range of speed vs. ratio preferences. The lower the level, the faster the speed (at the cost of compression). |

```c
EXTERNL int nc_def_var_zstandard ( int ncid , int varid , int level )
```

Note use of 'zstandard' instead of 'zstd'

Turn on Zstandard compression for a variable.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_def_var_zstandard`](../document.lm2#L63913):**

```lm2
document\netcdf\netcdf\nc_def_var_zstandard(input_ncid input_varid input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L293) · [netcdf_filter.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L106) · [netcdf_filter.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L107)


<a id="method-capi_ed142449a1d2aa02"></a>
## `nc_def_vlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of new type. |
| `base_typeid` | `c.nc_type` | The typeid of the base type of the VLEN. For example, for a VLEN of shorts, the base type is ::NC_SHORT. This can be a user defined type. |
| `xtypep` | `@c.nc_type` | A pointer to an nc_type variable. The typeid of the new VLEN type will be set here. |

```c
EXTERNL int nc_def_vlen ( int ncid , const char * name , nc_type base_typeid , nc_type * xtypep )
```

Create a variable length type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_def_vlen`](../document.lm2#L64809):**

```lm2
document\netcdf\netcdf\nc_def_vlen(input_ncid input_name input_base_typeid input_xtypep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L66) · [netcdf.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L820) · [netcdf.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L822)


<a id="method-capi_8b2d1b01827551b1"></a>
## `nc_del_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name.  <h1>Example</h1>  Here is an example using nc_del_att() to delete the variable attribute Units for a variable rh in an existing netCDF dataset named foo.nc: |

```c
EXTERNL int nc_del_att ( int ncid , int varid , const char * name )
```

Delete an attribute.

The function nc_del_att() deletes a netCDF attribute from an open
netCDF dataset. For classic netCDF formats, the dataset must be in
define mode to delete an attribute. In netCDF-4/HDF5 files,
attributes may be deleted at any time.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name.
::NC_EINVAL Name not provided.
::NC_EPERM File was opened read only.
::NC_ENOTINDEFINE File is not in define mode.
::NC_ENOTATT Attribute not found.
::NC_EATTMETA Failure at HDF5 layer.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_del_att(ncid, rh_id, "Units");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_del_att`](../document.lm2#L66527):**

```lm2
document\netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [datt.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L122) · [netcdf.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1141)


<a id="method-capi_86c302af97ea08fa"></a>
## `nc_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int nc_delete ( const char * path )
```

Delete a file.

**Native result:** `int`.

**Call shape [`nc_delete`](../document.lm2#L63584):**

```lm2
document\netcdf\netcdf\nc_delete(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1959) · [netcdf.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1961)


<a id="method-capi_5ca74d61fabe8e7b"></a>
## `nc_delete_mp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Filename to delete. |
| `basepe` | `int` | Must be 0. |

```c
EXTERNL int nc_delete_mp ( const char * path , int basepe )
```

This is an obsolete form of nc_delete(), supported for backwards compatibility.

**Result:** ::NC_NOERR No error.
::NC_EIO Couldn't delete file.
::NC_EINVAL Invaliod basepe. Must be 0.

**Call shape [`nc_delete_mp`](../document.lm2#L64084):**

```lm2
document\netcdf\netcdf\nc_delete_mp(input_path input_basepe)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nc3internal.c:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc/nc3internal.c#L1648) · [netcdf.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1981)


<a id="method-capi_b14bd5db968bd059"></a>
## `nc_enddef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create().  If you use a group id (in a netCDF-4/HDF5 file), the enddef will apply to the entire file. That means the enddef will not just end define mode in one group, but in the entire file. |

```c
EXTERNL int nc_enddef ( int ncid )
```

**Result:** ::NC_NOERR no error

::NC_EBADID Invalid ncid passed.

<h1>Example</h1>

Here is an example using nc_enddef() to finish the definitions of a new
netCDF dataset named foo.nc and put it into data mode:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...  create dimensions, variables, attributes

    status = nc_enddef(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_enddef`](../document.lm2#L63752):**

```lm2
document\netcdf\netcdf\nc_enddef(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1001) · [netcdf.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1057)


<a id="method-capi_9a4e5a4e9ba3f22d"></a>
## `nc_filter_path_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `id` | `int` | — |

```c
EXTERNL int nc_filter_path_query ( int id )
```

Filter path query/set

**Native result:** `int`.

**Call form `nc_filter_path_query`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [netcdf_filter.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L113) · [netcdf_filter.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L114)


<a id="method-capi_bcea38f8f8aa2765"></a>
## `nc_finalize`

### Arguments

No arguments.

```c
EXTERNL int nc_finalize ( void )
```

This function may be called to force the library to cleanup global memory so that memory checkers will not report errors. It is not required, however.

Finalize the netCDF library.

This function releases all internal resources and finalizes any
external libraries initialized by nc_initialize(). After calling
this function, the library may be re-initialized by calling
nc_initialize() again.

If ::NETCDF_ENABLE_ATEXIT_FINALIZE is set, this function is
registered with atexit() and called automatically at program exit.

It is safe to call this function more than once; subsequent calls
are no-ops.

**Result:** ::NC_NOERR No error.
::NC_EXXX An error occurred during finalization.

see: nc_initialize

**Call shape [`nc_finalize`](../document.lm2#L71523):**

```lm2
document\netcdf\netcdf\nc_finalize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nc_initialize.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/liblib/nc_initialize.c#L150) · [netcdf.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2161) · [netcdf.h:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2165)


<a id="method-capi_955e3e5d165f1f62"></a>
## `nc_free_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nelems` | `size_t` | The number of character arrays in the array. |
| `data` | `@@char` | The pointer to the data array. |

```c
EXTERNL int nc_free_string ( size_t nelems , char * * data )
```

When you read an array of string typed instances, the library will allocate the storage space for the strings in the array (but not the array itself). The strings must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the string instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

Free string space allocated by the library.

When you read an array string typed data the library will allocate the storage
space for the data. The allocated strings must be freed, so pass the
pointer to the array plus a count of the number of elements in the array to this function,
when you're done with the data, and it will free the allocated string memory.

WARNING: This does not free the top-level array itself, only
the strings to which it points.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_free_string`](../document.lm2#L71475):**

```lm2
document\netcdf\netcdf\nc_free_string(input_nelems input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1302) · [netcdf.h:1831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1831) · [netcdf.h:1840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1840)


<a id="method-capi_74a7071b00924fa1"></a>
## `nc_free_vlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vl` | `@c.nc_vlen_t` | pointer to the vlen object. |

```c
EXTERNL int nc_free_vlen ( nc_vlen_t * vl )
```

This function is a special case of "nc_free_vlens" where nelem == 1

**Result:** ::NC_NOERR No error.

**Call shape [`nc_free_vlen`](../document.lm2#L71662):**

```lm2
document\netcdf\netcdf\nc_free_vlen(input_vl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L51) · [netcdf.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1858) · [netcdf.h:1860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1860)


<a id="method-capi_8a7bd71771cf02ac"></a>
## `nc_free_vlens`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nelems` | `size_t` | number of elements in the array. |
| `vlens` | `c.lmx_scientific_formats_netcdf_nc_vlen_t_a1211b3e01` | pointer to the vlen object. |

```c
EXTERNL int nc_free_vlens ( size_t nelems , nc_vlen_t vlens [ ] )
```

When you read an array of VLEN typed instances, the library will allocate the storage space for the data in each VLEN in the array (but not the array itself). That VLEN data must be freed eventually, so pass the pointer to the array plus the number of elements in the array to this function when you're done with the data, and it will free the all the VLEN instances. The caller is still responsible for free'ing the array itself, if it was dynamically allocated.

WARNING: this function only works if the basetype of the vlen type
is fixed size. This means it is an atomic type except NC_STRING,
or an NC_ENUM, or and NC_OPAQUE, or an NC_COMPOUND where all
the fields of the compound type are themselves fixed size.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_free_vlens`](../document.lm2#L71437):**

```lm2
document\netcdf\netcdf\nc_free_vlens(input_nelems input_vlens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L14) · [netcdf.h:1842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1842) · [netcdf.h:1856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1856)


<a id="method-capi_0588944245a3d8da"></a>
## `nc_get_alignment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thresholdp` | `@int` | Return the current minimum size to which alignment is applied or zero. |
| `alignmentp` | `@int` | Return the current alignment value or zero. |

```c
EXTERNL int nc_get_alignment ( int * thresholdp , int * alignmentp )
```

Get the global alignment property

Provide get function to retrieve global data alignment
information.

The nc_get_alignment function return the last values set by
nc_set_alignment.  If nc_set_alignment has not been called, then
it returns the value 0 for both threshold and alignment.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid input.

**Call shape [`nc_get_alignment`](../document.lm2#L71676):**

```lm2
document\netcdf\netcdf\nc_get_alignment(input_thresholdp input_alignmentp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddispatch.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L368) · [netcdf.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L636) · [netcdf.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L638)


<a id="method-capi_ec90447970c63479"></a>
## `nc_get_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att ( int ncid , int varid , const char * name , void * ip )
```

Read an attribute of any type.

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

note: See documentation for nc_get_att_string() regarding a special
case where memory must be explicitly released.

<h1>Example</h1>

Here is an example using nc_get_att() from nc_test4/tst_vl.c
creates a VLEN attribute, then uses nc_get_att() to read it.

**Upstream example:**

```c
#define FILE_NAME "tst_vl.nc"
#define VLEN_NAME "vlen_name"
#define ATT_NAME "att_name"

      int ncid, typeid;
      nc_vlen_t data[DIM_LEN], data_in[DIM_LEN];
      ...

      if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
      if (nc_def_vlen(ncid, VLEN_NAME, NC_INT, &typeid)) ERR;
      ...
      if (nc_put_att(ncid, NC_GLOBAL, ATT_NAME, typeid, DIM_LEN, data)) ERR;
      if (nc_close(ncid)) ERR;

      ...
      if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
      if (nc_get_att(ncid, NC_GLOBAL, ATT_NAME, data_in)) ERR;
      ...
      if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_get_att`](../document.lm2#L66618):**

```lm2
document\netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L73) · [netcdf.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L848) · [netcdf.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L850)


<a id="method-capi_d0bb6a1b91793fc7"></a>
## `nc_get_att_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@double` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_double ( int ncid , int varid , const char * name , double * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_double`](../document.lm2#L66725):**

```lm2
document\netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L429) · [netcdf.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1206)


<a id="method-capi_3de94b188d5ef7d4"></a>
## `nc_get_att_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@float` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_float ( int ncid , int varid , const char * name , float * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_float`](../document.lm2#L66744):**

```lm2
document\netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L396) · [netcdf.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1199)


<a id="method-capi_f0633a4ea3210327"></a>
## `nc_get_att_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@int` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_int ( int ncid , int varid , const char * name , int * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_int`](../document.lm2#L66784):**

```lm2
document\netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L330) · [netcdf.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1185)


<a id="method-capi_ec36786a402d453f"></a>
## `nc_get_att_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@c.long` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_long ( int ncid , int varid , const char * name , long * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_long`](../document.lm2#L66646):**

```lm2
document\netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L363) · [netcdf.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1192)


<a id="method-capi_53c73747f21528fb"></a>
## `nc_get_att_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_longlong ( int ncid , int varid , const char * name , long long * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_longlong`](../document.lm2#L65871):**

```lm2
document\netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L561) · [netcdf.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1227)


<a id="method-capi_6328fb1c4aebce5b"></a>
## `nc_get_att_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_schar ( int ncid , int varid , const char * name , signed char * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_schar`](../document.lm2#L66356):**

```lm2
document\netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L231) · [netcdf.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1171)


<a id="method-capi_a99313390cdc41d8"></a>
## `nc_get_att_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@c.short` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_short ( int ncid , int varid , const char * name , short * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_short`](../document.lm2#L66687):**

```lm2
document\netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L297) · [netcdf.h:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1178)


<a id="method-capi_9956775815528f87"></a>
## `nc_get_att_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@@char` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_string ( int ncid , int varid , const char * name , char * * ip )
```

nc_get_att_string_example Example

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Upstream example:**

```c
#include <stdlib.h>
#include <stdio.h>
#include <string.h>

#include <netcdf.h>

void check(int stat) {
  if (stat != NC_NOERR) {
    printf("NetCDF error: %s\n", nc_strerror(stat));
    exit(1);
  }
}

int main(int argc, char ** argv) {
  int stat = 0;

  int ncid = 0;
  stat = nc_open("test.nc", NC_NOWRITE, &ncid); check(stat);

  int varid = 0;
  stat = nc_inq_varid(ncid, "variable", &varid); check(stat);

  size_t attlen = 0;
  stat = nc_inq_attlen(ncid, varid, "attribute", &attlen); check(stat);

  char **string_attr = (char**)malloc(attlen * sizeof(char*));
  memset(string_attr, 0, attlen * sizeof(char*));

  stat = nc_get_att_string(ncid, varid, "attribute", string_attr); check(stat);

  for (size_t k = 0; k < attlen; ++k) {
    printf("variable:attribute[%d] = %s\n", k, string_attr[k]);
  }

  stat = nc_free_string(attlen, string_attr); check(stat);

  free(string_attr);

  stat = nc_close(ncid); check(stat);

  return 0;
}
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_get_att_string`](../document.lm2#L66804):**

```lm2
document\netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L627) · [netcdf.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1157)


<a id="method-capi_8ef9a8dbf6087055"></a>
## `nc_get_att_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `@char` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_text ( int ncid , int varid , const char * name , char * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

note: The handling of NULL terminators is not specified by
netCDF. C programs can write attributes with or without NULL
terminators. It is up to the reader to know whether NULL
terminators have been used, and, if not, to add a NULL terminator
when reading text attributes.

<h1>Example</h1>

Here is an example using nc_get_att_text() to read a global
attribute named title in an existing netCDF dataset named foo.nc.

In this example we learn the length of the attribute, so that an
array may be allocated, adding 1 in case a NULL terminator is
needed. We then take the precaution of setting the last element of
the array to 0, to NULL terminate the string. If a NULL terminator
was written with this attribute, strlen(title) will show the
correct length (the number of chars before the first NULL
terminator).

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     int  t_len;
     char *title;

        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_attlen (ncid, NC_GLOBAL, "title", &t_len);
     if (status != NC_NOERR) handle_error(status);

     title = (char *) malloc(t_len + 1);
     status = nc_get_att_text(ncid, NC_GLOBAL, "title", title);
     if (status != NC_NOERR) handle_error(status);
     title[t_len] = '\0';
        ...
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_get_att_text`](../document.lm2#L66706):**

```lm2
document\netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L150) · [netcdf.h:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1150)


<a id="method-capi_e698beff0b16c2a8"></a>
## `nc_get_att_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_ubyte ( int ncid , int varid , const char * name , unsigned char * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_ubyte`](../document.lm2#L66156):**

```lm2
document\netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L462) · [netcdf.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1906)


<a id="method-capi_febe2ac4a6da117b"></a>
## `nc_get_att_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_uchar ( int ncid , int varid , const char * name , unsigned char * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_uchar`](../document.lm2#L66167):**

```lm2
document\netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L264) · [netcdf.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1164)


<a id="method-capi_8147d1a8226717e6"></a>
## `nc_get_att_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_uint ( int ncid , int varid , const char * name , unsigned int * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_uint`](../document.lm2#L66095):**

```lm2
document\netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L528) · [netcdf.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1220)


<a id="method-capi_34b7c3a634759ab0"></a>
## `nc_get_att_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_ulonglong ( int ncid , int varid , const char * name , unsigned long long * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_ulonglong`](../document.lm2#L66030):**

```lm2
document\netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L594) · [netcdf.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1234)


<a id="method-capi_70e5a6c455b0500a"></a>
## `nc_get_att_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute name. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | Pointer that will get array of attribute value(s). Use nc_inq_attlen() to learn length. |

```c
EXTERNL int nc_get_att_ushort ( int ncid , int varid , const char * name , unsigned short * ip )
```

**Result:** ::NC_NOERR for success.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name. See `object_name`.
::NC_EINVAL Invalid parameters.
::NC_ENOTATT Can't find attribute.
::NC_ECHAR Can't convert to or from NC_CHAR.
::NC_ENOMEM Out of memory.
::NC_ERANGE Data conversion went out of range.

**Call shape [`nc_get_att_ushort`](../document.lm2#L66114):**

```lm2
document\netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattget.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L495) · [netcdf.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1213)


<a id="method-capi_2a6fb5f72a644fa5"></a>
## `nc_get_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizep` | `@size_t` | Pointer that gets size in bytes to set cache. Ignored if NULL. |
| `nelemsp` | `@size_t` | Pointer that gets number of elements to hold in cache. Ignored if NULL. |
| `preemptionp` | `@float` | Pointer that gets preemption strategy (between 0 and 1). Ignored if NULL. |

```c
EXTERNL int nc_get_chunk_cache ( size_t * sizep , size_t * nelemsp , float * preemptionp )
```

Get the cache size, nelems, and preemption policy.

Get current netCDF chunk cache settings. These settings may be
changed with nc_set_chunk_cache(). This function does not get the
settings from HDF5, it simply reports the current netCDF chunk
cache settings.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_get_chunk_cache`](../document.lm2#L71420):**

```lm2
document\netcdf\netcdf\nc_get_chunk_cache(input_sizep input_nelemsp input_preemptionp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nc4cache.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L77) · [netcdf.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1034) · [netcdf.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1036)


<a id="method-capi_509d295909f9df1d"></a>
## `nc_get_meta_block_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sizep` | `@size_t` | On return, the current minimum metadata block size in bytes, or 0 if the override is disabled. |

```c
EXTERNL int nc_get_meta_block_size ( size_t * sizep )
```

Get the global minimum HDF5 metadata block size property.

Retrieve the current global minimum HDF5 metadata block size.

Returns the value most recently set by nc_set_meta_block_size. If
nc_set_meta_block_size has not been called, or was last called with size
0, sizep is set to 0 on return.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_get_meta_block_size`](../document.lm2#L71700):**

```lm2
document\netcdf\netcdf\nc_get_meta_block_size(input_sizep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddispatch.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L450) · [netcdf.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L644) · [netcdf.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L646)


<a id="method-capi_80ad593fed319566"></a>
## `nc_get_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var ( int ncid , int varid , void * ip )
```

Read entire var of any type.

**Native result:** `int`.

**Call shape [`nc_get_var`](../document.lm2#L69743):**

```lm2
document\netcdf\netcdf\nc_get_var(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L900) · [netcdf.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L902) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_a471243a43cccbbb"></a>
## `nc_get_var1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1 ( int ncid , int varid , const size_t * indexp , void * ip )
```

Read one value.

**Native result:** `int`.

**Call shape [`nc_get_var1`](../document.lm2#L67115):**

```lm2
document\netcdf\netcdf\nc_get_var1(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L909) · [netcdf.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L911) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_65b2ee01a98d8ba4"></a>
## `nc_get_var1_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@double` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_double ( int ncid , int varid , const size_t * indexp , double * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_double`](../document.lm2#L67179):**

```lm2
document\netcdf\netcdf\nc_get_var1_double(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1333) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_154cbf128e3297a4"></a>
## `nc_get_var1_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@float` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_float ( int ncid , int varid , const size_t * indexp , float * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_float`](../document.lm2#L67195):**

```lm2
document\netcdf\netcdf\nc_get_var1_float(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1327) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_af34312d994bb2e9"></a>
## `nc_get_var1_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@int` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_int ( int ncid , int varid , const size_t * indexp , int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_int`](../document.lm2#L67211):**

```lm2
document\netcdf\netcdf\nc_get_var1_int(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1315) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_50a04881e8545ff4"></a>
## `nc_get_var1_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@c.long` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_long ( int ncid , int varid , const size_t * indexp , long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_long`](../document.lm2#L67131):**

```lm2
document\netcdf\netcdf\nc_get_var1_long(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1321) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ccade67a83b0b08e"></a>
## `nc_get_var1_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_longlong ( int ncid , int varid , const size_t * indexp , long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_longlong`](../document.lm2#L69387):**

```lm2
document\netcdf\netcdf\nc_get_var1_longlong(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1356) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_820e0204f8611fad"></a>
## `nc_get_var1_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_schar ( int ncid , int varid , const size_t * indexp , signed char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_schar`](../document.lm2#L68290):**

```lm2
document\netcdf\netcdf\nc_get_var1_schar(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1300) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c5c05cab3bff13a3"></a>
## `nc_get_var1_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@c.short` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_short ( int ncid , int varid , const size_t * indexp , short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_short`](../document.lm2#L67147):**

```lm2
document\netcdf\netcdf\nc_get_var1_short(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1308) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b76023b5b5fe675d"></a>
## `nc_get_var1_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_string ( int ncid , int varid , const size_t * indexp , char * * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_string`](../document.lm2#L67227):**

```lm2
document\netcdf\netcdf\nc_get_var1_string(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1372) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f12d93e4c42a82ba"></a>
## `nc_get_var1_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_text ( int ncid , int varid , const size_t * indexp , char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_text`](../document.lm2#L67163):**

```lm2
document\netcdf\netcdf\nc_get_var1_text(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1285) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7d2b02b2a4361f1b"></a>
## `nc_get_var1_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_ubyte ( int ncid , int varid , const size_t * indexp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_ubyte`](../document.lm2#L68422):**

```lm2
document\netcdf\netcdf\nc_get_var1_ubyte(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1912) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_dc8751494f569cee"></a>
## `nc_get_var1_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_uchar ( int ncid , int varid , const size_t * indexp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_uchar`](../document.lm2#L68430):**

```lm2
document\netcdf\netcdf\nc_get_var1_uchar(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1292) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e681ca87d6ae1718"></a>
## `nc_get_var1_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_uint ( int ncid , int varid , const size_t * indexp , unsigned int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_uint`](../document.lm2#L68347):**

```lm2
document\netcdf\netcdf\nc_get_var1_uint(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1348) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ea9a22701d4ad59a"></a>
## `nc_get_var1_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_ulonglong ( int ncid , int varid , const size_t * indexp , unsigned long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_ulonglong`](../document.lm2#L69289):**

```lm2
document\netcdf\netcdf\nc_get_var1_ulonglong(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1364) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_28509043defc9c5d"></a>
## `nc_get_var1_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var1_ushort ( int ncid , int varid , const size_t * indexp , unsigned short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var1_ushort`](../document.lm2#L68522):**

```lm2
document\netcdf\netcdf\nc_get_var1_ushort(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1340) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0cfa80e658569fcf"></a>
## `nc_get_var_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `sizep` | `@size_t` | The total size of the raw data chunk cache, in bytes, will be put here. `ignored_if_null`. |
| `nelemsp` | `@size_t` | The number of chunk slots in the raw data chunk cache hash table will be put here. `ignored_if_null`. |
| `preemptionp` | `@float` | The preemption will be put here. The preemption value is between 0 and 1 inclusive and indicates how much chunks that have been fully read are favored for preemption. A value of zero means fully read chunks are treated no differently than other chunks (the preemption is strictly LRU) while a value of one means fully read chunks are always preempted before other chunks. @ref ignored_if_null. |

```c
EXTERNL int nc_get_var_chunk_cache ( int ncid , int varid , size_t * sizep , size_t * nelemsp , float * preemptionp )
```

Get the per-variable cache size, nelems, and preemption policy.

Get the per-variable chunk cache settings from the HDF5
layer. These settings may be changed with nc_set_var_chunk_cache().

See nc_set_chunk_cache() for a full discussion of these settings.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
netcdf-4 file.
::NC_EINVAL Invalid input

**Call shape [`nc_get_var_chunk_cache`](../document.lm2#L70453):**

```lm2
document\netcdf\netcdf\nc_get_var_chunk_cache(input_ncid input_varid input_sizep input_nelemsp input_preemptionp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1408) · [netcdf.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1043) · [netcdf.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1045)


<a id="method-capi_5bfe1173aa04125f"></a>
## `nc_get_var_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@double` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_double ( int ncid , int varid , double * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_double`](../document.lm2#L69999):**

```lm2
document\netcdf\netcdf\nc_get_var_double(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1797) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e499176b4a2eccae"></a>
## `nc_get_var_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@float` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_float ( int ncid , int varid , float * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_float`](../document.lm2#L70013):**

```lm2
document\netcdf\netcdf\nc_get_var_float(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1791) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fc94b88ea2f4b979"></a>
## `nc_get_var_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@int` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_int ( int ncid , int varid , int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_int`](../document.lm2#L70108):**

```lm2
document\netcdf\netcdf\nc_get_var_int(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1779) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_47bb6c12512e554c"></a>
## `nc_get_var_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@c.long` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_long ( int ncid , int varid , long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_long`](../document.lm2#L69828):**

```lm2
document\netcdf\netcdf\nc_get_var_long(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1785) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7a1a4eb4141ecbd2"></a>
## `nc_get_var_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_longlong ( int ncid , int varid , long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_longlong`](../document.lm2#L65852):**

```lm2
document\netcdf\netcdf\nc_get_var_longlong(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1815) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5358a5d57f6227b7"></a>
## `nc_get_var_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_schar ( int ncid , int varid , signed char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_schar`](../document.lm2#L69518):**

```lm2
document\netcdf\netcdf\nc_get_var_schar(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1767) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_698b1a72ff375499"></a>
## `nc_get_var_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@c.short` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_short ( int ncid , int varid , short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_short`](../document.lm2#L69859):**

```lm2
document\netcdf\netcdf\nc_get_var_short(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1773) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4c13b5150ed48b72"></a>
## `nc_get_var_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_string ( int ncid , int varid , char * * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_string`](../document.lm2#L70336):**

```lm2
document\netcdf\netcdf\nc_get_var_string(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1827) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0a8e1f39cd7602d7"></a>
## `nc_get_var_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_text ( int ncid , int varid , char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_text`](../document.lm2#L69892):**

```lm2
document\netcdf\netcdf\nc_get_var_text(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1755) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2f8327af9bbf754a"></a>
## `nc_get_var_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_ubyte ( int ncid , int varid , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_ubyte`](../document.lm2#L69532):**

```lm2
document\netcdf\netcdf\nc_get_var_ubyte(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1940) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_38f54e2d765bda83"></a>
## `nc_get_var_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_uchar ( int ncid , int varid , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_uchar`](../document.lm2#L69539):**

```lm2
document\netcdf\netcdf\nc_get_var_uchar(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1761) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e1a0c46b2b335657"></a>
## `nc_get_var_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_uint ( int ncid , int varid , unsigned int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_uint`](../document.lm2#L69553):**

```lm2
document\netcdf\netcdf\nc_get_var_uint(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1809) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fa0821a90e7e11fd"></a>
## `nc_get_var_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_ulonglong ( int ncid , int varid , unsigned long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_ulonglong`](../document.lm2#L69591):**

```lm2
document\netcdf\netcdf\nc_get_var_ulonglong(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1821) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4e49869f7a046fd9"></a>
## `nc_get_var_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_var_ushort ( int ncid , int varid , unsigned short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_var_ushort`](../document.lm2#L69605):**

```lm2
document\netcdf\netcdf\nc_get_var_ushort(input_ncid input_varid input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1803) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_3331d2877bd62314"></a>
## `nc_get_vara`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , void * ip )
```

Read an array of values.

**Native result:** `int`.

**Call shape [`nc_get_vara`](../document.lm2#L67599):**

```lm2
document\netcdf\netcdf\nc_get_vara(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L918) · [netcdf.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L920) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9303683bf308d7f0"></a>
## `nc_get_vara_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@double` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , double * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_double`](../document.lm2#L68034):**

```lm2
document\netcdf\netcdf\nc_get_vara_double(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1439) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_153347aea144ab65"></a>
## `nc_get_vara_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@float` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , float * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_float`](../document.lm2#L67739):**

```lm2
document\netcdf\netcdf\nc_get_vara_float(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1431) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d15d238a9de600d7"></a>
## `nc_get_vara_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@int` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_int`](../document.lm2#L68737):**

```lm2
document\netcdf\netcdf\nc_get_vara_int(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1415) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_29311d6659fbf454"></a>
## `nc_get_vara_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@c.long` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_long`](../document.lm2#L68795):**

```lm2
document\netcdf\netcdf\nc_get_vara_long(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1423) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e6edffdf4b92f6bb"></a>
## `nc_get_vara_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_longlong`](../document.lm2#L68213):**

```lm2
document\netcdf\netcdf\nc_get_vara_longlong(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1463) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_78a6d425402ab53d"></a>
## `nc_get_vara_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , signed char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_schar`](../document.lm2#L69351):**

```lm2
document\netcdf\netcdf\nc_get_vara_schar(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1399) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fb7d368498ebff92"></a>
## `nc_get_vara_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@c.short` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_short`](../document.lm2#L68173):**

```lm2
document\netcdf\netcdf\nc_get_vara_short(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1407) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_490f42b1f5b34333"></a>
## `nc_get_vara_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , char * * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_string`](../document.lm2#L68755):**

```lm2
document\netcdf\netcdf\nc_get_vara_string(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1479) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_14f1c0d75910d5ad"></a>
## `nc_get_vara_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_text`](../document.lm2#L67637):**

```lm2
document\netcdf\netcdf\nc_get_vara_text(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1383) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_97337955dddadd26"></a>
## `nc_get_vara_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_ubyte`](../document.lm2#L67892):**

```lm2
document\netcdf\netcdf\nc_get_vara_ubyte(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1918) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d00c2940483953d1"></a>
## `nc_get_vara_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_uchar`](../document.lm2#L67901):**

```lm2
document\netcdf\netcdf\nc_get_vara_uchar(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1391) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4c0b4d8ac3b6f187"></a>
## `nc_get_vara_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_uint`](../document.lm2#L68388):**

```lm2
document\netcdf\netcdf\nc_get_vara_uint(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1455) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_006e227b973fbd89"></a>
## `nc_get_vara_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_ulonglong`](../document.lm2#L67939):**

```lm2
document\netcdf\netcdf\nc_get_vara_ulonglong(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1471) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_95dea61f39bff82a"></a>
## `nc_get_vara_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , unsigned short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vara_ushort`](../document.lm2#L67802):**

```lm2
document\netcdf\netcdf\nc_get_vara_ushort(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1447) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4458c297146ec4d4"></a>
## `nc_get_varm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , void * ip )
```

Read mapped slices of an array of values.

**Native result:** `int`.

**Call shape [`nc_get_varm`](../document.lm2#L67762):**

```lm2
document\netcdf\netcdf\nc_get_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L941) · [netcdf.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L943) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_65eca8f57e721b99"></a>
## `nc_get_varm_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@double` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , double * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_double`](../document.lm2#L68682):**

```lm2
document\netcdf\netcdf\nc_get_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1694) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_cb3fb1868cd5bc30"></a>
## `nc_get_varm_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@float` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , float * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_float`](../document.lm2#L67366):**

```lm2
document\netcdf\netcdf\nc_get_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1684) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_6bd5b192cf92721f"></a>
## `nc_get_varm_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@int` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_int`](../document.lm2#L67580):**

```lm2
document\netcdf\netcdf\nc_get_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1664) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_067c28d5a699a2f3"></a>
## `nc_get_varm_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@c.long` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_long`](../document.lm2#L68972):**

```lm2
document\netcdf\netcdf\nc_get_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1674) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9378fae2c103d6ae"></a>
## `nc_get_varm_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_longlong`](../document.lm2#L68622):**

```lm2
document\netcdf\netcdf\nc_get_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1724) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5ece48cf4cf9cdd5"></a>
## `nc_get_varm_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , signed char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_schar`](../document.lm2#L68660):**

```lm2
document\netcdf\netcdf\nc_get_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1644) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_15a4540577edb28e"></a>
## `nc_get_varm_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@c.short` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_short`](../document.lm2#L68777):**

```lm2
document\netcdf\netcdf\nc_get_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1654) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_599fe5c498abfbc8"></a>
## `nc_get_varm_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_string`](../document.lm2#L69333):**

```lm2
document\netcdf\netcdf\nc_get_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1744) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_107aaa0b2bced2db"></a>
## `nc_get_varm_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_text`](../document.lm2#L67388):**

```lm2
document\netcdf\netcdf\nc_get_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1624) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_77df858f1fe6fa2a"></a>
## `nc_get_varm_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_ubyte`](../document.lm2#L69032):**

```lm2
document\netcdf\netcdf\nc_get_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1933) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_06d98ccb64ba8278"></a>
## `nc_get_varm_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_uchar`](../document.lm2#L69043):**

```lm2
document\netcdf\netcdf\nc_get_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1634) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_327b279bf2da909e"></a>
## `nc_get_varm_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_uint`](../document.lm2#L67659):**

```lm2
document\netcdf\netcdf\nc_get_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1714) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4ff5f4fe763c0a75"></a>
## `nc_get_varm_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_ulonglong`](../document.lm2#L68016):**

```lm2
document\netcdf\netcdf\nc_get_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1734) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b975e91eb6f251a3"></a>
## `nc_get_varm_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , unsigned short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_varm_ushort`](../document.lm2#L67824):**

```lm2
document\netcdf\netcdf\nc_get_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1704) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e8141bdc3075ef89"></a>
## `nc_get_vars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , void * ip )
```

Read slices of an array of values.

**Native result:** `int`.

**Call shape [`nc_get_vars`](../document.lm2#L67680):**

```lm2
document\netcdf\netcdf\nc_get_vars(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L929) · [netcdf.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L931) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e4caa6fa01973266"></a>
## `nc_get_vars_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@double` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , double * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_double`](../document.lm2#L69221):**

```lm2
document\netcdf\netcdf\nc_get_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1561) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1845a114802777ea"></a>
## `nc_get_vars_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@float` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , float * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_float`](../document.lm2#L68950):**

```lm2
document\netcdf\netcdf\nc_get_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1551) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d19971c7e7214344"></a>
## `nc_get_vars_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@int` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_int`](../document.lm2#L68862):**

```lm2
document\netcdf\netcdf\nc_get_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1531) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c13c95162afa149c"></a>
## `nc_get_vars_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@c.long` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_long`](../document.lm2#L67921):**

```lm2
document\netcdf\netcdf\nc_get_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1541) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_36a7308548d207f3"></a>
## `nc_get_vars_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_long_long_ee152b10db` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_longlong`](../document.lm2#L69101):**

```lm2
document\netcdf\netcdf\nc_get_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1591) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_58d87e7f678ae7f5"></a>
## `nc_get_vars_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_signed_char_9c8c75b183` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , signed char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_schar`](../document.lm2#L68310):**

```lm2
document\netcdf\netcdf\nc_get_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1511) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_347db1c0a940bbd1"></a>
## `nc_get_vars_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@c.short` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_short`](../document.lm2#L67619):**

```lm2
document\netcdf\netcdf\nc_get_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1521) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_04dde6303bfd1f60"></a>
## `nc_get_vars_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_string`](../document.lm2#L68054):**

```lm2
document\netcdf\netcdf\nc_get_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1611) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_82968208d987a89c"></a>
## `nc_get_vars_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `@char` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_text`](../document.lm2#L67289):**

```lm2
document\netcdf\netcdf\nc_get_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1491) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c9a4fbb445eaa706"></a>
## `nc_get_vars_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_ubyte`](../document.lm2#L67844):**

```lm2
document\netcdf\netcdf\nc_get_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1925) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_88360c96f22d26c3"></a>
## `nc_get_vars_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned char * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_uchar`](../document.lm2#L67854):**

```lm2
document\netcdf\netcdf\nc_get_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1501) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d7b6dd899aa1e69a"></a>
## `nc_get_vars_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned int * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_uint`](../document.lm2#L67309):**

```lm2
document\netcdf\netcdf\nc_get_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1581) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fc05a12022fe9283"></a>
## `nc_get_vars_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_long_long_0ba242d1e1` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned long long * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_ulonglong`](../document.lm2#L67247):**

```lm2
document\netcdf\netcdf\nc_get_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1601) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_8d4803545d2cb362"></a>
## `nc_get_vars_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `ip` | `c.lmx_scientific_formats_netcdf_unsigned_short_083e346e94` | [out] Writable buffer receiving the selected variable values; the caller provides storage for all selected elements. |

```c
EXTERNL int nc_get_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , unsigned short * ip )
```

**Native result:** `int`.

**Call shape [`nc_get_vars_ushort`](../document.lm2#L68600):**

```lm2
document\netcdf\netcdf\nc_get_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1571) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L117) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2cb7f0194e63ae30"></a>
## `nc_get_vlen_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `typeid1` | `int` | Typeid of the VLEN. |
| `vlen_element` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Pointer to the element of the VLEN. |
| `len` | `@size_t` | Length of the VLEN element. |
| `data` | `@` | VLEN data. |

```c
EXTERNL int nc_get_vlen_element ( int ncid , int typeid1 , const void * vlen_element , size_t * len , void * data )
```

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_get_vlen_element`](../document.lm2#L69504):**

```lm2
document\netcdf\netcdf\nc_get_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L158) · [netcdf.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L835)


<a id="method-capi_c0231d51edf9740a"></a>
## `nc_initialize`

### Arguments

No arguments.

```c
EXTERNL int nc_initialize ( void )
```

This function may be called to force the library to initialize itself. It is not required, however.

**Native result:** `int`.

**Call shape [`nc_initialize`](../document.lm2#L71529):**

```lm2
document\netcdf\netcdf\nc_initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netcdf.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2156) · [netcdf.h:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2159)


<a id="method-capi_60a868c8ec5f6d35"></a>
## `nc_inq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `ndimsp` | `@int` | Pointer to location for returned number of dimensions defined for this netCDF dataset. Ignored if NULL. |
| `nvarsp` | `@int` | Pointer to location for returned number of variables defined for this netCDF dataset. Ignored if NULL. |
| `nattsp` | `@int` | Pointer to location for returned number of global attributes defined for this netCDF dataset. Ignored if NULL. |
| `unlimdimidp` | `@int` | Pointer to location for returned ID of the unlimited dimension, if there is one for this netCDF dataset. If no unlimited length dimension has been defined, -1 is returned. Ignored if NULL.  If there are multiple unlimited dimensions (possible only for netCDF-4 files), only a pointer to the first is returned, for backward compatibility.  If you want them all, use nc_inq_unlimids(). |

```c
EXTERNL int nc_inq ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimidp )
```

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid ncid passed.

<h1>Example</h1>

Here is an example using nc_inq to find out about a netCDF dataset
named foo.nc:

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, ndims, nvars, ngatts, unlimdimid;
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq(ncid, &ndims, &nvars, &ngatts, &unlimdimid);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq`](../document.lm2#L70997):**

```lm2
document\netcdf\netcdf\nc_inq(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1620) · [netcdf.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1069)


<a id="method-capi_134d1bc1992ff74a"></a>
## `nc_inq_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Pointer to the location for the returned attribute \ref object_name. `ignored_if_null`. |
| `xtypep` | `@c.nc_type` | Pointer to location for returned attribute [data type](https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type). \ref ignored_if_null. |
| `lenp` | `@size_t` | Pointer to location for returned number of values currently stored in the attribute. For attributes of type ::NC_CHAR, you should not assume that this includes a trailing zero byte; it doesn't if the attribute was stored without a trailing zero byte, for example from a FORTRAN program. Before using the value as a C string, make sure it is null-terminated. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_att ( int ncid , int varid , const char * name , nc_type * xtypep , size_t * lenp )
```

Begin _att

nc_inq_att_example Example

Here is an example using nc_inq_att() to find out the type and
length of a variable attribute named valid_range for a netCDF
variable named rh and a global attribute named title in an existing
netCDF dataset named foo.nc:

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_ENOTVAR bad varid.
::NC_EBADGRPID bad group ID.
::NC_EBADNAME bad name.
::NC_ENOTATT attribute not found.
::NC_ECHAR illegal conversion to or from NC_CHAR.
::NC_ENOMEM out of memory.
::NC_ERANGE range error when converting data.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     nc_type vr_type, t_type;
     size_t  vr_len, t_len;

        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_att (ncid, rh_id, "valid_range", &vr_type, &vr_len);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_att (ncid, NC_GLOBAL, "title", &t_type, &t_len);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_att`](../document.lm2#L65964):**

```lm2
document\netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L17) · [netcdf.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1116) · [netcdf.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1119)


<a id="method-capi_df6952c08ae1e43c"></a>
## `nc_inq_attid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `idp` | `@int` | Pointer to location for returned attribute number that specifies which attribute this is for this variable (or which global attribute). If you already know the attribute name, knowing its number is not very useful, because accessing information about an attribute requires its name. |

```c
EXTERNL int nc_inq_attid ( int ncid , int varid , const char * name , int * idp )
```

nc_inq_attid_example Example

Here is an example using nc_inq_attid() from
nc_test4/tst_vars2.c. In this example three attributes are created
in a file. Then it is re-opened, and their IDs are checked. They
will be 0, 1, and 2, in the order that the attributes were written
to the file.

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_ENOTVAR bad varid.
::NC_EBADGRPID bad group ID.
::NC_EBADNAME bad name.
::NC_ENOTATT attribute not found.
::NC_ENOMEM out of memory.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
     printf("**** testing fill value with three other attributes...");
     {
#define NUM_LEADERS 3
         char leader[NUM_LEADERS][NC_MAX_NAME + 1] = {"hair_length_of_strategoi",
                                                      "hair_length_of_Miltiades",
                                                      "hair_length_of_Darius_I"};
         short hair_length[NUM_LEADERS] = {3, 11, 4};
         short short_in;
         int a;

         if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
         if (nc_def_dim(ncid, DIM1_NAME, DIM1_LEN, &dimids[0])) ERR;
         if (nc_def_var(ncid, VAR_NAME, NC_BYTE, NUM_DIMS, dimids, &varid)) ERR;
         for (a = 0; a < NUM_LEADERS; a++)
            if (nc_put_att_short(ncid, varid, leader[a], NC_SHORT, 1, &hair_length[a])) ERR;
         if (nc_put_att_schar(ncid, varid, _FillValue, NC_BYTE, 1, &fill_value)) ERR;
         if (nc_close(ncid)) ERR;

         if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
         for (a = 0; a < NUM_LEADERS; a++)
         {
            ...
            if (nc_inq_attid(ncid, 0, leader[a], &attnum_in)) ERR;
            if (attnum_in != a) ERR;
         }

         if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_attid`](../document.lm2#L66766):**

```lm2
document\netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L95) · [netcdf.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1123)


<a id="method-capi_063563c6093871fa"></a>
## `nc_inq_attlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global or group attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `lenp` | `@size_t` | Pointer to location for returned number of values currently stored in the attribute. Before using the value as a C string, make sure it is null-terminated. `ignored_if_null`. |

```c
EXTERNL int nc_inq_attlen ( int ncid , int varid , const char * name , size_t * lenp )
```

nc_inq_attlen_example Example

Here is an example from nc_test4/tst_h_scalar.c which checks the
attributes of an already-open netCDF file. In this code, the length
of two attributes are checked, and found to be 1.

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_ENOTVAR bad varid.
::NC_EBADGRPID bad group ID.
::NC_EBADNAME bad name.
::NC_ENOTATT attribute not found.
::NC_ECHAR illegal conversion to or from NC_CHAR.
::NC_ENOMEM out of memory.
::NC_ERANGE range error when converting data.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
int
check_attrs(int ncid, int obj)
{
    int attid;
    int natts = 0;
    size_t len;
    nc_type type;
    char *vlstr;
    char fixstr[10];
    int x;

    ...
    if (nc_inq_attlen(ncid, obj, VSTR_ATT1_NAME, &len)) ERR_GOTO;
    if (len != 1) ERR_GOTO;
    ...
    if (nc_inq_attlen(ncid, obj, VSTR_ATT2_NAME, &len)) ERR_GOTO;
    if (len != 1) ERR_GOTO;

```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_attlen`](../document.lm2#L66826):**

```lm2
document\netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L366) · [netcdf.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1129)


<a id="method-capi_9f7f07c4ca4727eb"></a>
## `nc_inq_attname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global attribute. |
| `attnum` | `int` | Attribute number. The attributes for each variable are numbered from 0 (the first attribute) to natts-1, where natts is the number of attributes for the variable, as returned from a call to nc_inq_varnatts(). |
| `name` | `@char` | Pointer to the location for the returned attribute \ref object_name. |

```c
EXTERNL int nc_inq_attname ( int ncid , int varid , int attnum , char * name )
```

nc_inq_attname_example Example

Here is an example from nc_test4/tst_atts3.c a variable of every
type is added to a file, with names from the 'names' array. Then
the file is re-opened, and the names of the attributes are checked
in a for loop.

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_ENOTVAR bad varid.
::NC_EBADGRPID bad group ID.
::NC_EBADNAME bad name.
::NC_ENOTATT attribute not found.
::NC_ECHAR illegal conversion to or from NC_CHAR.
::NC_ENOMEM out of memory.
::NC_ERANGE range error when converting data.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
#define NUM_ATTS 8
#define ATT_MAX_NAME 25
int
tst_att_ordering(int cmode)
{
   int ncid;
   char name[NUM_ATTS][ATT_MAX_NAME + 1] = {"Gc", "Gb", "Gs", "Gi", "Gf",
					    "Gd", "Gatt-name-dashes", "Gatt.name.dots"};
   int len[NUM_ATTS] = {0, 2, 3, 3, 3, 3, 1, 1};
   signed char b[2] = {-128, 127};
   short s[3] = {-32768, 0, 32767};
   int i[3] = {42, 0, -42};
   float f[3] = {42.0, -42.0, 42.0};
   double d[3] = {420.0, -420.0, 420.0};
   int att_name_dashes = -1, att_name_dots = -2;
   char name_in[NC_MAX_NAME];
   int j;

   if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
   ...
   if (nc_put_att_text(ncid, NC_GLOBAL, name[0], len[0], NULL)) ERR;
   if (nc_put_att_schar(ncid, NC_GLOBAL, name[1], NC_BYTE, len[1], b)) ERR;
   if (nc_put_att_short(ncid, NC_GLOBAL, name[2], NC_SHORT, len[2], s)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[3], NC_INT, len[3], i)) ERR;
   if (nc_put_att_float(ncid, NC_GLOBAL, name[4], NC_FLOAT, len[4], f)) ERR;
   if (nc_put_att_double(ncid, NC_GLOBAL, name[5], NC_DOUBLE, len[5], d)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[6], NC_INT, len[6], &att_name_dashes)) ERR;
   if (nc_put_att_int(ncid, NC_GLOBAL, name[7], NC_INT, len[7], &att_name_dots)) ERR;
   if (nc_close(ncid)) ERR;

   ...
   if (nc_open(FILE_NAME, 0, &ncid)) ERR;
   for (j = 0; j < NUM_ATTS; j++)
   {
      if (nc_inq_attname(ncid, NC_GLOBAL, j, name_in)) ERR;
      if (strcmp(name_in, name[j])) ERR;
   }

   if (nc_close(ncid)) ERR;

```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_attname`](../document.lm2#L69719):**

```lm2
document\netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L172) · [netcdf.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1132)


<a id="method-capi_d1e231228cbede5c"></a>
## `nc_inq_atttype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global or group attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtypep` | `@c.nc_type` | Pointer to location for returned attribute [data type](https://docs.unidata.ucar.edu/nug/current/md_types.html#data_type). |

```c
EXTERNL int nc_inq_atttype ( int ncid , int varid , const char * name , nc_type * xtypep )
```

nc_inq_atttype_example Example

Here is an example from nc_test4/tst_h_refs.c. In this example, a
file with an integer attribute is open. It's type is confirmed to
be NC_INT.

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_ENOTVAR bad varid.
::NC_EBADGRPID bad group ID.
::NC_EBADNAME bad name.
::NC_ENOTATT attribute not found.
::NC_ECHAR illegal conversion to or from NC_CHAR.
::NC_ENOMEM out of memory.
::NC_ERANGE range error when converting data.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
    printf("*** Checking accessing file through netCDF-4 API...");
    {
	int ncid, varid, attid;
	nc_type type;

	if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
        ...
	if (nc_inq_atttype(ncid, NC_GLOBAL, INT_ATT_NAME, &type)) ERR;
	if (type != NC_INT) ERR;

```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_atttype`](../document.lm2#L66668):**

```lm2
document\netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L309) · [netcdf.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1126)


<a id="method-capi_8827463b4d15fc24"></a>
## `nc_inq_base_pe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File and group ID. |
| `pe` | `@int` | Pointer for base PE. |

```c
EXTERNL int nc_inq_base_pe ( int ncid , int * pe )
```

Learn base PE.

**Result:** ::NC_NOERR No error.
::NC_EBADID Invalid ncid passed.

deprecated: This function was used in the old days with the Cray at
NCAR. The Cray is long gone, and this call is now meaningless. The
value returned for pe is always 0.

**Call shape [`nc_inq_base_pe`](../document.lm2#L70786):**

```lm2
document\netcdf\netcdf\nc_inq_base_pe(input_ncid input_pe)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1512) · [netcdf.h:1987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1987)


<a id="method-capi_02bd18884575dc28"></a>
## `nc_inq_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `name` | `@char` | Returned `object_name` of compound type. \ref ignored_if_null. |
| `sizep` | `@size_t` | Returned size of compound type in bytes. `ignored_if_null`. |
| `nfieldsp` | `@size_t` | The number of fields in the compound type will be placed here. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound ( int ncid , nc_type xtype , char * name , size_t * sizep , size_t * nfieldsp )
```

Get the name, size, and number of fields in a compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound`](../document.lm2#L65805):**

```lm2
document\netcdf\netcdf\nc_inq_compound(input_ncid input_xtype input_name input_sizep input_nfieldsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L151) · [netcdf.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L753) · [netcdf.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L755)


<a id="method-capi_2c0a321b6a32f2cb"></a>
## `nc_inq_compound_field`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `name` | `@char` | Returned `object_name` of the field. \ref ignored_if_null. |
| `offsetp` | `@size_t` | A pointer which will get the offset of the field. \ref ignored_if_null. |
| `field_typeidp` | `@c.nc_type` | A pointer which will get the typeid of the field. `ignored_if_null`. |
| `ndimsp` | `@int` | A pointer which will get the number of dimensions of the field. `ignored_if_null`. |
| `dim_sizesp` | `@int` | A pointer which will get the dimension sizes of the field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_field ( int ncid , nc_type xtype , int fieldid , char * name , size_t * offsetp , nc_type * field_typeidp , int * ndimsp , int * dim_sizesp )
```

Given the xtype and the fieldid, get all info about it.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_field`](../document.lm2#L65501):**

```lm2
document\netcdf\netcdf\nc_inq_compound_field(input_ncid input_xtype input_fieldid input_name input_offsetp input_field_typeidp input_ndimsp input_dim_sizesp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L254) · [netcdf.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L770) · [netcdf.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L772)


<a id="method-capi_dbb5c725bbf61d55"></a>
## `nc_inq_compound_fielddim_sizes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `dim_sizes` | `@int` | A pointer which will get the dimension sizes of the field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fielddim_sizes ( int ncid , nc_type xtype , int fieldid , int * dim_sizes )
```

Given the xtype and the fieldid, get the sizes of dimensions for that field. User must have allocated storage for the dim_sizes.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fielddim_sizes`](../document.lm2#L65521):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fielddim_sizes(input_ncid input_xtype input_fieldid input_dim_sizes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L422) · [netcdf.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L802) · [netcdf.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L805)


<a id="method-capi_1932aab50827f7b0"></a>
## `nc_inq_compound_fieldindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of the field. `ignored_if_null`. |
| `fieldidp` | `@int` | A pointer which will get the index of the named field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldindex ( int ncid , nc_type xtype , const char * name , int * fieldidp )
```

Given the xtype and the name, get the fieldid.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fieldindex`](../document.lm2#L65308):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldindex(input_ncid input_xtype input_name input_fieldidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L454) · [netcdf.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L781) · [netcdf.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L783)


<a id="method-capi_284a4a419836baf3"></a>
## `nc_inq_compound_fieldname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `name` | `@char` | Returned `object_name` of the field. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_fieldname ( int ncid , nc_type xtype , int fieldid , char * name )
```

Given the typeid and the fieldid, get the name.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fieldname`](../document.lm2#L65409):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldname(input_ncid input_xtype input_fieldid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L300) · [netcdf.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L776) · [netcdf.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L778)


<a id="method-capi_5dd4fa198932f6e2"></a>
## `nc_inq_compound_fieldndims`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `ndimsp` | `@int` | A pointer which will get the number of dimensions of the field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldndims ( int ncid , nc_type xtype , int fieldid , int * ndimsp )
```

Given the xtype and the fieldid, get the number of dimensions for that field (scalars are 0).

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fieldndims`](../document.lm2#L65539):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldndims(input_ncid input_xtype input_fieldid input_ndimsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L392) · [netcdf.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L796) · [netcdf.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L799)


<a id="method-capi_84f872b9aab055e9"></a>
## `nc_inq_compound_fieldoffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `offsetp` | `@size_t` | A pointer which will get the offset of the field. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_fieldoffset ( int ncid , nc_type xtype , int fieldid , size_t * offsetp )
```

Given the xtype and fieldid, get the offset.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fieldoffset`](../document.lm2#L65558):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldoffset(input_ncid input_xtype input_fieldid input_offsetp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L332) · [netcdf.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L786) · [netcdf.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L788)


<a id="method-capi_93b2711016c43f97"></a>
## `nc_inq_compound_fieldtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `fieldid` | `int` | A zero-based index number specifying a field in the compound type. |
| `field_typeidp` | `@c.nc_type` | A pointer which will get the typeid of the field. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_fieldtype ( int ncid , nc_type xtype , int fieldid , nc_type * field_typeidp )
```

Given the xtype and the fieldid, get the type of that field.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_fieldtype`](../document.lm2#L65390):**

```lm2
document\netcdf\netcdf\nc_inq_compound_fieldtype(input_ncid input_xtype input_fieldid input_field_typeidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L362) · [netcdf.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L791) · [netcdf.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L793)


<a id="method-capi_8d039cb798dfd153"></a>
## `nc_inq_compound_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `name` | `@char` | Returned `object_name` of compound type. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_name ( int ncid , nc_type xtype , char * name )
```

Get the name of a compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_name`](../document.lm2#L65622):**

```lm2
document\netcdf\netcdf\nc_inq_compound_name(input_ncid input_xtype input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L185) · [netcdf.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L758) · [netcdf.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L760)


<a id="method-capi_450c277f1ebd0c3f"></a>
## `nc_inq_compound_nfields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `nfieldsp` | `@size_t` | The number of fields in the compound type will be placed here. `ignored_if_null`. |

```c
EXTERNL int nc_inq_compound_nfields ( int ncid , nc_type xtype , size_t * nfieldsp )
```

Get the number of fields in this compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_nfields`](../document.lm2#L65822):**

```lm2
document\netcdf\netcdf\nc_inq_compound_nfields(input_ncid input_xtype input_nfieldsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L231) · [netcdf.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L766) · [netcdf.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L768)


<a id="method-capi_0ca9c5eb5fd63b37"></a>
## `nc_inq_compound_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `sizep` | `@size_t` | Returned size of compound type in bytes. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_compound_size ( int ncid , nc_type xtype , size_t * sizep )
```

Get the size of a compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_compound_size`](../document.lm2#L65838):**

```lm2
document\netcdf\netcdf\nc_inq_compound_size(input_ncid input_xtype input_sizep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L208) · [netcdf.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L762) · [netcdf.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L764)


<a id="method-capi_1ff737fffd18c663"></a>
## `nc_inq_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `dimid` | `int` | Dimension ID, from a previous call to nc_inq_dimid() or nc_def_dim(). |
| `name` | `@char` | Returned dimension name. The caller must allocate space for the returned name. The maximum possible length, in characters, of a dimension name is given by the predefined constant ::NC_MAX_NAME. (This doesn't include the null terminator, so declare your array to be size NC_MAX_NAME+1). The returned character array will be null-terminated. |
| `lenp` | `@size_t` | Pointer to location for returned length of dimension. For the unlimited dimension, this is the number of records written so far. |

```c
EXTERNL int nc_inq_dim ( int ncid , int dimid , char * name , size_t * lenp )
```

Find the name and length of a dimension.

The length for the unlimited dimension, if any, is the number of
records written so far.

nc_inq_dim_example Example

Here is an example using nc_inq_dim() to determine the length of a
dimension named lat, and the name and current maximum length of the
unlimited dimension for an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Not a valid ID.
::NC_EBADDIM Invalid dimension ID or name.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_dim`](../document.lm2#L69985):**

```lm2
document\netcdf\netcdf\nc_inq_dim(input_ncid input_dimid input_name input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L161) · [netcdf.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1104)


<a id="method-capi_f95cea5fd37bbe92"></a>
## `nc_inq_dimid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Name of the dimension. |
| `idp` | `@int` | Pointer where dimension ID will be stored. |

```c
EXTERNL int nc_inq_dimid ( int ncid , const char * name , int * idp )
```

Find the ID of a dimension from the name.

The function nc_inq_dimid returns (as an argument) the ID of a
netCDF dimension, given the name of the dimension. If ndims is the
number of dimensions defined for a netCDF dataset, each dimension
has an ID between 0 and ndims-1.

**Result:** ::NC_NOERR No error.
::NC_EBADID Not a valid ID.
::NC_EBADDIM Invalid dimension ID.

**Call shape [`nc_inq_dimid`](../document.lm2#L64971):**

```lm2
document\netcdf\netcdf\nc_inq_dimid(input_ncid input_name input_idp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L130) · [netcdf.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1101)


<a id="method-capi_acfc975fd2a3b7f1"></a>
## `nc_inq_dimids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the group in question. |
| `ndims` | `@int` | [out] Pointer to memory to contain the number of dimids associated with the group. |
| `dimids` | `@int` | [out] Pointer to memory to contain the number of dimensions associated with the group. |
| `include_parents` | `int` | [in] If non-zero, parent groups are also traversed. |

```c
EXTERNL int nc_inq_dimids ( int ncid , int * ndims , int * dimids , int include_parents )
```

Find all dimids for a location. This finds all dimensions in a group, or any of its parents.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_dimids`](../document.lm2#L70953):**

```lm2
document\netcdf\netcdf\nc_inq_dimids(input_ncid input_ndims input_dimids input_include_parents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L215) · [netcdf.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L705) · [netcdf.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L708)


<a id="method-capi_23dfbdd1c1a18237"></a>
## `nc_inq_dimlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `dimid` | `int` | Dimension ID, from a previous call to nc_inq_dimid() or nc_def_dim(). |
| `lenp` | `@size_t` | Pointer where the length will be stored. |

```c
EXTERNL int nc_inq_dimlen ( int ncid , int dimid , size_t * lenp )
```

Find the length of a dimension.

The length for the unlimited dimension, if any, is the number of
records written so far.

nc_inq_dim_example3 Example

Here is an example using nc_inq_dim() to determine the length of a
dimension named lat, and the name and current maximum length of the
unlimited dimension for an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR   No error.
::NC_EBADID  Not a valid ID.
::NC_EBADDIM Invalid dimension ID or name.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_dimlen`](../document.lm2#L70353):**

```lm2
document\netcdf\netcdf\nc_inq_dimlen(input_ncid input_dimid input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L419) · [netcdf.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1110)


<a id="method-capi_b5ac0c795e290872"></a>
## `nc_inq_dimname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `dimid` | `int` | Dimension ID, from a previous call to nc_inq_dimid() or nc_def_dim(). |
| `name` | `@char` | Returned dimension name. The caller must allocate space for the returned name. The maximum possible length, in characters, of a dimension name is given by the predefined constant ::NC_MAX_NAME. (This doesn't include the null terminator, so declare your array to be size NC_MAX_NAME+1). The returned character array will be null-terminated. Ignored if NULL. |

```c
EXTERNL int nc_inq_dimname ( int ncid , int dimid , char * name )
```

Find out the name of a dimension.

nc_inq_dim_example2 Example

Here is an example using nc_inq_dim() to determine the length of a
dimension named lat, and the name and current maximum length of the
unlimited dimension for an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR   No error.
::NC_EBADID  Not a valid ID.
::NC_EBADDIM Invalid dimension ID or name.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid, recid;
   size_t latlength, recs;
   char recname[NC_MAX_NAME+1];
   ...
   status = nc_open("foo.nc", NC_NOWRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_unlimdim(ncid, &recid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimlen(ncid, latid, &latlength);
   if (status != NC_NOERR) handle_error(status);

   status = nc_inq_dim(ncid, recid, recname, &recs);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_dimname`](../document.lm2#L69879):**

```lm2
document\netcdf\netcdf\nc_inq_dimname(input_ncid input_dimid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L359) · [netcdf.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1107)


<a id="method-capi_a7eb2eaed65a7fdd"></a>
## `nc_inq_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid to inquire about. |
| `name` | `@char` | `object_name` of type will be copied here. \ref ignored_if_null. |
| `base_nc_typep` | `@c.nc_type` | Typeid if the base type of the enum.\ref ignored_if_null. |
| `base_sizep` | `@size_t` | Pointer that will get the size in bytes of the base type. `ignored_if_null`. |
| `num_membersp` | `@size_t` | Pointer that will get the number of members defined for this enum type. `ignored_if_null`. |

```c
EXTERNL int nc_inq_enum ( int ncid , nc_type xtype , char * name , nc_type * base_nc_typep , size_t * base_sizep , size_t * num_membersp )
```

Get information about an enum type: its name, base type and the number of members defined.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_enum`](../document.lm2#L65646):**

```lm2
document\netcdf\netcdf\nc_inq_enum(input_ncid input_xtype input_name input_base_nc_typep input_base_sizep input_num_membersp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [denum.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L81) · [netcdf.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L866) · [netcdf.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L869)


<a id="method-capi_cfa299fabc452bd3"></a>
## `nc_inq_enum_ident`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid of the enum type. |
| `value` | `c.lmx_scientific_formats_netcdf_long_long_c209cbeef1` | Value of interest. |
| `identifier` | `@char` | The identifier (`object_name`) of this value will be copied here; ignored_if_null. |

```c
EXTERNL int nc_inq_enum_ident ( int ncid , nc_type xtype , long long value , char * identifier )
```

If value is zero and there is no matching ident, then return _UNDEFINED

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_enum_ident`](../document.lm2#L65103):**

```lm2
document\netcdf\netcdf\nc_inq_enum_ident(input_ncid input_xtype input_value input_identifier)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [denum.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L149) · [netcdf.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L880) · [netcdf.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L884)


<a id="method-capi_49a95f21947059f5"></a>
## `nc_inq_enum_member`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid of the enum type. |
| `idx` | `int` | Index to the member to inquire about. |
| `name` | `@char` | The identifier (`object_name`) of this member will be copied here. `ignored_if_null`. |
| `value` | `@` | The value of this member will be copied here. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_enum_member ( int ncid , nc_type xtype , int idx , char * name , void * value )
```

Get information about an enum member: a name and value. Name size will be <= NC_MAX_NAME.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_enum_member`](../document.lm2#L65449):**

```lm2
document\netcdf\netcdf\nc_inq_enum_member(input_ncid input_xtype input_idx input_name input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [denum.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L118) · [netcdf.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L872) · [netcdf.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L875)


<a id="method-capi_cff2cfe399a5d19a"></a>
## `nc_inq_filter_avail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | ID of file for which filter list is desired |
| `id` | `unsigned` | filter id of interest |

```c
EXTERNL int nc_inq_filter_avail ( int ncid , unsigned id )
```

See if filter is available

Test if filter is available. Would prefer
returning a list of all available filters, but HDF5
does not support that capability.

**Result:** NC_NOERR if the filter is available
NC_EBADID if ncid is invalid
NC_ENOFILTER if filter is not available.

**Call shape [`nc_inq_filter_avail`](../document.lm2#L71230):**

```lm2
document\netcdf\netcdf\nc_inq_filter_avail(input_ncid input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L195) · [netcdf_filter.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L97) · [netcdf_filter.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L98)


<a id="method-capi_f41b490b149467c2"></a>
## `nc_inq_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `formatp` | `@int` | Pointer to location for returned format version, one of NC_FORMAT_CLASSIC, NC_FORMAT_64BIT_OFFSET, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, NC_FORMAT_NETCDF4_CLASSIC. |

```c
EXTERNL int nc_inq_format ( int ncid , int * formatp )
```

Added in 3.6.1 to return format of netCDF file.

**Result:** ::NC_NOERR No error.
::NC_EBADID Invalid ncid passed.

**Call shape [`nc_inq_format`](../document.lm2#L70719):**

```lm2
document\netcdf\netcdf\nc_inq_format(input_ncid input_formatp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1559) · [netcdf.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1087) · [netcdf.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1089)


<a id="method-capi_e8920bac6d220f01"></a>
## `nc_inq_format_extended`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `formatp` | `@int` | Pointer to location for returned true format. |
| `modep` | `@int` | Pointer to location for returned mode flags.  Refer to the actual list in the file netcdf.h to see the currently defined set. |

```c
EXTERNL int nc_inq_format_extended ( int ncid , int * formatp , int * modep )
```

Added in 4.3.1 to return additional format info

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid ncid passed.

**Call shape [`nc_inq_format_extended`](../document.lm2#L70851):**

```lm2
document\netcdf\netcdf\nc_inq_format_extended(input_ncid input_formatp input_modep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1585) · [netcdf.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1091) · [netcdf.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1093)


<a id="method-capi_27ff7e229bf19c25"></a>
## `nc_inq_grp_full_ncid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the file. |
| `full_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] The full name of the group in question. |
| `grp_ncid` | `@int` | [out] Pointer to memory to hold the identifier of the full group in question. |

```c
EXTERNL int nc_inq_grp_full_ncid ( int ncid , const char * full_name , int * grp_ncid )
```

Given a full name and ncid, find group ncid.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOGRP Group not found.
::NC_ENOMEM Out of memory.
::NC_EINVAL Name is required.

**Call shape [`nc_inq_grp_full_ncid`](../document.lm2#L64923):**

```lm2
document\netcdf\netcdf\nc_inq_grp_full_ncid(input_ncid input_full_name input_grp_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L175) · [netcdf.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L697) · [netcdf.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L699)


<a id="method-capi_44e1c8ab7609fc43"></a>
## `nc_inq_grp_ncid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the file. |
| `grp_name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] The name of the group in question. |
| `grp_ncid` | `@int` | [out] Pointer to memory to hold the identifier of the group in question. |

```c
EXTERNL int nc_inq_grp_ncid ( int ncid , const char * grp_name , int * grp_ncid )
```

Given a name and parent ncid, find group ncid.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ENOGRP Group not found.

note: {This has same semantics as nc_inq_ncid}

**Call shape [`nc_inq_grp_ncid`](../document.lm2#L64939):**

```lm2
document\netcdf\netcdf\nc_inq_grp_ncid(input_ncid input_grp_name input_grp_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L155) · [netcdf.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L693) · [netcdf.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L695)


<a id="method-capi_d9ad510360e74f23"></a>
## `nc_inq_grp_parent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the group in question. |
| `parent_ncid` | `@int` | [out] Pointer to memory to hold the identifier of the parent of the group in question. |

```c
EXTERNL int nc_inq_grp_parent ( int ncid , int * parent_ncid )
```

Given an ncid, find the ncid of its parent group.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOGRP No parent group (i.e. the root group was given).

**Call shape [`nc_inq_grp_parent`](../document.lm2#L70773):**

```lm2
document\netcdf\netcdf\nc_inq_grp_parent(input_ncid input_parent_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L137) · [netcdf.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L689) · [netcdf.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L691)


<a id="method-capi_ef1978ed25729772"></a>
## `nc_inq_grpname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the file or parent group. |
| `name` | `@char` | [out] The name of the group associated with the id. |

```c
EXTERNL int nc_inq_grpname ( int ncid , char * name )
```

Given locid, find name of group. (Root group is named "/".)

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_grpname`](../document.lm2#L70664):**

```lm2
document\netcdf\netcdf\nc_inq_grpname(input_ncid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L84) · [netcdf.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L676) · [netcdf.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L678)


<a id="method-capi_b1d5cb444dbbd452"></a>
## `nc_inq_grpname_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the file or parent group. |
| `lenp` | `@size_t` | [out] Pointer to memory to hold the length of the full name. |
| `full_name` | `@char` | [out] Pointer to memory to hold the full name of the group including root/parent. |

```c
EXTERNL int nc_inq_grpname_full ( int ncid , size_t * lenp , char * full_name )
```

Given ncid, find full name and len of full name. (Root group is named "/", with length 1.)

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOMEM Out of memory.

**Call shape [`nc_inq_grpname_full`](../document.lm2#L71090):**

```lm2
document\netcdf\netcdf\nc_inq_grpname_full(input_ncid input_lenp input_full_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L101) · [netcdf.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L680) · [netcdf.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L683)


<a id="method-capi_5907fcd5bdcf6aaa"></a>
## `nc_inq_grpname_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the group in question. |
| `lenp` | `@size_t` | [out] Pointer to memory to hold the length of the name of the group in question. |

```c
EXTERNL int nc_inq_grpname_len ( int ncid , size_t * lenp )
```

Given ncid, find len of full name.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOMEM Out of memory.

**Call shape [`nc_inq_grpname_len`](../document.lm2#L71059):**

```lm2
document\netcdf\netcdf\nc_inq_grpname_len(input_ncid input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L121) · [netcdf.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L685) · [netcdf.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L687)


<a id="method-capi_d5e7218152d80b23"></a>
## `nc_inq_grps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the file or parent group. |
| `numgrps` | `@int` | [out] Pointer to memory to hold the number of groups. |
| `ncids` | `@int` | [out] Pointer to memory to hold the ncid for each group. |

```c
EXTERNL int nc_inq_grps ( int ncid , int * numgrps , int * ncids )
```

Given a location id, return the number of groups it contains, and an array of their locids.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_grps`](../document.lm2#L70881):**

```lm2
document\netcdf\netcdf\nc_inq_grps(input_ncid input_numgrps input_ncids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L66) · [netcdf.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L671) · [netcdf.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L674)


<a id="method-capi_9a20060c44cb1494"></a>
## `nc_inq_libvers`

### Arguments

No arguments.

```c
EXTERNL const char * nc_inq_libvers ( void )
```

Return the library version.

**Result:** short string that contains the version information for the
library.

**Call shape [`nc_inq_libvers`](../document.lm2#L71512):**

```lm2
document\netcdf\netcdf\nc_inq_libvers()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [derror.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L20) · [netcdf.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L620)


<a id="method-capi_1f5b04e95649ad17"></a>
## `nc_inq_natts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `nattsp` | `@int` | Pointer where number of global or group attributes will be written. `ignored_if_null`. |

```c
EXTERNL int nc_inq_natts ( int ncid , int * nattsp )
```

nc_inq_natts_example Example

Here is an example from nc_test4/tst_vars.c:

**Result:** ::NC_NOERR no error.
::NC_EBADID bad ncid.
::NC_EBADGRPID bad group ID.

**Upstream example:**

```c
     #include <netcdf.h>
     ...
int
check_4D_example(char *file_name, int expected_format)
{
   int ncid;
   int format, ndims_in, nvars_in, natts_in;
   ...

   if (nc_open(file_name, 0, &ncid)) ERR;
   ...
   if (nc_inq_natts(ncid, &natts_in)) ERR;
   if (natts_in != 0) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_natts`](../document.lm2#L70733):**

```lm2
document\netcdf\netcdf\nc_inq_natts(input_ncid input_nattsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattinq.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L263) · [netcdf.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1078)


<a id="method-capi_abfc6c2d0476f6b6"></a>
## `nc_inq_ncid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] A valid file or group ncid. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] The name of the group you are querying. |
| `grp_ncid` | `@int` | [out] Pointer to memory to hold the group ncid. |

```c
EXTERNL int nc_inq_ncid ( int ncid , const char * name , int * grp_ncid )
```

Given an ncid and group name (NULL gets root group), return locid.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ENOGRP Group not found.

**Call shape [`nc_inq_ncid`](../document.lm2#L64955):**

```lm2
document\netcdf\netcdf\nc_inq_ncid(input_ncid input_name input_grp_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L46) · [netcdf.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L666) · [netcdf.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L669)


<a id="method-capi_ce1e2b60932617d0"></a>
## `nc_inq_ndims`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `ndimsp` | `@int` | Pointer where number of dimensions will be written. Ignored if NULL. |

```c
EXTERNL int nc_inq_ndims ( int ncid , int * ndimsp )
```

Find the number of dimensions.

In a classic model netCDF file, this function returns the number of
defined dimensions. In a netCDF-4/HDF5 file, this function returns
the number of dimensions available in the group specified by ncid,
which may be less than the total number of dimensions in a file. In
a netCDF-4/HDF5 file, dimensions are in all sub-groups,
sub-sub-groups, etc.

**Result:** ::NC_NOERR  No error.
::NC_EBADID Not a valid ID.

**Call shape [`nc_inq_ndims`](../document.lm2#L70747):**

```lm2
document\netcdf\netcdf\nc_inq_ndims(input_ncid input_ndimsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L294) · [netcdf.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1072)


<a id="method-capi_39d1e2b9b731cc3e"></a>
## `nc_inq_nvars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File and group ID. |
| `nvarsp` | `@int` | Pointer that gets number of variables. Ignored if NULL. |

```c
EXTERNL int nc_inq_nvars ( int ncid , int * nvarsp )
```

Learn the number of variables in a file or group.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_nvars`](../document.lm2#L70760):**

```lm2
document\netcdf\netcdf\nc_inq_nvars(input_ncid input_nvarsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1673) · [netcdf.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1075)


<a id="method-capi_523bfb96cafe9a3d"></a>
## `nc_inq_opaque`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid to inquire about. |
| `name` | `@char` | The `object_name` of this type will be copied here. `ignored_if_null`. |
| `sizep` | `@size_t` | The size of the type will be copied here. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_opaque ( int ncid , nc_type xtype , char * name , size_t * sizep )
```

Get information about an opaque type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_opaque`](../document.lm2#L65690):**

```lm2
document\netcdf\netcdf\nc_inq_opaque(input_ncid input_xtype input_name input_sizep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dopaque.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dopaque.c#L41) · [netcdf.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L892) · [netcdf.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L894)


<a id="method-capi_29f5874b337031ef"></a>
## `nc_inq_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `pathlen` | `@size_t` | Pointer where length of path will be returned. Ignored if NULL. |
| `path` | `@char` | Pointer where path name will be copied. Space must already be allocated. Ignored if NULL. |

```c
EXTERNL int nc_inq_path ( int ncid , size_t * pathlen , char * path )
```

Learn the path used to open/create the file.

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid ncid passed.

**Call shape [`nc_inq_path`](../document.lm2#L71105):**

```lm2
document\netcdf\netcdf\nc_inq_path(input_ncid input_pathlen input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L910) · [netcdf.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L662) · [netcdf.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L664)


<a id="method-capi_6c2680747e67b709"></a>
## `nc_inq_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | The ncid for the group containing the type (ignored for atomic types). |
| `xtype` | `c.nc_type` | The typeid for this type, as returned by nc_def_compound, nc_def_opaque, nc_def_enum, nc_def_vlen, or nc_inq_var, or as found in netcdf.h in the list of atomic types (NC_CHAR, NC_INT, etc.). |
| `name` | `@char` | If non-NULL, the name of the user defined type will be copied here. It will be NC_MAX_NAME bytes or less. For atomic types, the type name from CDL will be given. |
| `size` | `@size_t` | If non-NULL, the (in-memory) size of the type in bytes will be copied here. VLEN type size is the size of nc_vlen_t. String size is returned as the size of a character pointer. The size may be used to malloc space for the data, no matter what the type. |

```c
EXTERNL int nc_inq_type ( int ncid , nc_type xtype , char * name , size_t * size )
```

Get the name and size of a type.

**Result:** ::NC_NOERR No error.

::NC_EBADTYPE Bad typeid.

::NC_ENOTNC4 Seeking a user-defined type in a netCDF-3 file.

::NC_ESTRICTNC3 Seeking a user-defined type in a netCDF-4 file
for which classic model has been turned on.

::NC_EBADGRPID Bad group ID in ncid.

::NC_EBADID Type ID not found.

::NC_EHDFERR An error was reported by the HDF5 layer.

<h1>Example</h1>

This example is from the test program tst_enums.c, and it uses all the
possible inquiry functions on an enum type.

**Upstream example:**

```c
   if (nc_inq_user_type(ncid, typeids[0], name_in, &base_size_in, &base_nc_type_in,
   &nfields_in, &class_in)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int) ||
   base_nc_type_in != NC_INT || nfields_in != NUM_MEMBERS || class_in != NC_ENUM) ERR;
   if (nc_inq_type(ncid, typeids[0], name_in, &base_size_in)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_size_in != sizeof(int)) ERR;
   if (nc_inq_enum(ncid, typeids[0], name_in, &base_nc_type, &base_size_in, &num_members)) ERR;
   if (strcmp(name_in, TYPE_NAME) || base_nc_type != NC_INT || num_members != NUM_MEMBERS) ERR;
   for (i = 0; i < NUM_MEMBERS; i++)
   {
   if (nc_inq_enum_member(ncid, typeid, i, name_in, &value_in)) ERR;
   if (strcmp(name_in, member_name[i]) || value_in != member_value[i]) ERR;
   if (nc_inq_enum_ident(ncid, typeid, member_value[i], name_in)) ERR;
   if (strcmp(name_in, member_name[i])) ERR;
   }

   if (nc_close(ncid)) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_type`](../document.lm2#L65672):**

```lm2
document\netcdf\netcdf\nc_inq_type(input_ncid input_xtype input_name input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1692) · [netcdf.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L745) · [netcdf.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L747)


<a id="method-capi_1eb69ffc8bc03653"></a>
## `nc_inq_type_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid1` | `int` | `ncid` of first typeid. |
| `typeid1` | `c.nc_type` | First typeid. |
| `ncid2` | `int` | `ncid` of second typeid. |
| `typeid2` | `c.nc_type` | Second typeid. |
| `equal` | `@int` | Pointer to int. A non-zero value will be copied here if the two types are equal, a zero if they are not equal. |

```c
EXTERNL int nc_inq_type_equal ( int ncid1 , nc_type typeid1 , int ncid2 , nc_type typeid2 , int * equal )
```

Are two types equal?

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer. This
will occur if either of the types have not been committed to the file
(with an nc_enddef()).

**Call shape [`nc_inq_type_equal`](../document.lm2#L65371):**

```lm2
document\netcdf\netcdf\nc_inq_type_equal(input_ncid1 input_typeid1 input_ncid2 input_typeid2 input_equal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dtype.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L42) · [netcdf.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L715) · [netcdf.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L717)


<a id="method-capi_e24ec1da8e63afe6"></a>
## `nc_inq_typeid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | `object_name` of type to search for. |
| `typeidp` | `@c.nc_type` | Typeid of named type will be copied here, if it is found. |

```c
EXTERNL int nc_inq_typeid ( int ncid , const char * name , nc_type * typeidp )
```

Get the id of a type from the name, which might be a fully qualified name

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_typeid`](../document.lm2#L64873):**

```lm2
document\netcdf\netcdf\nc_inq_typeid(input_ncid input_name input_typeidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dtype.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L83) · [netcdf.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L749) · [netcdf.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L751)


<a id="method-capi_fa6751c816e4ec04"></a>
## `nc_inq_typeids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid for the group in question. |
| `ntypes` | `@int` | [out] Pointer to memory to hold the number of typeids contained by the group in question. |
| `typeids` | `@int` | [out] Pointer to memory to hold the typeids contained by the group in question. |

```c
EXTERNL int nc_inq_typeids ( int ncid , int * ntypes , int * typeids )
```

Find all user-defined types for a location. This finds all user-defined types in a group.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_typeids`](../document.lm2#L70866):**

```lm2
document\netcdf\netcdf\nc_inq_typeids(input_ncid input_ntypes input_typeids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L234) · [netcdf.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L710) · [netcdf.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L713)


<a id="method-capi_5a931a36b0346fd9"></a>
## `nc_inq_unlimdim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `unlimdimidp` | `@int` | Pointer where unlimited dimension ID will be stored. If there is no unlimited dimension, -1 will be stored here. Ignored if NULL. |

```c
EXTERNL int nc_inq_unlimdim ( int ncid , int * unlimdimidp )
```

Find the ID of the unlimited dimension.

This function finds the ID of the unlimited dimension. For
netCDF-4/HDF5 files (which may have more than one unlimited
dimension), the ID of the first unlimited dimension is
returned. For these files, nc_inq_unlimdims() will return all the
unlimited dimension IDs.

**Result:** ::NC_NOERR  No error.
::NC_EBADID Not a valid ID.

**Call shape [`nc_inq_unlimdim`](../document.lm2#L70801):**

```lm2
document\netcdf\netcdf\nc_inq_unlimdim(input_ncid input_unlimdimidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L327) · [netcdf.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1081)


<a id="method-capi_10452ccd88de5671"></a>
## `nc_inq_unlimdims`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file and group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), etc. |
| `nunlimdimsp` | `@int` | A pointer to an int which will get the number of visible unlimited dimensions. Ignored if NULL. |
| `unlimdimidsp` | `@int` | A pointer to an already allocated array of int which will get the ids of all visible unlimited dimensions. Ignored if NULL. To allocate the correct length for this array, call nc_inq_unlimdims with a NULL for this parameter and use the nunlimdimsp parameter to get the number of visible unlimited dimensions. |

```c
EXTERNL int nc_inq_unlimdims ( int ncid , int * nunlimdimsp , int * unlimdimidsp )
```

The next function is for NetCDF-4 only

Return number and list of unlimited dimensions.

In netCDF-4 files, it's possible to have multiple unlimited
dimensions. This function returns a list of the unlimited dimension
ids visible in a group.

Dimensions are visible in a group if they have been defined in that
group, or any ancestor group.

nc_inq_unlimdims_example Example

Here is an example from nc_test4/tst_dims.c. In this example we create
a file with two unlimited dimensions, and then call nc_inq_unlimdims()
to check that there are 2 unlimited dimensions, and that they have
dimids 0 and 1.

This function will return one of the following values.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad group id.
::NC_ENOTNC4 Attempting a netCDF-4 operation on a netCDF-3
file. NetCDF-4 operations can only be performed on files defined with
a create mode which includes flag HDF5. (see nc_open).
::NC_ESTRICTNC3 This file was created with the strict
netcdf-3 flag, therefore netcdf-4 operations are not allowed. (see
nc_open).
::NC_EHDFERR An error was reported by the HDF5 layer.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
#define ROMULUS "Romulus"
#define REMUS "Remus"
#define DIMS2 2
   printf("*** Testing file with two unlimited dimensions...");
   {
      int ncid, dimid[DIMS2];
      int unlimdimid_in[DIMS2];
      int nunlimdims_in;

      if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
      if (nc_def_dim(ncid, REMUS, NC_UNLIMITED, &dimid[0])) ERR;
      if (nc_def_dim(ncid, ROMULUS, NC_UNLIMITED, &dimid[1])) ERR;

      ...
      if (nc_inq_unlimdims(ncid, &nunlimdims_in, unlimdimid_in)) ERR;
      if (nunlimdims_in != 2 || unlimdimid_in[0] != 0 || unlimdimid_in[1] != 1) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_unlimdims`](../document.lm2#L70903):**

```lm2
document\netcdf\netcdf\nc_inq_unlimdims(input_ncid input_nunlimdimsp input_unlimdimidsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L608) · [netcdf.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1083) · [netcdf.h:1085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1085)


<a id="method-capi_d24db48542007b5d"></a>
## `nc_inq_user_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode_flag` | `int` | NC_UDF0 or NC_UDF1 |
| `dispatch_table` | `@@c.NC_Dispatch` | Pointer that gets pointer to dispatch table to use for this user format, or NULL if this user-defined format is not defined. Ignored if NULL. |
| `magic_number` | `@char` | Pointer that gets magic number used to identify file, if one has been set. Magic number will be of max size NC_MAX_MAGIC_NUMBER_LEN. Ignored if NULL. |

```c
EXTERNL int nc_inq_user_format ( int mode_flag , NC_Dispatch * * dispatch_table , char * magic_number )
```

Inquire about user-defined format.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid input.

**Call shape [`nc_inq_user_format`](../document.lm2#L71034):**

```lm2
document\netcdf\netcdf\nc_inq_user_format(input_mode_flag input_dispatch_table input_magic_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L203) · [netcdf.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L630)


<a id="method-capi_14dea96e40318c1c"></a>
## `nc_inq_user_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid |
| `name` | `@char` | The `object_name` will be copied here. \ref ignored_if_null. |
| `size` | `@size_t` | the (in-memory) size of the type in bytes will be copied here. VLEN type size is the size of nc_vlen_t. String size is returned as the size of a character pointer. The size may be used to malloc space for the data, no matter what the type. `ignored_if_null`. |
| `base_nc_typep` | `@c.nc_type` | The base type will be copied here for enum and VLEN types. `ignored_if_null`. |
| `nfieldsp` | `@size_t` | The number of fields will be copied here for enum and compound types. `ignored_if_null`. |
| `classp` | `@int` | Return the class of the user defined type, ::NC_VLEN, ::NC_OPAQUE, ::NC_ENUM, or ::NC_COMPOUND. `ignored_if_null`. |

```c
EXTERNL int nc_inq_user_type ( int ncid , nc_type xtype , char * name , size_t * size , nc_type * base_nc_typep , size_t * nfieldsp , int * classp )
```

Find out about a user defined type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_user_type`](../document.lm2#L65784):**

```lm2
document\netcdf\netcdf\nc_inq_user_type(input_ncid input_xtype input_name input_size input_base_nc_typep input_nfieldsp input_classp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dtype.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dtype.c#L110) · [netcdf.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L838) · [netcdf.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L840)


<a id="method-capi_a3cc35a377878e4b"></a>
## `nc_inq_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `name` | `@char` | Returned `object_name` of variable. \ref ignored_if_null. |
| `xtypep` | `@c.nc_type` | Pointer where typeid will be stored. `ignored_if_null`. |
| `ndimsp` | `@int` | Pointer where number of dimensions will be stored. `ignored_if_null`. |
| `dimidsp` | `@int` | Pointer where array of dimension IDs will be stored. `ignored_if_null`. |
| `nattsp` | `@int` | Pointer where number of attributes will be stored. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )
```

nc_inq_var_example_id_query_2 Example (find ID of a variable)

Here is an example using nc_inq_var() to find out about a variable named
rh in an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status
     int  ncid;
     int  rh_id;
     nc_type rh_type;
     int rh_ndims;
     int  rh_dimids[NC_MAX_VAR_DIMS];
     int rh_natts
        ...
     status = nc_open ("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_var (ncid, rh_id, 0, &rh_type, &rh_ndims, rh_dimids,
                          &rh_natts);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_var`](../document.lm2#L69950):**

```lm2
document\netcdf\netcdf\nc_inq_var(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L68) · [netcdf.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1246)


<a id="method-capi_2f6269c497998aeb"></a>
## `nc_inq_var_blosc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `hasfilterp` | `@int` | Pointer that gets a 0 if blosc is not in use for this var, and a 1 if it is. Ignored if NULL. |
| `subcompressorp` | `@unsigned` | Pointer that gets the subcompressor, if blosc is in use. Ignored if NULL. |
| `levelp` | `@unsigned` | Pointer that gets the level setting, if blosc is in use. Ignored if NULL. |
| `blocksizep` | `@unsigned` | Pointer that gets the block size, if blosc is in use. Ignored if NULL. |
| `addshufflep` | `@unsigned` | Pointer that gets non-zero value if shuffle is in use, if blosc is in use. Ignored if NULL. |

```c
EXTERNL int nc_inq_var_blosc ( int ncid , int varid , int * hasfilterp , unsigned * subcompressorp , unsigned * levelp , unsigned * blocksizep , unsigned * addshufflep )
```

Learn whether Blosc compression is on for a variable, and, if so, the settings.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_inq_var_blosc`](../document.lm2#L70322):**

```lm2
document\netcdf\netcdf\nc_inq_var_blosc(input_ncid input_varid input_hasfilterp input_subcompressorp input_levelp input_blocksizep input_addshufflep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L419) · [netcdf_filter.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L111)


<a id="method-capi_5483fdcc1e1f077c"></a>
## `nc_inq_var_bzip2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `hasfilterp` | `@int` | Pointer that gets a 0 if bzip2 is not in use for this var, and a 1 if it is. Ignored if NULL. |
| `levelp` | `@int` | Pointer that gets the level setting (from 1 to 9), if bzip2 is in use. Ignored if NULL. |

```c
EXTERNL int nc_inq_var_bzip2 ( int ncid , int varid , int * hasfilterp , int * levelp )
```

Learn whether bzip2 compression is on for a variable, and, if so, the level setting.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_inq_var_bzip2`](../document.lm2#L70196):**

```lm2
document\netcdf\netcdf\nc_inq_var_bzip2(input_ncid input_varid input_hasfilterp input_levelp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L254) · [netcdf_filter.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L104)


<a id="method-capi_7ab8a83265040399"></a>
## `nc_inq_var_chunking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `storagep` | `@int` | Address of returned storage property, returned as ::NC_CONTIGUOUS if this variable uses contiguous storage, ::NC_CHUNKED if it uses chunked storage, or ::NC_COMPACT for compact storage. `ignored_if_null`. |
| `chunksizesp` | `@size_t` | The chunksizes will be copied here. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_var_chunking ( int ncid , int varid , int * storagep , size_t * chunksizesp )
```

Inq chunking stuff for a var.

nc_inq_var_chunking_example Example

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ENOTVAR Invalid variable ID.

**Upstream example:**

```c
        printf("**** testing contiguous storage...");
        {
     #define NDIMS6 1
     #define DIM6_NAME "D5"
     #define VAR_NAME6 "V5"
     #define DIM6_LEN 100

           int dimids[NDIMS6], dimids_in[NDIMS6];
           int varid;
           int ndims, nvars, natts, unlimdimid;
           nc_type xtype_in;
           char name_in[NC_MAX_NAME + 1];
           int data[DIM6_LEN], data_in[DIM6_LEN];
           size_t chunksize_in[NDIMS6];
           int storage_in;
           int i, d;

           for (i = 0; i < DIM6_LEN; i++)
              data[i] = i;


           if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
           if (nc_def_dim(ncid, DIM6_NAME, DIM6_LEN, &dimids[0])) ERR;
           if (dimids[0] != 0) ERR;
           if (nc_def_var(ncid, VAR_NAME6, NC_INT, NDIMS6, dimids, &varid)) ERR;
           if (nc_def_var_chunking(ncid, varid, NC_CONTIGUOUS, NULL)) ERR;
           if (nc_put_var_int(ncid, varid, data)) ERR;


           if (nc_inq_var_chunking(ncid, 0, &storage_in, chunksize_in)) ERR;
           if (storage_in != NC_CONTIGUOUS) ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_var_chunking`](../document.lm2#L70296):**

```lm2
document\netcdf\netcdf\nc_inq_var_chunking(input_ncid input_varid input_storagep input_chunksizesp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L404) · [netcdf.h:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L992) · [netcdf.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L994)


<a id="method-capi_4962ac6426ecf82f"></a>
## `nc_inq_var_deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `shufflep` | `@int` | A 1 will be written here if the shuffle filter is turned on for this variable, and a 0 otherwise. `ignored_if_null`. |
| `deflatep` | `@int` | If this pointer is non-NULL, the nc_inq_var_deflate function will write a 1 if the deflate filter is turned on for this variable, and a 0 otherwise. `ignored_if_null`. |
| `deflate_levelp` | `@int` | If the deflate filter is in use for this variable, the deflate_level will be written here. If deflate is not in use, and deflate_levelp is provided, it will get a zero. (This behavior is expected by the Fortran APIs). `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_deflate ( int ncid , int varid , int * shufflep , int * deflatep , int * deflate_levelp )
```

Find out compression settings of a var.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_var_deflate`](../document.lm2#L70274):**

```lm2
document\netcdf\netcdf\nc_inq_var_deflate(input_ncid input_varid input_shufflep input_deflatep input_deflate_levelp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L258) · [netcdf.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L965) · [netcdf.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L967)


<a id="method-capi_b3efe86c7cca5d43"></a>
## `nc_inq_var_endian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `endianp` | `@int` | Storage which will get ::NC_ENDIAN_LITTLE if this variable is stored in little-endian format, ::NC_ENDIAN_BIG if it is stored in big-endian format, and ::NC_ENDIAN_NATIVE if the endianness is not set, and the variable is not created yet. |

```c
EXTERNL int nc_inq_var_endian ( int ncid , int varid , int * endianp )
```

Learn about the endianness of a variable.

**Result:** ::NC_NOERR No error.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_var_endian`](../document.lm2#L70077):**

```lm2
document\netcdf\netcdf\nc_inq_var_endian(input_ncid input_varid input_endianp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L561) · [netcdf.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1009) · [netcdf.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1011)


<a id="method-capi_e0465e3ca14fbd46"></a>
## `nc_inq_var_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `no_fill` | `@int` | Pointer to an integer which will get a 1 if no_fill mode is set for this variable. `ignored_if_null`. |
| `fill_valuep` | `@` | A pointer which will get the fill value for this variable. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_fill ( int ncid , int varid , int * no_fill , void * fill_valuep )
```

Inq fill value setting for a var.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_var_fill`](../document.lm2#L70160):**

```lm2
document\netcdf\netcdf\nc_inq_var_fill(input_ncid input_varid input_no_fill input_fill_valuep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L478) · [netcdf.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1001) · [netcdf.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1003)


<a id="method-capi_7d52961a8446bde3"></a>
## `nc_inq_var_filter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `idp` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Storage which will get the filter id; a return value of zero means variable has no filters. |
| `nparams` | `@size_t` | Storage which will get the number of parameters to the filter |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | Storage which will get associated parameters (call allocates and frees).  This is redundant over the multi-filter API, so it can be implemented in terms of those functions. |

```c
EXTERNL int nc_inq_var_filter ( int ncid , int varid , unsigned int * idp , size_t * nparams , unsigned int * params )
```

Learn about the first filter on a variable

Find the first filter (if any) associated with a variable.
Assumes HDF5 format using unsigned int.

**Result:** ::NC_NOERR No error.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_var_filter`](../document.lm2#L69577):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter(input_ncid input_varid input_idp input_nparams input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L139) · [netcdf.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1017) · [netcdf.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1019)


<a id="method-capi_98525674d546605c"></a>
## `nc_inq_var_filter_ids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `nfilters` | `@size_t` | Pointer that gets the number of filters; may be zero. |
| `filterids` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | return the filter ids (caller allocates) |

```c
EXTERNL int nc_inq_var_filter_ids ( int ncid , int varid , size_t * nfilters , unsigned int * filterids )
```

As is usual, it is expected that this will be called twice: once to get the number of filters, and then a second time to read the ids

Find the set of filters (if any) associated with a variable.
Assumes HDF5 format using unsigned ints.

**Result:** ::NC_NOERR No error.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_EBADID Bad ncid
::NC_ENOTVAR Invalid variable ID.
::NC_EINVAL Invalid arguments

**Call shape [`nc_inq_var_filter_ids`](../document.lm2#L70408):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter_ids(input_ncid input_varid input_nfilters input_filterids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L39) · [netcdf_filter.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L84) · [netcdf_filter.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L86)


<a id="method-capi_e797dd2c9b42b6b6"></a>
## `nc_inq_var_filter_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `id` | `unsigned` | The filter id of interest |
| `nparams` | `@size_t` | (Out) Storage which will get the number of parameters to the filter |
| `params` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | (Out) Storage which will get associated parameters. Note: the caller must allocate and free. |

```c
EXTERNL int nc_inq_var_filter_info ( int ncid , int varid , unsigned int id , size_t * nparams , unsigned int * params )
```

Learn about the filter with specified id wrt a variable

Find the param info about filter (if any)
associated with a variable and with specified id.
Assumes HDF5 format using unsigned ints.

**Result:** ::NC_NOERR No error.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ENOFILTER Specified filter not defined for this variable.

**Call shape [`nc_inq_var_filter_info`](../document.lm2#L70542):**

```lm2
document\netcdf\netcdf\nc_inq_var_filter_info(input_ncid input_varid input_id input_nparams input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L71) · [netcdf_filter.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L88) · [netcdf_filter.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L89)


<a id="method-capi_25fcc724a31ca07e"></a>
## `nc_inq_var_fletcher32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `fletcher32p` | `@int` | Will be set to ::NC_FLETCHER32 if the fletcher32 checksum filter is turned on for this variable, and ::NC_NOCHECKSUM if it is not. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_fletcher32 ( int ncid , int varid , int * fletcher32p )
```

Inquire about fletcher32 checksum for a var.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_var_fletcher32`](../document.lm2#L70095):**

```lm2
document\netcdf\netcdf\nc_inq_var_fletcher32(input_ncid input_varid input_fletcher32p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L357) · [netcdf.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L983) · [netcdf.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L985)


<a id="method-capi_0e1e778d135fb414"></a>
## `nc_inq_var_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. Must not be NC_GLOBAL. |
| `quantize_modep` | `@int` | Pointer that gets a 0 if quantization is not in use for this var, and a 1 if it is. Ignored if NULL. |
| `nsdp` | `@int` | Pointer that gets the NSD setting (from 1 to 15), if quantization is in use. Ignored if NULL. |

```c
EXTERNL int nc_inq_var_quantize ( int ncid , int varid , int * quantize_modep , int * nsdp )
```

Find out quantization settings of a var.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_inq_var_quantize`](../document.lm2#L70249):**

```lm2
document\netcdf\netcdf\nc_inq_var_quantize(input_ncid input_varid input_quantize_modep input_nsdp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L530) · [netcdf.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L955) · [netcdf.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L957)


<a id="method-capi_4ef6730158b17e47"></a>
## `nc_inq_var_szip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `options_maskp` | `@int` | The szip options mask will be copied to this pointer. Note that the HDF5 layer adds to the options_mask, so this value may be different from the value used when setting szip compression, however the bit set when setting szip compression will still be set in the options_maskp and can be checked for. If zero is returned, szip is not in use for this variable.`ignored_if_null`. |
| `pixels_per_blockp` | `@int` | The szip pixels per block will be copied here. The HDF5 layer may change this value, so this may not match the value passed in when setting szip compression. If zero is returned, szip is not in use for this variable. `ignored_if_null`. |

```c
EXTERNL int nc_inq_var_szip ( int ncid , int varid , int * options_maskp , int * pixels_per_blockp )
```

Find out szip settings of a var.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_EFILTER Filter error.

**Call shape [`nc_inq_var_szip`](../document.lm2#L70231):**

```lm2
document\netcdf\netcdf\nc_inq_var_szip(input_ncid input_varid input_options_maskp input_pixels_per_blockp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L687) · [netcdf.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L974) · [netcdf.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L976)


<a id="method-capi_33e3755842542838"></a>
## `nc_inq_var_zstandard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `varid` | `int` | Variable ID. |
| `hasfilterp` | `@int` | Pointer that gets a 0 if Zstandard is not in use for this var, and a 1 if it is. Ignored if NULL. |
| `levelp` | `@int` | Pointer that gets the level setting (from -131072 to 22), if Zstandard is in use. Ignored if NULL. |

```c
EXTERNL int nc_inq_var_zstandard ( int ncid , int varid , int * hasfilterp , int * levelp )
```

Learn whether Zstandard compression is on for a variable, and, if so, the level setting.

**Result:** 0 for success, error code otherwise.

since: 4.9.0

**Call shape [`nc_inq_var_zstandard`](../document.lm2#L70208):**

```lm2
document\netcdf\netcdf\nc_inq_var_zstandard(input_ncid input_varid input_hasfilterp input_levelp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfilter.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L331) · [netcdf_filter.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L108)


<a id="method-capi_d7116352207c3952"></a>
## `nc_inq_vardimid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `dimidsp` | `@int` | Pointer where array of dimension IDs will be stored. `ignored_if_null`. |

```c
EXTERNL int nc_inq_vardimid ( int ncid , int varid , int * dimidsp )
```

Learn the dimension IDs associated with a variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_vardimid`](../document.lm2#L70058):**

```lm2
document\netcdf\netcdf\nc_inq_vardimid(input_ncid input_varid input_dimidsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L207) · [netcdf.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1262)


<a id="method-capi_f5aee3a7923cf9c6"></a>
## `nc_inq_varid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Name of the variable. |
| `varidp` | `@int` | Pointer to location for returned variable ID.  \ref ignored_if_null. |

```c
EXTERNL int nc_inq_varid ( int ncid , const char * name , int * varidp )
```

nc_inq_varid_example_id_query Example (find ID of a variable)

Here is an example using nc_inq_varid to find out the ID of a variable
named rh in an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status, ncid, rh_id;
        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_inq_varid`](../document.lm2#L64987):**

```lm2
document\netcdf\netcdf\nc_inq_varid(input_ncid input_name input_varidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L22) · [netcdf.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1250)


<a id="method-capi_e6386adb2874c50f"></a>
## `nc_inq_varids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of the group in question. |
| `nvars` | `@int` | [out] Pointer to memory to hold the number of variables in the group in question. |
| `varids` | `@int` | [out] Pointer to memory to hold the variable ids contained by the group in question. |

```c
EXTERNL int nc_inq_varids ( int ncid , int * nvars , int * varids )
```

Get a list of ids for all the variables in a group.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_inq_varids`](../document.lm2#L70918):**

```lm2
document\netcdf\netcdf\nc_inq_varids(input_ncid input_nvars input_varids)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L197) · [netcdf.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L701) · [netcdf.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L703)


<a id="method-capi_5c55614b1020eda2"></a>
## `nc_inq_varname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `name` | `@char` | Returned variable name. The caller must allocate space for the returned name. The maximum length is ::NC_MAX_NAME. Ignored if NULL. |

```c
EXTERNL int nc_inq_varname ( int ncid , int varid , char * name )
```

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_varname`](../document.lm2#L69908):**

```lm2
document\netcdf\netcdf\nc_inq_varname(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L137) · [netcdf.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1253)


<a id="method-capi_1990d8bde4ea7808"></a>
## `nc_inq_varnatts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `nattsp` | `@int` | Pointer where number of attributes will be stored. `ignored_if_null`. |

```c
EXTERNL int nc_inq_varnatts ( int ncid , int varid , int * nattsp )
```

Learn how many attributes are associated with a variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_varnatts`](../document.lm2#L70124):**

```lm2
document\netcdf\netcdf\nc_inq_varnatts(input_ncid input_varid input_nattsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L231) · [netcdf.h:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1265)


<a id="method-capi_04ab56fc199fc37d"></a>
## `nc_inq_varndims`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `ndimsp` | `@int` | Pointer where number of dimensions will be stored. `ignored_if_null`. |

```c
EXTERNL int nc_inq_varndims ( int ncid , int varid , int * ndimsp )
```

Learn how many dimensions are associated with a variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_varndims`](../document.lm2#L70140):**

```lm2
document\netcdf\netcdf\nc_inq_varndims(input_ncid input_varid input_ndimsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L184) · [netcdf.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1259)


<a id="method-capi_0e95e65422892144"></a>
## `nc_inq_vartype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `xtypep` | `@c.nc_type` | Pointer where typeid will be stored. `ignored_if_null`. |

```c
EXTERNL int nc_inq_vartype ( int ncid , int varid , nc_type * xtypep )
```

Learn the type of a variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.

**Call shape [`nc_inq_vartype`](../document.lm2#L69845):**

```lm2
document\netcdf\netcdf\nc_inq_vartype(input_ncid input_varid input_xtypep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvarinq.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L162) · [netcdf.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1256)


<a id="method-capi_5960b084bdc24380"></a>
## `nc_inq_vlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The type of the VLEN to inquire about. |
| `name` | `@char` | `object_name` of the type. `ignored_if_null`. |
| `datum_sizep` | `@size_t` | A pointer to a size_t, this will get the size of one element of this vlen. `ignored_if_null`. |
| `base_nc_typep` | `@c.nc_type` | Pointer to get the base type of the VLEN. \ref ignored_if_null. |

```c
EXTERNL int nc_inq_vlen ( int ncid , nc_type xtype , char * name , size_t * datum_sizep , nc_type * base_nc_typep )
```

Find out about a vlen.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.

**Call shape [`nc_inq_vlen`](../document.lm2#L65712):**

```lm2
document\netcdf\netcdf\nc_inq_vlen(input_ncid input_xtype input_name input_datum_sizep input_base_nc_typep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L100) · [netcdf.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L824) · [netcdf.h:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L826)


<a id="method-capi_ddb5678aa282b3be"></a>
## `nc_insert_array_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The `object_name` of the new field. |
| `offset` | `size_t` | Offset in byte from the beginning of the compound type for this field. |
| `field_typeid` | `c.nc_type` | The type of the field to be inserted. |
| `ndims` | `int` | Number of dimensions in array. |
| `dim_sizes` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Array of dimension sizes. |

```c
EXTERNL int nc_insert_array_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid , int ndims , const int * dim_sizes )
```

Insert a named array into a compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_ESTRICTNC3 Attempting a netCDF-4 operation on a netCDF-3 file.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_insert_array_compound`](../document.lm2#L65272):**

```lm2
document\netcdf\netcdf\nc_insert_array_compound(input_ncid input_xtype input_name input_offset input_field_typeid input_ndims input_dim_sizes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L109) · [netcdf.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L739) · [netcdf.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L741)


<a id="method-capi_b55ba291b249d9c0"></a>
## `nc_insert_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | The typeid for this compound type, as returned by nc_def_compound(), or nc_inq_var(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The `object_name` of the new field. |
| `offset` | `size_t` | Offset in byte from the beginning of the compound type for this field. |
| `field_typeid` | `c.nc_type` | The type of the field to be inserted. |

```c
EXTERNL int nc_insert_compound ( int ncid , nc_type xtype , const char * name , size_t offset , nc_type field_typeid )
```

Insert a named field into a compound type.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_insert_compound`](../document.lm2#L65184):**

```lm2
document\netcdf\netcdf\nc_insert_compound(input_ncid input_xtype input_name input_offset input_field_typeid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dcompound.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcompound.c#L72) · [netcdf.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L734) · [netcdf.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L736)


<a id="method-capi_a4d3e31cc08e79af"></a>
## `nc_insert_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `xtype` | `c.nc_type` | Typeid of the enum type. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The identifier (`object_name`) of the new member. |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | The value that is to be associated with this member. |

```c
EXTERNL int nc_insert_enum ( int ncid , nc_type xtype , const char * name , const void * value )
```

Insert a named value into an enum type. The value must fit within the size of the enum type, the name size must be <= NC_MAX_NAME.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_ENAMEINUSE That name is in use.
::NC_EMAXNAME Name exceeds max length NC_MAX_NAME.
::NC_EBADNAME Name contains illegal characters.
::NC_EPERM Attempt to write to a read-only file.
::NC_ENOTINDEFINE Not in define mode.

**Call shape [`nc_insert_enum`](../document.lm2#L65223):**

```lm2
document\netcdf\netcdf\nc_insert_enum(input_ncid input_xtype input_name input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [denum.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/denum.c#L51) · [netcdf.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L860) · [netcdf.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L863)


<a id="method-capi_64d4f869fd1f1cf2"></a>
## `nc_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | File name for netCDF dataset to be opened. When the dataset is located on some remote server, then the path may be an OPeNDAP URL rather than a file path. |
| `mode` | `int` | The open mode flag may include NC_WRITE (for read/write access) and NC_SHARE (see below) and NC_DISKLESS (see below). |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored.  <h2>Open Mode</h2>  A zero value (or ::NC_NOWRITE) specifies the default behavior: open the dataset with read-only access, buffering and caching accesses for efficiency.  Otherwise, the open mode is ::NC_WRITE, ::NC_SHARE, or ::NC_WRITE\|::NC_SHARE. Setting the ::NC_WRITE flag opens the dataset with read-write access. ("Writing" means any kind of change to the dataset, including appending or changing data, adding or renaming dimensions, variables, and attributes, or deleting attributes.)  The NC_SHARE flag is only used for netCDF classic files. It is appropriate when one process may be writing the dataset and one or more other processes reading the dataset concurrently; it means that dataset accesses are not buffered and caching is limited. Since the buffering scheme is optimized for sequential access, programs that do not access data sequentially may see some performance improvement by setting the NC_SHARE flag.  This procedure may also be invoked with the NC_DISKLESS flag set in the omode argument if the file to be opened is a classic format file.  For nc_open(), this flag applies only to files in classic format.  If the file is of type NC_NETCDF4, then the NC_DISKLESS flag will be ignored.  If NC_DISKLESS is specified, then the whole file is read completely into memory. In effect this creates an in-memory cache of the file. If the omode flag also specifies NC_PERSIST, then the in-memory cache will be re-written to the disk file when nc_close() is called.  For some kinds of manipulations, having the in-memory cache can speed up file processing. But in simple cases, non-cached processing may actually be faster than using cached processing.  You will need to experiment to determine if the in-memory caching is worthwhile for your application.  Normally, NC_DISKLESS allocates space in the heap for storing the in-memory file. If, however, the ./configure flags --enable-mmap is used, and the additional omode flag NC_MMAP is specified, then the file will be opened using the operating system MMAP facility.  This flag only applies to files in classic format. Extended format (netcdf-4) files will ignore the NC_MMAP flag.  In most cases, using MMAP provides no advantage for just NC_DISKLESS. The one case where using MMAP is an advantage is when a file is to be opened and only a small portion of its data is to be read and/or written.  In this scenario, MMAP will cause only the accessed data to be retrieved from disk. Without MMAP, NC_DISKLESS will read the whole file into memory on nc_open. Thus, MMAP will provide some performance improvement in this case.  It is not necessary to pass any information about the format of the file being opened. The file type will be detected automatically by the netCDF library.  If a the path is a DAP URL, then the open mode is read-only. Setting NC_WRITE will be ignored.  As of version 4.3.1.2, multiple calls to nc_open with the same path will return the same ncid value. |

```c
EXTERNL int nc_open ( const char * path , int mode , int * ncidp )
```

Open an existing netCDF file.

This function opens an existing netCDF dataset for access. It
determines the underlying file format automatically. Use the same
call to open a netCDF classic or netCDF-4 file.

**Result:** ::NC_NOERR No error.
::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to open files.
::NC_ENFILE Too many files open
::NC_ENOMEM Out of memory.
::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4 files only.)

<h1>Examples</h1>

Here is an example using nc_open()to open an existing netCDF dataset
named foo.nc for read-only, non-shared access:

note: When opening a netCDF-4 file HDF5 error reporting is turned
off, if it is on. This doesn't stop the HDF5 error stack from
recording the errors, it simply stops their display to the user
through stderr.

nc_open()returns the value NC_NOERR if no errors
occurred. Otherwise, the returned status indicates an
error. Possible causes of errors include:

Note that nc_open(path,omode,ncidp) is equivalent to the invocation
of nc__open(path,omode,NC_SIZEHINT_DEFAULT,NULL,ncidp).

**Upstream example:**

```c
#include <netcdf.h>
  ...
int status = NC_NOERR;
int ncid;
  ...
status = nc_open("foo.nc", 0, &ncid);
if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_open`](../document.lm2#L64354):**

```lm2
document\netcdf\netcdf\nc_open(input_path input_mode input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L580) · [netcdf.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L660)


<a id="method-capi_20de77c96a571ac0"></a>
## `nc_open_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Must be non-null, but otherwise only used to set the dataset name. |
| `mode` | `int` | the open mode flags; Note that this procedure uses a limited set of flags because it forcibly sets NC_INMEMORY. |
| `size` | `size_t` | The length of the block of memory being passed. |
| `memory` | `@` | Pointer to the block of memory containing the contents of a netcdf file. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc_open_mem ( const char * path , int mode , size_t size , void * memory , int * ncidp )
```

Treat a memory block as a file; read-only

**Result:** ::NC_NOERR No error.

::NC_ENOMEM Out of memory.

::NC_EDISKLESS diskless io is not enabled for fails.

::NC_EINVAL, etc. other errors also returned by nc_open.

<h1>Examples</h1>

Here is an example using nc_open_mem() to open an existing netCDF dataset
named foo.nc for read-only, non-shared access. It differs from the nc_open()
example in that it assumes the contents of foo.nc have been read into memory.

**Upstream example:**

```c
    #include <netcdf.h>
    #include <netcdf_mem.h>
    ...
    int status = NC_NOERR;
    int ncid;
    size_t size;
    void* memory;
    ...
    size = <compute file size of foo.nc in bytes>;
    memory = malloc(size);
    ...
    status = nc_open_mem("foo.nc", 0, size, memory, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_open_mem`](../document.lm2#L64492):**

```lm2
document\netcdf\netcdf\nc_open_mem(input_path input_mode input_size input_memory input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L760) · [netcdf_mem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L33) · [netcdf_mem.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L34)


<a id="method-capi_84d78c272ed4270f"></a>
## `nc_open_memio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Must be non-null, but otherwise only used to set the dataset name. |
| `mode` | `int` | the open mode flags; Note that this procedure uses a limited set of flags because it forcibly sets NC_INMEMORY. |
| `info` | `@c.NC_memio` | controlling parameters |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored. |

```c
EXTERNL int nc_open_memio ( const char * path , int mode , NC_memio * info , int * ncidp )
```

Alternative to nc_open_mem with extended capabilities See docs/inmemory.md

**Result:** ::NC_NOERR No error.

::NC_ENOMEM Out of memory.

::NC_EDISKLESS diskless io is not enabled for fails.

::NC_EINVAL, etc. other errors also returned by nc_open.

<h1>Examples</h1>

Here is an example using nc_open_memio() to open an existing netCDF dataset
named foo.nc for read-only, non-shared access. It differs from the nc_open_mem()
example in that it uses a parameter block.

**Upstream example:**

```c
    #include <netcdf.h>
    #include <netcdf_mem.h>
    ...
    int status = NC_NOERR;
    int ncid;
    NC_memio params;
    ...
    params.size = <compute file size of foo.nc in bytes>;
    params.memory = malloc(size);
    params.flags = <see netcdf_mem.h>
    ...
    status = nc_open_memio("foo.nc", 0, &params, &ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_open_memio`](../document.lm2#L64254):**

```lm2
document\netcdf\netcdf\nc_open_memio(input_path input_mode input_info input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L822) · [netcdf_mem.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L38) · [netcdf_mem.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L41)


<a id="method-capi_6a678172f828ae2e"></a>
## `nc_open_par`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | File name for netCDF dataset to be opened. |
| `mode` | `int` | The open mode flag may be NC_WRITE (for read/write access) or NC_NOWRITE (for read-only access). |
| `comm` | `c.MPI_Comm` | the MPI communicator specifying the processes participating the parallel I/O to this file. |
| `info` | `c.MPI_Info` | MPI info object containing I/O hints or MPI_INFO_NULL. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored.  nc_open_par() returns the value NC_NOERR if no errors occurred. Otherwise, the returned status indicates an error. Possible causes of errors include: |

```c
EXTERNL int nc_open_par ( const char * path , int mode , MPI_Comm comm , MPI_Info info , int * ncidp )
```

Open a file and enable parallel I/O.

Open an existing netCDF file for parallel I/O.

This function opens an existing netCDF dataset for parallel I/O access. It
determines the underlying file format automatically. Use the same call to open
a netCDF classic, 64-bit offset, CDF-5, or netCDF-4 file.

Parallel I/O access is only available in library build which support
parallel I/O. To support parallel I/O, netCDF must be built with
netCDF-4 enabled (configure options --enable-netcdf-4 and --enable-parallel4)
and with a HDF5 library that supports parallel I/O, or with support for the
PnetCDF library via the --enable-pnetcdf option.
This function is collective, i.e. must be called by all MPI processes defined
in the MPI communicator, argument comm. In addition,
values of arguments of this function must be the same among all MPI processes.

It is not necessary to pass any information about the format of the
file being opened. The file type will be detected automatically by the
netCDF library.

As of version 4.3.1.2, multiple calls to nc_open_par() with the same
path will return the same ncid value.

**Result:** ::NC_NOERR No error.
::NC_ENOPAR Library was not built with parallel I/O features.
::NC_EPERM: Attempting to open a netCDF file where you do not have permission to write the file.
::NC_ENOTBUILT Library was not built with NETCDF4 or PnetCDF.
::NC_EINVAL Invalid parameters.
::NC_ENOTNC Not a netCDF file.
::NC_ENOMEM Out of memory.
::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
::NC_EDIMMETA Error in netCDF-4 dimension metadata (NetCDF-4 files only.)

<h1>Examples</h1>

Here is an example using nc_open_par() from examples/C/parallel_vara.c.

note: When opening a netCDF-4 file HDF5 error reporting is turned off,
if it is on. This doesn't stop the HDF5 error stack from recording the
errors, it simply stops their display to the user through stderr.

**Upstream example:**

```c
#include <mpi.h>
#include <netcdf.h>
#include <netcdf_par.h>
   ...
    int ncid, omode;
    char filename[128];
   ...
    omode = NC_NOWRITE;
    err = nc_open_par(filename, omode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_open_par`](../document.lm2#L64162):**

```lm2
document\netcdf\netcdf\nc_open_par(input_path input_mode input_comm input_info input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dparallel.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L135) · [netcdf_par.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L39) · [netcdf_par.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L41)


<a id="method-capi_173bc46b24a3d575"></a>
## `nc_open_par_fortran`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | File name for netCDF dataset to be opened. |
| `mode` | `int` | The open mode flag may be NC_WRITE (for read/write access) or NC_NOWRITE (for read-only access). |
| `comm` | `int` | the MPI communicator specifying the processes participating the parallel I/O to this file. |
| `info` | `int` | MPI info object containing I/O hints or MPI_INFO_NULL. |
| `ncidp` | `@int` | Pointer to location where returned netCDF ID is to be stored.  nc_open_par() returns the value NC_NOERR if no errors occurred. Otherwise, the returned status indicates an error. Possible causes of errors include: |

```c
EXTERNL int nc_open_par_fortran ( const char * path , int mode , int comm , int info , int * ncidp )
```

This is the same as nc_open_par(), but accepts the MPI comm/info as integers.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid parameters.
::NC_ENOTNC Not a netCDF file.
::NC_ENOMEM Out of memory.
::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
files only.)

**Call shape [`nc_open_par_fortran`](../document.lm2#L64232):**

```lm2
document\netcdf\netcdf\nc_open_par_fortran(input_path input_mode input_comm input_info input_ncidp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dparallel.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L228) · [netcdf_par.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L53)


<a id="method-capi_32e8f265188f9575"></a>
## `nc_plugin_path_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `@c.NCPluginList` | pointer to an NCPluginList object |

```c
EXTERNL int nc_plugin_path_get ( NCPluginList * dirs )
```

Return the current sequence of directories in the internal global plugin path list. Since this function does not modify the plugin path, it can be called at any time.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`nc_plugin_path_get`](../document.lm2#L71583):**

```lm2
document\netcdf\netcdf\nc_plugin_path_get(input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_filter.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L144) · [netcdf_filter.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L158)


<a id="method-capi_ddc57a2346b53e77"></a>
## `nc_plugin_path_ndirs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndirsp` | `@size_t` | length is returned here |

```c
EXTERNL int nc_plugin_path_ndirs ( size_t * ndirsp )
```

Return the length of the current sequence of directories in the internal global plugin path list.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`nc_plugin_path_ndirs`](../document.lm2#L71688):**

```lm2
document\netcdf\netcdf\nc_plugin_path_ndirs(input_ndirsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_filter.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L134) · [netcdf_filter.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L142)


<a id="method-capi_1de7e09f1ec9d46a"></a>
## `nc_plugin_path_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `@c.NCPluginList` | pointer to an NCPluginList object containing the number and vector of directory paths |

```c
EXTERNL int nc_plugin_path_set ( NCPluginList * dirs )
```

Empty the current internal path sequence and replace with the sequence of directories argument.

Using a paths argument of NULL or npaths argument of 0 will clear the set of plugin paths.

Empty the current internal path sequence
and replace with the sequence of directories argument.
Using a dirs->ndirs argument of 0 will clear the set of plugin dirs.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`nc_plugin_path_set`](../document.lm2#L71590):**

```lm2
document\netcdf\netcdf\nc_plugin_path_set(input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dplugins.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dplugins.c#L260) · [netcdf_filter.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L160) · [netcdf_filter.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L171)


<a id="method-capi_eebf060127c71c90"></a>
## `nc_put_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const void * op )
```

Write an attribute of any type.

nc_put_att_double_example Example

Here is an example using nc_put_att_double() to add a variable
attribute named valid_range for a netCDF variable named rh and
nc_put_att_text() to add a global attribute named title to an
existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     static double rh_range[] = {0.0, 100.0};
     static char title[] = "example netCDF dataset";
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_put_att_double (ncid, rh_id, "valid_range",
                                 NC_DOUBLE, 2, rh_range);
     if (status != NC_NOERR) handle_error(status);
     status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                               strlen(title), title)
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_put_att`](../document.lm2#L66250):**

```lm2
document\netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L163) · [netcdf.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L843) · [netcdf.h:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L845)


<a id="method-capi_dfbd7069f7a99e8a"></a>
## `nc_put_att_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_double ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const double * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_double`](../document.lm2#L65937):**

```lm2
document\netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L436) · [netcdf.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1202)


<a id="method-capi_66a0407552c51613"></a>
## `nc_put_att_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_float ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const float * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_float`](../document.lm2#L66010):**

```lm2
document\netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L402) · [netcdf.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1195)


<a id="method-capi_7ee46ba28cc7dcb6"></a>
## `nc_put_att_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_int ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const int * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_int`](../document.lm2#L66273):**

```lm2
document\netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L334) · [netcdf.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1181)


<a id="method-capi_605c14f0ea21384e"></a>
## `nc_put_att_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_long ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_long`](../document.lm2#L66076):**

```lm2
document\netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L368) · [netcdf.h:1188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1188)


<a id="method-capi_983b6ea09ddacccb"></a>
## `nc_put_att_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_longlong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const long long * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_longlong`](../document.lm2#L66447):**

```lm2
document\netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L572) · [netcdf.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1223)


<a id="method-capi_036eaa37e78da882"></a>
## `nc_put_att_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_schar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const signed char * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_schar`](../document.lm2#L65987):**

```lm2
document\netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L232) · [netcdf.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1167)


<a id="method-capi_f20388807a49f1ee"></a>
## `nc_put_att_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_short ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const short * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_short`](../document.lm2#L66379):**

```lm2
document\netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L300) · [netcdf.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1174)


<a id="method-capi_aa640125aac65fd6"></a>
## `nc_put_att_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_string ( int ncid , int varid , const char * name , size_t len , const char * * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_string`](../document.lm2#L66317):**

```lm2
document\netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L48) · [netcdf.h:1153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1153)


<a id="method-capi_090a6d7088166c4a"></a>
## `nc_put_att_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `len` | `size_t` | The length of the text array. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Pointer to the start of the character array. |

```c
EXTERNL int nc_put_att_text ( int ncid , int varid , const char * name , size_t len , const char * op )
```

Begin {put,get}_att

nc_put_att_text_example Example

Here is an example using nc_put_att_double() to add a variable
attribute named valid_range for a netCDF variable named rh and
nc_put_att_text() to add a global attribute named title to an
existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
     static double rh_range[] = {0.0, 100.0};
     static char title[] = "example netCDF dataset";
        ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_put_att_double (ncid, rh_id, "valid_range",
                                 NC_DOUBLE, 2, rh_range);
     if (status != NC_NOERR) handle_error(status);
     status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                               strlen(title), title)
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_put_att_text`](../document.lm2#L66226):**

```lm2
document\netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L85) · [netcdf.h:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1144) · [netcdf.h:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1146)


<a id="method-capi_7b5964304d38f6c4"></a>
## `nc_put_att_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_ubyte ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )
```

Begin Deprecated, same as functions with "_ubyte" replaced by "_uchar"

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_ubyte`](../document.lm2#L66191):**

```lm2
document\netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L470) · [netcdf.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1901) · [netcdf.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1903)


<a id="method-capi_329fa4ee191b3574"></a>
## `nc_put_att_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_uchar ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned char * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_uchar`](../document.lm2#L66204):**

```lm2
document\netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L266) · [netcdf.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1160)


<a id="method-capi_87a553618a5233ab"></a>
## `nc_put_att_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_uint ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned int * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_uint`](../document.lm2#L66053):**

```lm2
document\netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L538) · [netcdf.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1216)


<a id="method-capi_6890c5a73bcbb01a"></a>
## `nc_put_att_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_ulonglong ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned long long * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_ulonglong`](../document.lm2#L66137):**

```lm2
document\netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L607) · [netcdf.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1230)


<a id="method-capi_0f56d712779c364d"></a>
## `nc_put_att_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF file or group ID. |
| `varid` | `int` | Variable ID, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `xtype` | `c.nc_type` | The type of attribute to write. Data will be converted to this type. |
| `len` | `size_t` | Number of values provided for the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | Pointer to one or more values. |

```c
EXTERNL int nc_put_att_ushort ( int ncid , int varid , const char * name , nc_type xtype , size_t len , const unsigned short * op )
```

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid or global _FillValue.
::NC_ENOTVAR Couldn't find varid.
::NC_EBADTYPE Fill value and var must be same type.
::NC_ENOMEM Out of memory
::NC_ELATEFILL Too late to set fill value.

**Call shape [`nc_put_att_ushort`](../document.lm2#L66296):**

```lm2
document\netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dattput.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L504) · [netcdf.h:1209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1209)


<a id="method-capi_fbb74916c051a8c7"></a>
## `nc_put_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var ( int ncid , int varid , const void * op )
```

Write entire var of any type.

**Native result:** `int`.

**Call shape [`nc_put_var`](../document.lm2#L69465):**

```lm2
document\netcdf\netcdf\nc_put_var(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L896) · [netcdf.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L898) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0e65af8e3e8bb5d8"></a>
## `nc_put_var1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1 ( int ncid , int varid , const size_t * indexp , const void * op )
```

Write one value.

**Native result:** `int`.

**Call shape [`nc_put_var1`](../document.lm2#L67344):**

```lm2
document\netcdf\netcdf\nc_put_var1(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L904) · [netcdf.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L906) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_26c7b209d53cd3a6"></a>
## `nc_put_var1_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_double ( int ncid , int varid , const size_t * indexp , const double * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_double`](../document.lm2#L69179):**

```lm2
document\netcdf\netcdf\nc_put_var1_double(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1330) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_0f3fb3be19ae7fba"></a>
## `nc_put_var1_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_float ( int ncid , int varid , const size_t * indexp , const float * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_float`](../document.lm2#L69237):**

```lm2
document\netcdf\netcdf\nc_put_var1_float(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1324) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7a60a4a0c99ebb1a"></a>
## `nc_put_var1_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_int ( int ncid , int varid , const size_t * indexp , const int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_int`](../document.lm2#L68698):**

```lm2
document\netcdf\netcdf\nc_put_var1_int(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1312) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_79325b498fb649ac"></a>
## `nc_put_var1_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_long ( int ncid , int varid , const size_t * indexp , const long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_long`](../document.lm2#L68930):**

```lm2
document\netcdf\netcdf\nc_put_var1_long(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1318) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f36296f0dde88893"></a>
## `nc_put_var1_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_longlong ( int ncid , int varid , const size_t * indexp , const long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_longlong`](../document.lm2#L68638):**

```lm2
document\netcdf\netcdf\nc_put_var1_longlong(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1352) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_72469a1f8411edef"></a>
## `nc_put_var1_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_schar ( int ncid , int varid , const size_t * indexp , const signed char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_schar`](../document.lm2#L68580):**

```lm2
document\netcdf\netcdf\nc_put_var1_schar(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1296) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9d02c41003ebfc26"></a>
## `nc_put_var1_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_short ( int ncid , int varid , const size_t * indexp , const short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_short`](../document.lm2#L68898):**

```lm2
document\netcdf\netcdf\nc_put_var1_short(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1304) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e498384723b9fabe"></a>
## `nc_put_var1_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_string ( int ncid , int varid , const size_t * indexp , const char * * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_string`](../document.lm2#L69253):**

```lm2
document\netcdf\netcdf\nc_put_var1_string(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1368) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7ef2193a767e418f"></a>
## `nc_put_var1_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_text ( int ncid , int varid , const size_t * indexp , const char * op )
```

Begin {put,get}_var1

**Native result:** `int`.

**Call shape [`nc_put_var1_text`](../document.lm2#L68274):**

```lm2
document\netcdf\netcdf\nc_put_var1_text(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1279) · [netcdf.h:1282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1282) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ad25bf415c38d35c"></a>
## `nc_put_var1_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_ubyte ( int ncid , int varid , const size_t * indexp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_ubyte`](../document.lm2#L67404):**

```lm2
document\netcdf\netcdf\nc_put_var1_ubyte(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1909) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c44ce604ae02b3f0"></a>
## `nc_put_var1_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_uchar ( int ncid , int varid , const size_t * indexp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_uchar`](../document.lm2#L67412):**

```lm2
document\netcdf\netcdf\nc_put_var1_uchar(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1288) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_fd5505d3f5ae778d"></a>
## `nc_put_var1_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_uint ( int ncid , int varid , const size_t * indexp , const unsigned int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_uint`](../document.lm2#L68914):**

```lm2
document\netcdf\netcdf\nc_put_var1_uint(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1344) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_167dbf546830a2aa"></a>
## `nc_put_var1_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_ulonglong ( int ncid , int varid , const size_t * indexp , const unsigned long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_ulonglong`](../document.lm2#L68155):**

```lm2
document\netcdf\netcdf\nc_put_var1_ulonglong(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1360) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1be12ab7e20fbbab"></a>
## `nc_put_var1_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based coordinates of the single element; one index per variable dimension, in declaration order. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var1_ushort ( int ncid , int varid , const size_t * indexp , const unsigned short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var1_ushort`](../document.lm2#L68090):**

```lm2
document\netcdf\netcdf\nc_put_var1_ushort(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1336) · [netcdf.m4:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1277) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1242e5a89d5a12ff"></a>
## `nc_put_var_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_double ( int ncid , int varid , const double * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_double`](../document.lm2#L66854):**

```lm2
document\netcdf\netcdf\nc_put_var_double(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1794) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c0b6619bd583fc5b"></a>
## `nc_put_var_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_float ( int ncid , int varid , const float * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_float`](../document.lm2#L66868):**

```lm2
document\netcdf\netcdf\nc_put_var_float(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1788) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2efa108038890ad2"></a>
## `nc_put_var_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_int ( int ncid , int varid , const int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_int`](../document.lm2#L66882):**

```lm2
document\netcdf\netcdf\nc_put_var_int(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1776) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ecc50dd14c949114"></a>
## `nc_put_var_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_long ( int ncid , int varid , const long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_long`](../document.lm2#L67039):**

```lm2
document\netcdf\netcdf\nc_put_var_long(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1782) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7006effbc3cf1be1"></a>
## `nc_put_var_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_longlong ( int ncid , int varid , const long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_longlong`](../document.lm2#L67070):**

```lm2
document\netcdf\netcdf\nc_put_var_longlong(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1812) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_475a97cb4a6fdeaa"></a>
## `nc_put_var_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_schar ( int ncid , int varid , const signed char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_schar`](../document.lm2#L67098):**

```lm2
document\netcdf\netcdf\nc_put_var_schar(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1764) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ac76c64d3b9296dd"></a>
## `nc_put_var_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_short ( int ncid , int varid , const short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_short`](../document.lm2#L67084):**

```lm2
document\netcdf\netcdf\nc_put_var_short(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1770) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f740ee1176140d21"></a>
## `nc_put_var_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_string ( int ncid , int varid , const char * * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_string`](../document.lm2#L66840):**

```lm2
document\netcdf\netcdf\nc_put_var_string(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1824) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5890863367ed3b36"></a>
## `nc_put_var_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_text ( int ncid , int varid , const char * op )
```

Begin {put,get}_var

**Native result:** `int`.

**Call shape [`nc_put_var_text`](../document.lm2#L66568):**

```lm2
document\netcdf\netcdf\nc_put_var_text(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1749) · [netcdf.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1752) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c8b8bccd2667545f"></a>
## `nc_put_var_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_ubyte ( int ncid , int varid , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_ubyte`](../document.lm2#L69401):**

```lm2
document\netcdf\netcdf\nc_put_var_ubyte(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1937) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_35f6559489961d68"></a>
## `nc_put_var_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_uchar ( int ncid , int varid , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_uchar`](../document.lm2#L69408):**

```lm2
document\netcdf\netcdf\nc_put_var_uchar(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1758) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_090f058fefb61fd2"></a>
## `nc_put_var_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_uint ( int ncid , int varid , const unsigned int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_uint`](../document.lm2#L69422):**

```lm2
document\netcdf\netcdf\nc_put_var_uint(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1806) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ec372efccb0ca21b"></a>
## `nc_put_var_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_ulonglong ( int ncid , int varid , const unsigned long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_ulonglong`](../document.lm2#L69436):**

```lm2
document\netcdf\netcdf\nc_put_var_ulonglong(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1818) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b4c06a52b498625a"></a>
## `nc_put_var_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_var_ushort ( int ncid , int varid , const unsigned short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_var_ushort`](../document.lm2#L69450):**

```lm2
document\netcdf\netcdf\nc_put_var_ushort(input_ncid input_varid input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1800) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_c839cd27849faf59"></a>
## `nc_put_vara`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara ( int ncid , int varid , const size_t * startp , const size_t * countp , const void * op )
```

Write an array of values.

**Native result:** `int`.

**Call shape [`nc_put_vara`](../document.lm2#L67449):**

```lm2
document\netcdf\netcdf\nc_put_vara(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L913) · [netcdf.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L915) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_db39e07f68c68dfa"></a>
## `nc_put_vara_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const double * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_double`](../document.lm2#L68990):**

```lm2
document\netcdf\netcdf\nc_put_vara_double(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1435) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_2879f84372d9381a"></a>
## `nc_put_vara_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const float * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_float`](../document.lm2#L68257):**

```lm2
document\netcdf\netcdf\nc_put_vara_float(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1427) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_41e96f4e4d6a1f0c"></a>
## `nc_put_vara_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_int`](../document.lm2#L67430):**

```lm2
document\netcdf\netcdf\nc_put_vara_int(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1411) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_37698ac5061b2777"></a>
## `nc_put_vara_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_long`](../document.lm2#L68448):**

```lm2
document\netcdf\netcdf\nc_put_vara_long(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1419) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_bdcb7fab8a1299e1"></a>
## `nc_put_vara_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_longlong`](../document.lm2#L68506):**

```lm2
document\netcdf\netcdf\nc_put_vara_longlong(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1459) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_580e5594aefd24d9"></a>
## `nc_put_vara_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const signed char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_schar`](../document.lm2#L67327):**

```lm2
document\netcdf\netcdf\nc_put_vara_schar(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1395) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_04cf3ef355159d95"></a>
## `nc_put_vara_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_short`](../document.lm2#L69061):**

```lm2
document\netcdf\netcdf\nc_put_vara_short(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1403) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_07f58ba0a17c0142"></a>
## `nc_put_vara_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_string`](../document.lm2#L69163):**

```lm2
document\netcdf\netcdf\nc_put_vara_string(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1475) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e759c4be5d2e7508"></a>
## `nc_put_vara_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const char * op )
```

Begin {put,get}_vara

**Native result:** `int`.

**Call shape [`nc_put_vara_text`](../document.lm2#L67721):**

```lm2
document\netcdf\netcdf\nc_put_vara_text(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1376) · [netcdf.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1379) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_63fc7bedf91e7e6d"></a>
## `nc_put_vara_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_ubyte`](../document.lm2#L68130):**

```lm2
document\netcdf\netcdf\nc_put_vara_ubyte(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1915) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7456a781804fc3fe"></a>
## `nc_put_vara_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_uchar`](../document.lm2#L68139):**

```lm2
document\netcdf\netcdf\nc_put_vara_uchar(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1387) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e79a39c52e3c98a4"></a>
## `nc_put_vara_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_uint`](../document.lm2#L67497):**

```lm2
document\netcdf\netcdf\nc_put_vara_uint(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1451) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_16f535464358e122"></a>
## `nc_put_vara_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_ulonglong`](../document.lm2#L68406):**

```lm2
document\netcdf\netcdf\nc_put_vara_ulonglong(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1467) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_3c567c40cf6750d0"></a>
## `nc_put_vara_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vara_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const unsigned short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vara_ushort`](../document.lm2#L67558):**

```lm2
document\netcdf\netcdf\nc_put_vara_ushort(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1443) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_6d48329350e69b9e"></a>
## `nc_put_varm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const void * op )
```

Write mapped slices of an array of values.

**Native result:** `int`.

**Call shape [`nc_put_varm`](../document.lm2#L67540):**

```lm2
document\netcdf\netcdf\nc_put_varm(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L935) · [netcdf.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L937) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1427550fef33cabf"></a>
## `nc_put_varm_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const double * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_double`](../document.lm2#L67702):**

```lm2
document\netcdf\netcdf\nc_put_varm_double(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1689) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_524bf85180a8e6d4"></a>
## `nc_put_varm_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const float * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_float`](../document.lm2#L67269):**

```lm2
document\netcdf\netcdf\nc_put_varm_float(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1679) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_60016076b4bbc8a6"></a>
## `nc_put_varm_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_int`](../document.lm2#L68112):**

```lm2
document\netcdf\netcdf\nc_put_varm_int(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1659) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ffb52f692b54d4e0"></a>
## `nc_put_varm_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_long`](../document.lm2#L68195):**

```lm2
document\netcdf\netcdf\nc_put_varm_long(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1669) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_58d8832afaedb96f"></a>
## `nc_put_varm_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_longlong`](../document.lm2#L69201):**

```lm2
document\netcdf\netcdf\nc_put_varm_longlong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1719) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_175f4b593dea77ad"></a>
## `nc_put_varm_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const signed char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_schar`](../document.lm2#L67961):**

```lm2
document\netcdf\netcdf\nc_put_varm_schar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1639) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_31ae203d94245f99"></a>
## `nc_put_varm_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_short`](../document.lm2#L69145):**

```lm2
document\netcdf\netcdf\nc_put_varm_short(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1649) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e6e62221957414c9"></a>
## `nc_put_varm_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_string`](../document.lm2#L68564):**

```lm2
document\netcdf\netcdf\nc_put_varm_string(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1739) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_54c7354e2366437e"></a>
## `nc_put_varm_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const char * op )
```

Begin {put,get}_varm

**Native result:** `int`.

**Call shape [`nc_put_varm_text`](../document.lm2#L68370):**

```lm2
document\netcdf\netcdf\nc_put_varm_text(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1616) · [netcdf.h:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1619) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_85a7c08085c194a3"></a>
## `nc_put_varm_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_ubyte`](../document.lm2#L67983):**

```lm2
document\netcdf\netcdf\nc_put_varm_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1929) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_f84c178b3dcc7273"></a>
## `nc_put_varm_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_uchar`](../document.lm2#L67994):**

```lm2
document\netcdf\netcdf\nc_put_varm_uchar(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1629) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4561601d1b3a8a95"></a>
## `nc_put_varm_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_uint`](../document.lm2#L69123):**

```lm2
document\netcdf\netcdf\nc_put_varm_uint(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1709) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_260a51b0ca474002"></a>
## `nc_put_varm_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_ulonglong`](../document.lm2#L69311):**

```lm2
document\netcdf\netcdf\nc_put_varm_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1729) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_9e1dcccbf8c75443"></a>
## `nc_put_varm_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_varm_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const ptrdiff_t * imapp , const unsigned short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_varm_ushort`](../document.lm2#L67784):**

```lm2
document\netcdf\netcdf\nc_put_varm_ushort(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1699) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [netcdf.m4:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1321) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_cbe044c35f1a5049"></a>
## `nc_put_vars`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const void * op )
```

Write slices of an array of values.

**Native result:** `int`.

**Call shape [`nc_put_vars`](../document.lm2#L68331):**

```lm2
document\netcdf\netcdf\nc_put_vars(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L923) · [netcdf.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L925) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5d4cd1806a999c41"></a>
## `nc_put_vars_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_double_011f4caa1d` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_double ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const double * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_double`](../document.lm2#L67874):**

```lm2
document\netcdf\netcdf\nc_put_vars_double(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1556) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_1679ba527cf90511"></a>
## `nc_put_vars_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_float_3b54b1c449` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_float ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const float * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_float`](../document.lm2#L69371):**

```lm2
document\netcdf\netcdf\nc_put_vars_float(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1546) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5eed9b0e07b8eebc"></a>
## `nc_put_vars_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_int ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_int`](../document.lm2#L68842):**

```lm2
document\netcdf\netcdf\nc_put_vars_int(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1526) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_785bd341612e8110"></a>
## `nc_put_vars_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_long ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_long`](../document.lm2#L68074):**

```lm2
document\netcdf\netcdf\nc_put_vars_long(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1536) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_4a27ddb5070b4ab1"></a>
## `nc_put_vars_longlong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_long_long_b4dfb5a45e` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_longlong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_longlong`](../document.lm2#L69081):**

```lm2
document\netcdf\netcdf\nc_put_vars_longlong(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1586) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_55a7138402b39aed"></a>
## `nc_put_vars_schar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_signed_char_489697e86b` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_schar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const signed char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_schar`](../document.lm2#L69273):**

```lm2
document\netcdf\netcdf\nc_put_vars_schar(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1506) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_37079110469ab295"></a>
## `nc_put_vars_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_short_c7d8b7e483` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_short ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_short`](../document.lm2#L68488):**

```lm2
document\netcdf\netcdf\nc_put_vars_short(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1516) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ab2d03b39bb6276f"></a>
## `nc_put_vars_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_4b16b8ceca` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_string ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_string`](../document.lm2#L69010):**

```lm2
document\netcdf\netcdf\nc_put_vars_string(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1606) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_e7f60fbf9747d967"></a>
## `nc_put_vars_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_text ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const char * op )
```

Begin {put,get}_vars

**Native result:** `int`.

**Call shape [`nc_put_vars_text`](../document.lm2#L68719):**

```lm2
document\netcdf\netcdf\nc_put_vars_text(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1483) · [netcdf.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1486) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_b4e6abba1cea451b"></a>
## `nc_put_vars_ubyte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_ubyte ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_ubyte`](../document.lm2#L67469):**

```lm2
document\netcdf\netcdf\nc_put_vars_ubyte(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1921) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_ab18b33c1b4f2f53"></a>
## `nc_put_vars_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_char_0af59b7ff1` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_uchar ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned char * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_uchar`](../document.lm2#L67479):**

```lm2
document\netcdf\netcdf\nc_put_vars_uchar(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1496) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_18b6ad228f421465"></a>
## `nc_put_vars_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_int_eda2b94292` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_uint ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned int * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_uint`](../document.lm2#L68468):**

```lm2
document\netcdf\netcdf\nc_put_vars_uint(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1576) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_7ade7ed717bf1a98"></a>
## `nc_put_vars_ulonglong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_long_long_07a536344c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_ulonglong ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned long long * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_ulonglong`](../document.lm2#L67517):**

```lm2
document\netcdf\netcdf\nc_put_vars_ulonglong(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1596) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_5a559ab4e30553f6"></a>
## `nc_put_vars_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] ID of the open netCDF dataset or group containing the variable. |
| `varid` | `int` | [in] ID of the variable within that netCDF dataset or group. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Zero-based starting coordinates of the selected array section, one per variable dimension. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_size_t_e610552e7d` | [in] Number of selected elements along each variable dimension, in the same order as startp. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_ptrdiff_t_b1a6b295a8` | [in] Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_unsigned_short_22672fa00c` | [in] Input buffer containing the variable values to write for the selected elements. |

```c
EXTERNL int nc_put_vars_ushort ( int ncid , int varid , const size_t * startp , const size_t * countp , const ptrdiff_t * stridep , const unsigned short * op )
```

**Native result:** `int`.

**Call shape [`nc_put_vars_ushort`](../document.lm2#L68542):**

```lm2
document\netcdf\netcdf\nc_put_vars_ushort(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1566) · [netcdf.m4:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1298) · [dvarget.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarget.c#L113) · [dvarput.c:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarput.c#L922) · [netcdf.m4:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1286) · [netcdf.m4:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1310) · [netcdf.m4:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/docs/netcdf.m4#L1260)


<a id="method-capi_d846a8435725ec33"></a>
## `nc_put_vlen_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | `ncid` |
| `typeid1` | `int` | Typeid of the VLEN. |
| `vlen_element` | `@` | Pointer to the element of the VLEN. |
| `len` | `size_t` | Length of the VLEN element. |
| `data` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | VLEN data. |

```c
EXTERNL int nc_put_vlen_element ( int ncid , int typeid1 , void * vlen_element , size_t len , const void * data )
```

Put or get one element in a vlen array.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad `ncid`.
::NC_EBADTYPE Bad type id.
::NC_ENOTNC4 Not a netCDF-4 file, or classic model enabled.
::NC_EHDFERR An error was reported by the HDF5 layer.
::NC_EPERM Attempt to write to a read-only file.

**Call shape [`nc_put_vlen_element`](../document.lm2#L69814):**

```lm2
document\netcdf\netcdf\nc_put_vlen_element(input_ncid input_typeid1 input_vlen_element input_len input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvlen.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvlen.c#L130) · [netcdf.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L829) · [netcdf.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L831)


<a id="method-capi_d543c83e660c4612"></a>
## `nc_rc_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | table entry key field |

```c
EXTERNL char * nc_rc_get ( const char * key )
```

Get the value corresponding to key | return NULL; caller frees result

The most common case is to get the most general value for a key,
where most general means that the urlpath and hostport are null
So this function returns the value associated with the key
where the .rc entry has the simple form "key=value".
If that entry is not found, then return NULL.

**Result:** value matching the key -- caller frees
NULL if no entry of the form key=value exists

**Call shape [`nc_rc_get`](../document.lm2#L63561):**

```lm2
document\netcdf\netcdf\nc_rc_get(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [drc.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L67) · [netcdf.h:2169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2169) · [netcdf.h:2170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2170)


<a id="method-capi_6f80f1824e2da9bf"></a>
## `nc_rc_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int nc_rc_set ( const char * key , const char * value )
```

Set/overwrite the value corresponding to key

Set simple key=value in .rc table.
Will overwrite any existing value.

**Result:** NC_NOERR if success
NC_EINVAL if fail

**Call shape [`nc_rc_set`](../document.lm2#L63574):**

```lm2
document\netcdf\netcdf\nc_rc_set(input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [drc.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L96) · [netcdf.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2172) · [netcdf.h:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2173)


<a id="method-capi_bfa47070e49547bd"></a>
## `nc_reclaim_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | root id |
| `xtypeid` | `c.nc_type` | type id |
| `memory` | `@` | ptr to top-level memory to reclaim |
| `nelems` | `size_t` | number of instances of the type in memory block |

```c
EXTERNL int nc_reclaim_data ( int ncid , nc_type xtypeid , void * memory , size_t nelems )
```

Reclaim an array of instances of an arbitrary type. This function is intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This function recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

WARNING: nc_reclaim_data does not reclaim the top-level
memory because we do not know how it was allocated.  However
nc_reclaim_data_all does attempt to reclaim top-level memory.

WARNING: all data blocks below the top-level (e.g. string
instances) will be reclaimed, so do not call if there is any
static data in the instance.

Should work for any netcdf format.

**Result:** error code

**Call shape [`nc_reclaim_data`](../document.lm2#L65578):**

```lm2
document\netcdf\netcdf\nc_reclaim_data(input_ncid input_xtypeid input_memory input_nelems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dinstance.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L63) · [netcdf.h:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1862) · [netcdf.h:1880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1880)


<a id="method-capi_91b18bd7ff0dbd57"></a>
## `nc_reclaim_data_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | root id |
| `xtypeid` | `c.nc_type` | — |
| `memory` | `@` | ptr to top-level memory to reclaim |
| `nelems` | `size_t` | number of instances of the type in memory block |

```c
EXTERNL int nc_reclaim_data_all ( int ncid , nc_type xtypeid , void * memory , size_t nelems )
```

**Result:** error code

**Call shape [`nc_reclaim_data_all`](../document.lm2#L65587):**

```lm2
document\netcdf\netcdf\nc_reclaim_data_all(input_ncid input_xtypeid input_memory input_nelems)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dinstance.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dinstance.c#L129) · [netcdf.h:1881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1881)


<a id="method-capi_c6b88487eb0d176d"></a>
## `nc_redef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |

```c
EXTERNL int nc_redef ( int ncid )
```

**Result:** ::NC_NOERR No error.

::NC_EBADID Bad ncid.

::NC_EBADGRPID The ncid must refer to the root group of the
file, that is, the group returned by nc_open() or nc_create().

::NC_EINDEFINE Already in define mode.

::NC_EPERM File is read-only.

<h1>Example</h1>

Here is an example using nc_redef to open an existing netCDF dataset
named foo.nc and put it into define mode:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int status = NC_NOERR;
    int ncid;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);
    ...
    status = nc_redef(ncid);
    if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_redef`](../document.lm2#L63761):**

```lm2
document\netcdf\netcdf\nc_redef(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L944) · [netcdf.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1049)


<a id="method-capi_dafab09c9d2a89fb"></a>
## `nc_rename_att`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID of the attribute's variable, or ::NC_GLOBAL for a global attribute. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | Attribute `object_name`. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | The new attribute `object_name`.  <h1>Example</h1>  Here is an example using nc_rename_att() to rename the variable attribute units to Units for a variable rh in an existing netCDF dataset named foo.nc: |

```c
EXTERNL int nc_rename_att ( int ncid , int varid , const char * name , const char * newname )
```

Rename an attribute.

The function nc_rename_att() changes the name of an attribute. In
classic formats, if the new name is longer than the original name,
the netCDF dataset must be in define mode. In netCDF-4/HDF5 files,
attributes may be renamed at any time. You cannot rename an
attribute to have the same name as another attribute of the same
variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Bad varid.
::NC_EBADNAME Bad name.
::NC_EMAXNAME New name too long.
::NC_EINVAL Name or new name not provided.
::NC_ENAMEINUSE Name already in use.
::NC_EPERM File was opened read only.
::NC_ENOTINDEFINE File is not in define mode.
::NC_ENOTATT Attribute not found.
::NC_EHDFERR Failure at HDF5 layer.
::NC_ENOMEM Out of memory.

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     int  status;
     int  ncid;
     int  rh_id;
        ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_inq_varid (ncid, "rh", &rh_id);
     if (status != NC_NOERR) handle_error(status);
        ...
     status = nc_rename_att(ncid, rh_id, "units", "Units");
     if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_rename_att`](../document.lm2#L65905):**

```lm2
document\netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [datt.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L56) · [netcdf.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1138)


<a id="method-capi_340875e933582206"></a>
## `nc_rename_dim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `dimid` | `int` | Dimension ID, from a previous call to nc_inq_dimid() or nc_def_dim(). |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | New name for dimension. Must be a null-terminated string with length less than ::NC_MAX_NAME. |

```c
EXTERNL int nc_rename_dim ( int ncid , int dimid , const char * name )
```

Rename a dimension.

This function renames an existing dimension in a netCDF dataset
open for writing. You cannot rename a dimension to have the same
name as another dimension.

For netCDF classic and 64-bit offset files, if the new name is
longer than the old name, which has been flushed to disk, the
netCDF dataset must be in define mode.

For netCDF-4 files the length of the name is not checked against
the length of the old name, even for classic model files. This is
due to the difficulty of exactly reproducing classic library
behavior in this case.

nc_rename_dim_example Example

Here is an example using nc_rename_dim to rename the dimension lat
to latitude in an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Not a valid ID.
::NC_EBADDIM Invalid dimension ID or name.
::NC_ENAMEINUSE String match to name in use
::NC_ENOMEM Memory allocation (malloc) failure
::NC_EPERM Write to read only
::NC_ENOTINDEFINE Not in define mode and new name is longer
than old.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int status, ncid, latid;
   ...
   status = nc_open("foo.nc", NC_WRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_redef(ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_dimid(ncid, "lat", &latid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_rename_dim(ncid, latid, "latitude");
   if (status != NC_NOERR) handle_error(status);
   status = nc_enddef(ncid);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_rename_dim`](../document.lm2#L66476):**

```lm2
document\netcdf\netcdf\nc_rename_dim(input_ncid input_dimid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddim.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L225) · [netcdf.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1113)


<a id="method-capi_fc3a4c535165e382"></a>
## `nc_rename_grp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `grpid` | `int` | [in] The ID for the group in question. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | [in] The new name for the group. |

```c
EXTERNL int nc_rename_grp ( int grpid , const char * name )
```

Rename a group

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTNC4 Not a netCDF-4 file.
::NC_EPERM Write to read only.
::NC_EBADNAME Bad name.
::NC_ENAMEINUSE Name already in use.

**Call shape [`nc_rename_grp`](../document.lm2#L64674):**

```lm2
document\netcdf\netcdf\nc_rename_grp(input_grpid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L304) · [netcdf.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L724) · [netcdf.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L726)


<a id="method-capi_8ed84bddddd0cca2"></a>
## `nc_rename_var`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | New name of the variable. |

```c
EXTERNL int nc_rename_var ( int ncid , int varid , const char * name )
```

Rename a variable.

This function changes the name of a netCDF variable in an open netCDF
file or group. You cannot rename a variable to have the name of any existing
variable.

For classic format, 64-bit offset format, and netCDF-4/HDF5 with
classic mode, if the new name is longer than the old name, the netCDF
dataset must be in define mode.

For netCDF-4/HDF5 files, renaming the variable changes the order of
the variables in the file. The renamed variable becomes the last
variable in the file.

nc_rename_var_example Example

Here is an example using nc_rename_var to rename the variable rh to
rel_hum in an existing netCDF dataset named foo.nc:

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_EBADNAME Bad name.
::NC_EMAXNAME Name is too long.
::NC_ENAMEINUSE Name in use.
::NC_ENOMEM Out of memory.

**Upstream example:**

```c
   #include <netcdf.h>
   ...
   int  status;
   int  ncid;
   int  rh_id;
   ...
   status = nc_open("foo.nc", NC_WRITE, &ncid);
   if (status != NC_NOERR) handle_error(status);
   ...
   status = nc_redef(ncid);
   if (status != NC_NOERR) handle_error(status);
   status = nc_inq_varid (ncid, "rh", &rh_id);
   if (status != NC_NOERR) handle_error(status);
   status = nc_rename_var (ncid, rh_id, "rel_hum");
   if (status != NC_NOERR) handle_error(status);
   status = nc_enddef(ncid);
   if (status != NC_NOERR) handle_error(status);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_rename_var`](../document.lm2#L66538):**

```lm2
document\netcdf\netcdf\nc_rename_var(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L890) · [netcdf.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1268)


<a id="method-capi_fac1dc020b16d9c4"></a>
## `nc_set_alignment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `threshold` | `int` | The minimum size to which alignment is applied. |
| `alignment` | `int` | The alignment value. |

```c
EXTERNL int nc_set_alignment ( int threshold , int alignment )
```

Set the global alignment property

Provide a function to store global data alignment
information.
Repeated calls to nc_set_alignment will overwrite any existing values.

If defined, then for every file created or opened after the call to
nc_set_alignment, and for every new variable added to the file, the
most recently set threshold and alignment values will be applied
to that variable.

The nc_set_alignment function causes new data written to a
netCDF-4 file to be aligned on disk to a specified block
size. To be effective, alignment should be the system disk block
size, or a multiple of it. This setting is effective with MPI
I/O and other parallel systems.

This is a trade-off of write speed versus file size. Alignment
leaves holes between file objects. The default of no alignment
writes file objects contiguously, without holes. Alignment has
no impact on file readability.

Alignment settings apply only indirectly, through the file open
functions. Call nc_set_alignment first, then nc_create or
nc_open for one or more files. Current alignment settings are
locked in when each file is opened, then forgotten when the same
file is closed. For illustration, it is possible to write
different files at the same time with different alignments, by
interleaving nc_set_alignment and nc_open calls.

Alignment applies to all newly written low-level file objects at
or above the threshold size, including chunks of variables,
attributes, and internal infrastructure. Alignment is not locked
in to a data variable. It can change between data chunks of the
same variable, based on a file's history.

Refer to H5Pset_alignment in HDF5 documentation for more
specific details, interactions, and additional rules.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Invalid input.

**Call shape [`nc_set_alignment`](../document.lm2#L64032):**

```lm2
document\netcdf\netcdf\nc_set_alignment(input_threshold input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddispatch.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L312) · [netcdf.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L632) · [netcdf.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L634)


<a id="method-capi_24a55a77eead9bfb"></a>
## `nc_set_base_pe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | File ID. |
| `pe` | `int` | Base PE. |

```c
EXTERNL int nc_set_base_pe ( int ncid , int pe )
```

Sets base processing element (ignored).

**Result:** ::NC_NOERR No error.
::NC_EBADID Invalid ncid passed.

deprecated: This function was used in the old days with the Cray at
NCAR. The Cray is long gone, and this call is supported only for
backward compatibility.

**Call shape [`nc_set_base_pe`](../document.lm2#L63846):**

```lm2
document\netcdf\netcdf\nc_set_base_pe(input_ncid input_pe)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1536) · [netcdf.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1984)


<a id="method-capi_a5e31e3fae1c95fd"></a>
## `nc_set_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Size in bytes to set cache. The default value is 64 MB; the default may be changed with configure option --with-chunk-cache-size. |
| `nelems` | `size_t` | Number of elements to hold in cache. This is passed to the nslots parameter of the HDF5 function H5Pset_cache(). This should be a prime number at least ten times larger than the maximum number of chunks that are set in the cache. The default value is 4133; the default may be set with configure option --with-chunk-cache-nelems. |
| `preemption` | `float` | Preemption strategy, a float between 0 and 1 inclusive and indicates the weighting according to which chunks which have been fully read or written are penalized when determining which chunks to flush from cache. A value of 0 means fully read or written chunks are treated no differently than other chunks (the preemption is strictly LRU) while a value of 1 means fully read or written chunks are always preempted before other chunks. If your application only reads or writes data once, this can be safely set to 1. Otherwise, this should be set lower depending on how often you re-read or re-write the same data. The default value is 0.75; the default may be set with configure option --with-chunk-cache-preemption. |

```c
EXTERNL int nc_set_chunk_cache ( size_t size , size_t nelems , float preemption )
```

Set the cache size, nelems, and preemption policy.

Set chunk cache size. Only affects netCDF-4/HDF5 files
opened/created *after* it is called.

The HDF5 chunk cache for each dataset is used by HDF5 when reading
and writing files. The size of the chunk cache can be set with this
function (for all variables in the file) or on a variable basis
with nc_set_var_chunk_cache().

Increasing the size of the cache only helps if data access patterns
support it. If data is read in one sequential pass through the
file, then the cache will not help much. If data are read from the
same file multiple times, the chunk cache can improve performance.

The current settings for the file level chunk cache can be obtained
with nc_get_chunk_cache().

For more information on HDF5 caching, see
https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetCache.

**Result:** ::NC_NOERR No error.
::NC_EINVAL Bad preemption.

**Call shape [`nc_set_chunk_cache`](../document.lm2#L71501):**

```lm2
document\netcdf\netcdf\nc_set_chunk_cache(input_size input_nelems input_preemption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nc4cache.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L16) · [netcdf.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1030) · [netcdf.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1032)


<a id="method-capi_e6289c52e78f81f8"></a>
## `nc_set_default_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `int` | The format that should become the default. |
| `old_formatp` | `@int` | Pointer that gets the previous default. Ignored if NULL. |

```c
EXTERNL int nc_set_default_format ( int format , int * old_formatp )
```

Set the default nc_create format to NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, or NC_FORMAT_NETCDF4_CLASSIC

**Native result:** `int`.

**Call shape [`nc_set_default_format`](../document.lm2#L70705):**

```lm2
document\netcdf\netcdf\nc_set_default_format(input_format input_old_formatp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1025) · [netcdf.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1028) · [nc.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/nc.c#L110) · [nc.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/nc.c#L111)


<a id="method-capi_575abd1be018824e"></a>
## `nc_set_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |
| `fillmode` | `int` | Desired fill mode for the dataset, either ::NC_NOFILL or ::NC_FILL. |
| `old_modep` | `@int` | Pointer to location for returned current fill mode of the dataset before this call, either ::NC_NOFILL or ::NC_FILL. |

```c
EXTERNL int nc_set_fill ( int ncid , int fillmode , int * old_modep )
```

Set the fill mode (classic or 64-bit offset files only).

**Result:** ::NC_NOERR No error.

::NC_EBADID The specified netCDF ID does not refer to an open
netCDF dataset.

::NC_EPERM The specified netCDF ID refers to a dataset open for
read-only access.

::NC_EINVAL The fill mode argument is neither ::NC_NOFILL nor
::NC_FILL.

<h1>Example</h1>

Here is an example using nc_set_fill() to set nofill mode for subsequent
writes of a netCDF dataset named foo.nc:

**Upstream example:**

```c
    #include <netcdf.h>
    ...
    int ncid, status, old_fill_mode;
    ...
    status = nc_open("foo.nc", NC_WRITE, &ncid);
    if (status != NC_NOERR) handle_error(status);

    ...     write data with default prefilling behavior

    status = nc_set_fill(ncid, ::NC_NOFILL, &old_fill_mode);
    if (status != NC_NOERR) handle_error(status);

    ...    write data with no prefilling
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_set_fill`](../document.lm2#L70042):**

```lm2
document\netcdf\netcdf\nc_set_fill(input_ncid input_fillmode input_old_modep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1405) · [netcdf.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1021) · [netcdf.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1023)


<a id="method-capi_f1e5f414577b454d"></a>
## `nc_set_log_level`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_level` | `int` | The new logging level. |

```c
EXTERNL int nc_set_log_level ( int new_level )
```

Set the log level. 0 shows only errors, 1 only major messages, etc., to 5, which shows way too much information.

Use this to set the global log level.

Set it to NC_TURN_OFF_LOGGING (-1) to turn off all logging. Set it
to 0 to show only errors, and to higher numbers to show more and
more logging details. If logging is not enabled when building
netCDF, this function will do nothing.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_set_log_level`](../document.lm2#L64019):**

```lm2
document\netcdf\netcdf\nc_set_log_level(input_new_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nc4internal.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4internal.c#L1802) · [netcdf.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1944) · [netcdf.h:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1947)


<a id="method-capi_9d464f50b7e6f1ea"></a>
## `nc_set_meta_block_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Minimum metadata block size in bytes, or 0 to use the HDF5 default (2048 bytes). |

```c
EXTERNL int nc_set_meta_block_size ( size_t size )
```

Set the global minimum HDF5 metadata block size property.

Set the global minimum HDF5 metadata block size.

If defined (size > 0), this value is passed as the FAPL meta_block_size
argument to H5Pset_meta_block_size for every netCDF-4/HDF5 file created
or opened after this call. Setting size to 0 disables the override and
allows HDF5 to use its built-in default (2048 bytes).

HDF5 writes metadata — chunk index B-trees, attribute headers, and other
bookkeeping structures — into a contiguous block at the beginning of the
file. When the block is exhausted, HDF5 appends a new block after the
current data and records its address at the end of the previous block,
creating a linked chain. A reader must issue one additional I/O request
per link in the chain, which is costly over remote storage. A
sufficiently large meta_block_size keeps all metadata in a single
allocation and eliminates that traversal overhead.

Repeated calls overwrite the previous value. The setting is global and
not per-file; it applies to all files created or opened after this call
until the process exits or the setting is changed.

Call nc_set_meta_block_size before nc_create or nc_open. The setting is
locked in when the file is opened and forgotten when the file is closed.
Multiple files with different values can coexist by interleaving
nc_set_meta_block_size and nc_create/nc_open calls.

Refer to H5Pset_meta_block_size in the HDF5 documentation for
implementation specifics, defaults, and interactions with other FAPL
properties.

**Result:** ::NC_NOERR No error.

**Call shape [`nc_set_meta_block_size`](../document.lm2#L71712):**

```lm2
document\netcdf\netcdf\nc_set_meta_block_size(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ddispatch.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L405) · [netcdf.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L640) · [netcdf.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L642)


<a id="method-capi_da8bfe0e26c036f7"></a>
## `nc_set_var_chunk_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open(), nc_create(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `size` | `size_t` | The total size of the raw data chunk cache, in bytes. |
| `nelems` | `size_t` | The number of chunk slots in the raw data chunk cache. |
| `preemption` | `float` | The preemption, a value between 0 and 1 inclusive that indicates how much chunks that have been fully read are favored for preemption. A value of zero means fully read chunks are treated no differently than other chunks (the preemption is strictly LRU) while a value of one means fully read chunks are always preempted before other chunks. |

```c
EXTERNL int nc_set_var_chunk_cache ( int ncid , int varid , size_t size , size_t nelems , float preemption )
```

Set the per-variable cache size, nelems, and preemption policy.

Change the cache settings for a chunked variable. This function allows
users to control the amount of memory used in the per-variable chunk
cache at the HDF5 level. Changing the chunk cache only has effect
until the file is closed. Once re-opened, the variable chunk cache
returns to its default value.

Current cache settings for each var may be obtained with
nc_get_var_chunk_cache().

Default values for these settings may be changed for the whole file
with nc_set_chunk_cache().

nc_def_var_chunk_cache_example Example

In this example from nc_test4/tst_coords.c, a variable is defined, and
the chunk cache settings are changed for that variable.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.
::NC_ENOTVAR Invalid variable ID.
::NC_ESTRICTNC3 Attempting netcdf-4 operation on strict nc3
netcdf-4 file.
::NC_EINVAL Invalid input

**Upstream example:**

```c
   printf("**** testing setting cache values for coordinate variables...");
   {
   #define RANK_1 1
   #define DIM0_NAME "d0"
   #define CACHE_SIZE 1000000
   #define CACHE_NELEMS 1009
   #define CACHE_PREEMPTION .90

   int ncid, dimid, varid;
   char name_in[NC_MAX_NAME + 1];

   if (nc_create(FILE_NAME, NC_CLASSIC_MODEL|NC_NETCDF4, &ncid)) ERR;
   if (nc_def_dim(ncid, DIM0_NAME, NC_UNLIMITED, &dimid)) ERR;
   if (nc_def_var(ncid, DIM0_NAME, NC_DOUBLE, 1, &dimid, &varid)) ERR;
   if (nc_set_var_chunk_cache(ncid, varid, CACHE_SIZE, CACHE_NELEMS, CACHE_PREEMPTION)) ERR;
   if (nc_close(ncid)) ERR;

   ...
   }
   SUMMARIZE_ERR;
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_set_var_chunk_cache`](../document.lm2#L70497):**

```lm2
document\netcdf\netcdf\nc_set_var_chunk_cache(input_ncid input_varid input_size input_nelems input_preemption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1335) · [netcdf.h:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1038) · [netcdf.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1040)


<a id="method-capi_c4d7a645dd224365"></a>
## `nc_show_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | [in] The ncid of an open file. |

```c
EXTERNL int nc_show_metadata ( int ncid )
```

Show the netCDF library's in-memory metadata for a file.

**Result:** ::NC_NOERR No error.
::NC_EBADID Bad ncid.

**Call shape [`nc_show_metadata`](../document.lm2#L63768):**

```lm2
document\netcdf\netcdf\nc_show_metadata(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dgroup.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L325) · [netcdf.h:1953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1953) · [netcdf.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1955)


<a id="method-capi_9c6330ec89bf90b7"></a>
## `nc_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncerr` | `int` | error number |

```c
EXTERNL const char * nc_strerror ( int ncerr )
```

Given an error number, return an error message.

This function returns a static reference to an error message string
corresponding to an integer netCDF error status or to a system error
number, presumably returned by a previous call to some other netCDF
function. The error codes are defined in netcdf.h.

**Result:** short string containing error message.

Here is an example of a simple error handling function that uses
nc_strerror() to print the error message corresponding to the netCDF
error status returned from any netCDF function call and then exit:

**Upstream example:**

```c
     #include <netcdf.h>
        ...
     void handle_error(int status) {
     if (status != NC_NOERR) {
        fprintf(stderr, "%s\n", nc_strerror(status));
        exit(-1);
        }
     }
```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_strerror`](../document.lm2#L63710):**

```lm2
document\netcdf\netcdf\nc_strerror(input_ncerr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [derror.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L61) · [netcdf.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L623)


<a id="method-capi_af9b767d51e2f314"></a>
## `nc_sync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF ID, from a previous call to nc_open() or nc_create(). |

```c
EXTERNL int nc_sync ( int ncid )
```

**Result:** ::NC_NOERR No error.

::NC_EBADID Invalid ncid passed.

**Call shape [`nc_sync`](../document.lm2#L63774):**

```lm2
document\netcdf\netcdf\nc_sync(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dfile.c:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1157) · [netcdf.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1060)


<a id="method-capi_611929f078aaa144"></a>
## `nc_var_par_access`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | NetCDF or group ID, from a previous call to nc_open_par(), nc_create_par(), nc_def_grp(), or associated inquiry functions such as nc_inq_ncid(). |
| `varid` | `int` | Variable ID |
| `par_access` | `int` | NC_COLLECTIVE or NC_INDEPENDENT. |

```c
EXTERNL int nc_var_par_access ( int ncid , int varid , int par_access )
```

Change a variable from independent (the default) to collective access.

nc_var_par_access_example Example

Here is an example from examples/C/parallel_vara.c which changes
the parallel access of a variable and then writes to it.

**Result:** ::NC_NOERR No error.
::NC_EBADID Invalid ncid passed.
::NC_ENOTVAR Invalid varid passed.
::NC_ENOPAR File was not opened with nc_open_par/nc_create_par.
::NC_EINVAL Invalid par_access specified, or attempt to set
filtered variable to independent access.

**Upstream example:**

```c
#define NY 10
#define NX 4

    #include <mpi.h>
    #include <netcdf.h>
    #include <netcdf_par.h>
        ...
    char filename[128];
    int err, ncid, cmode, varid, dimid, dimid[2], buf[NY][NX];
    size_t global_ny, global_nx, start[2], count[2];
        ...
    global_ny = NY;
    global_nx = NX * nprocs;
        ...
    cmode = NC_CLOBBER;
    err = nc_create_par(filename, cmode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
        ...
    err = nc_def_dim(ncid, "Y", global_ny, &dimid[0]); ERR
    err = nc_def_dim(ncid, "X", global_nx, &dimid[1]); ERR
    err = nc_def_var(ncid, "var", NC_INT, 2, dimid, &varid); ERR
        ...
        ... set collective I/O globally (for all variables)
    err = nc_var_par_access(ncid, NC_GLOBAL, NC_COLLECTIVE); ERR

    err = nc_enddef(ncid); ERR
        ...
    start[0] = 0;
    start[1] = NX * rank;
    count[0] = NY;
    count[1] = NX;

    err = nc_put_vara_int(ncid, varid, start, count, &buf[0][0]); ERR

```

Example included in the pinned source documentation; not executed here.

**Call shape [`nc_var_par_access`](../document.lm2#L63954):**

```lm2
document\netcdf\netcdf\nc_var_par_access(input_ncid input_varid input_par_access)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dparallel.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L292) · [netcdf_par.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L44) · [netcdf_par.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L47)


<a id="method-capi_b335966267a3c2e3"></a>
## `ncabort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |

```c
EXTERNL int ncabort ( int ncid )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncabort`](../document.lm2#L63780):**

```lm2
document\netcdf\netcdf\ncabort(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L689) · [netcdf.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2060)


<a id="method-capi_8e9783c87486e1a2"></a>
## `ncattcopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid_in` | `int` | file ID to copy from. |
| `varid_in` | `int` | the variable ID or NC_GLOBAL to copy from. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the attribute. |
| `ncid_out` | `int` | file ID to copy to. |
| `varid_out` | `int` | the variable ID or NC_GLOBAL to copy to. |

```c
EXTERNL int ncattcopy ( int ncid_in , int varid_in , const char * name , int ncid_out , int varid_out )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncattcopy`](../document.lm2#L66598):**

```lm2
document\netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1495) · [netcdf.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2091)


<a id="method-capi_9d2a5e2658d08006"></a>
## `ncattdel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the attribute name. |

```c
EXTERNL int ncattdel ( int ncid , int varid , const char * name )
```

**Result:** 1 for success or -1 for failure.

**Call shape [`ncattdel`](../document.lm2#L66546):**

```lm2
document\netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1590) · [netcdf.h:2101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2101)


<a id="method-capi_b57e992ea353a4f4"></a>
## `ncattget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID. |
| `varid` | `int` | the variable ID or NC_GLOBAL. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the attribute. |
| `ip` | `@` | pointer that will get the attribute data. |

```c
EXTERNL int ncattget ( int ncid , int varid , const char * name , void * ip )
```

**Result:** 1 for success or -1 for failure.

**Call shape [`ncattget`](../document.lm2#L66627):**

```lm2
document\netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1464) · [netcdf.h:2088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2088)


<a id="method-capi_39f60bce86f569df"></a>
## `ncattinq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the attribute. |
| `xtypep` | `@c.nc_type` | pointer that will get data type. |
| `lenp` | `@int` | pointer that will get length. |

```c
EXTERNL int ncattinq ( int ncid , int varid , const char * name , nc_type * xtypep , int * lenp )
```

**Result:** 1 for success or -1 for failure. (That's a delightful
artifact of a by-gone era of C programming, isn't it?)

**Call shape [`ncattinq`](../document.lm2#L66337):**

```lm2
document\netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1423) · [netcdf.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2085)


<a id="method-capi_7197bf271aee6b6a"></a>
## `ncattname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `attnum` | `int` | the number of the attribute. |
| `name` | `@char` | the name of the attribute. |

```c
EXTERNL int ncattname ( int ncid , int varid , int attnum , char * name )
```

**Result:** attnum for success or -1 for failure.

**Call shape [`ncattname`](../document.lm2#L69728):**

```lm2
document\netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1528) · [netcdf.h:2095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2095)


<a id="method-capi_33cbc6002fe23da1"></a>
## `ncattput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID or NC_GLOBAL. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the attribute. |
| `xtype` | `c.nc_type` | the type of the attribute. |
| `len` | `int` | the length of the attribute. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | the attribute value. |

```c
EXTERNL int ncattput ( int ncid , int varid , const char * name , nc_type xtype , int len , const void * op )
```

**Result:** dimid or -1 for failure.

**Call shape [`ncattput`](../document.lm2#L66400):**

```lm2
document\netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1388) · [netcdf.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2081)


<a id="method-capi_2aabf8533281692c"></a>
## `ncattrename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the attribute name. |
| `newname` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the new name. |

```c
EXTERNL int ncattrename ( int ncid , int varid , const char * name , const char * newname )
```

**Result:** 1 for success or -1 for failure.

**Call shape [`ncattrename`](../document.lm2#L65914):**

```lm2
document\netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1559) · [netcdf.h:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2098)


<a id="method-capi_3f018a55c4a7a61b"></a>
## `ncaux_abort_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@` | — |

```c
EXTERNL int ncaux_abort_compound ( void * tag )
```

**Native result:** `int`.

**Call shape [`ncaux_abort_compound`](../document.lm2#L71570):**

```lm2
document\netcdf\netcdf\ncaux_abort_compound(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19e39dddf48a17da"></a>
## `ncaux_add_field`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@` | — |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `field_type` | `c.nc_type` | — |
| `ndims` | `int` | — |
| `dimsizes` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | — |

```c
EXTERNL int ncaux_add_field ( void * tag , const char * name , nc_type field_type , int ndims , const int * dimsizes )
```

**Native result:** `int`.

**Call shape [`ncaux_add_field`](../document.lm2#L71248):**

```lm2
document\netcdf\netcdf\ncaux_add_field(input_tag input_name input_field_type input_ndims input_dimsizes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f1f0a9d2b089e33"></a>
## `ncaux_begin_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `alignmode` | `int` | — |
| `tag` | `@@` | — |

```c
EXTERNL int ncaux_begin_compound ( int ncid , const char * name , int alignmode , void * * tag )
```

This code is a variant of the H5detect.c code from HDF5. Author: D. Heimbigner 10/7/2008

**Native result:** `int`.

**Call shape [`ncaux_begin_compound`](../document.lm2#L64841):**

```lm2
document\netcdf\netcdf\ncaux_begin_compound(input_ncid input_name input_alignmode input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L66) · [netcdf_aux.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L93)


<a id="method-capi_72273e0825b2e34f"></a>
## `ncaux_class_alignment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncclass` | `int` | - type class for which alignment is requested; excludes ENUM\|COMPOUND |
| `alignp` | `@size_t` | — |

```c
EXTERNL int ncaux_class_alignment ( int ncclass , size_t * alignp )
```

**Native result:** `int`.

**Call shape [`ncaux_class_alignment`](../document.lm2#L71046):**

```lm2
document\netcdf\netcdf\ncaux_class_alignment(input_ncclass input_alignp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L204) · [netcdf_aux.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L85)


<a id="method-capi_ecfbcbfadedf9650"></a>
## `ncaux_copy_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `xtype` | `int` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `copy` | `@` | — |

```c
EXTERNL int ncaux_copy_data ( int ncid , int xtype , void * memory , size_t count , void * copy )
```

**Native result:** `int`.

**Call form `ncaux_copy_data`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [netcdf_aux.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fddf07b7e34051e8"></a>
## `ncaux_copy_data_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `xtype` | `int` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `copyp` | `@@` | — |

```c
EXTERNL int ncaux_copy_data_all ( int ncid , int xtype , void * memory , size_t count , void * * copyp )
```

**Native result:** `int`.

**Call form `ncaux_copy_data_all`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [netcdf_aux.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5f90b7e05bef961"></a>
## `ncaux_dump_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `xtypeid` | `c.nc_type` | — |
| `memory` | `@` | — |
| `count` | `size_t` | — |
| `buf` | `@@char` | — |

```c
EXTERNL int ncaux_dump_data ( int ncid , nc_type xtypeid , void * memory , size_t count , char * * buf )
```

**Native result:** `int`.

**Call shape [`ncaux_dump_data`](../document.lm2#L65605):**

```lm2
document\netcdf\netcdf\ncaux_dump_data(input_ncid input_xtypeid input_memory input_count input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb68850278fc5773"></a>
## `ncaux_end_compound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@` | — |
| `xtypeid` | `@c.nc_type` | — |

```c
EXTERNL int ncaux_end_compound ( void * tag , nc_type * xtypeid )
```

**Native result:** `int`.

**Call shape [`ncaux_end_compound`](../document.lm2#L71260):**

```lm2
document\netcdf\netcdf\ncaux_end_compound(input_tag input_xtypeid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_42104e179737e248"></a>
## `ncaux_h5filterspec_fix8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `c.lmx_scientific_formats_netcdf_unsigned_char_b3e90e8507` | — |
| `decode` | `int` | — |

```c
EXTERNL void ncaux_h5filterspec_fix8 ( unsigned char * mem , int decode )
```

This function implements the 8-byte conversion algorithms for HDF5 Before calling *nc_def_var_filter* (unless *NC_parsefilterspec* was used), the client must call this function with the decode argument set to 0. Inside the filter code, this function should be called with the decode argument set to 1.

mem8 is a pointer to the 8-byte value either to fix.
decode is 1 if the function should apply the 8-byte decoding algorithm
else apply the encoding algorithm.

**Native result:** `void`.

**Call shape [`ncaux_h5filterspec_fix8`](../document.lm2#L64646):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_fix8(input_mem input_decode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L388) · [netcdf_aux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L73)


<a id="method-capi_738a2f517956e1e0"></a>
## `ncaux_h5filterspec_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `c.lmx_scientific_formats_netcdf_struct_NC_H5_Filterspec_11693fb165` | — |

```c
EXTERNL void ncaux_h5filterspec_free ( struct NC_H5_Filterspec * f )
```

**Native result:** `void`.

**Call shape [`ncaux_h5filterspec_free`](../document.lm2#L63615):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_free(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6fd62d8451795de"></a>
## `ncaux_h5filterspec_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `txt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | - a string containing the spec as a sequence of constants separated by commas, where first constant is the filter id and the rest are parameters. |
| `idp` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | - store the parsed filter id here |
| `nparamsp` | `@size_t` | - store the number of parameters here |
| `paramsp` | `c.lmx_scientific_formats_netcdf_unsigned_int_e81c80e7c7` | - store the vector of parameters here; caller frees. |

```c
EXTERNL int ncaux_h5filterspec_parse ( const char * txt , unsigned int * idp , size_t * nparamsp , unsigned int * * paramsp )
```

Parse a filter spec string into a NC_FILTER_SPEC* Note that this differs from the usual case in that the function is called once to get both the number of parameters and the parameters themselves (hence the unsigned int** paramsp).

**Result:** NC_NOERR if parse succeeded
NC_EINVAL otherwise

**Call shape [`ncaux_h5filterspec_parse`](../document.lm2#L64053):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parse(input_txt input_idp input_nparamsp input_paramsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L418) · [netcdf_aux.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L69)


<a id="method-capi_215c11ea1bcdc4d6"></a>
## `ncaux_h5filterspec_parse_parameter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `txt` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | - a string containing the parameter string. |
| `nuiparamsp` | `@size_t` | - store the number of unsigned ints here |
| `uiparams` | `c.lmx_scientific_formats_netcdf_unsigned_int_b3e8d90de8` | — |

```c
EXTERNL int ncaux_h5filterspec_parse_parameter ( const char * txt , size_t * nuiparamsp , unsigned int * uiparams )
```

Parse a filter parameter string into a sequence of unsigned ints.

**Result:** NC_NOERR if parse succeeded
NC_EINVAL otherwise

**Call shape [`ncaux_h5filterspec_parse_parameter`](../document.lm2#L64558):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(input_txt input_nuiparamsp input_uiparams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L507) · [netcdf_aux.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L71)


<a id="method-capi_b30e0d5384cd0b1e"></a>
## `ncaux_h5filterspec_parselist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `txt0` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `formatp` | `@int` | — |
| `nspecsp` | `@size_t` | — |
| `vectorp` | `c.lmx_scientific_formats_netcdf_struct_NC_H5_Filterspec_41d9c24a6d` | — |

```c
EXTERNL int ncaux_h5filterspec_parselist ( const char * txt0 , int * formatp , size_t * nspecsp , struct NC_H5_Filterspec * * * vectorp )
```

**Native result:** `int`.

**Call shape [`ncaux_h5filterspec_parselist`](../document.lm2#L64528):**

```lm2
document\netcdf\netcdf\ncaux_h5filterspec_parselist(input_txt0 input_formatp input_nspecsp input_vectorp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c44967fa4688704"></a>
## `ncaux_inq_any_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | — |
| `typeid` | `c.nc_type` | — |
| `name` | `@char` | — |
| `size` | `@size_t` | — |
| `basetypep` | `@c.nc_type` | — |
| `nfieldsp` | `@size_t` | — |
| `classp` | `@int` | — |

```c
EXTERNL int ncaux_inq_any_type ( int ncid , nc_type typeid , char * name , size_t * size , nc_type * basetypep , size_t * nfieldsp , int * classp )
```

**Native result:** `int`.

**Call shape [`ncaux_inq_any_type`](../document.lm2#L65757):**

```lm2
document\netcdf\netcdf\ncaux_inq_any_type(input_ncid input_typeid input_name input_size input_basetypep input_nfieldsp input_classp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efdddc69cc41b8fd"></a>
## `ncaux_parse_provenance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncprop` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the contents of the _NCProperties attribute. |
| `pairsp` | `@@@char` | allocate and return a pointer to a NULL terminated vector of (key,value) pairs. |

```c
EXTERNL int ncaux_parse_provenance ( const char * ncprop , char * * * pairsp )
```

Provide a parser for _NCProperties attribute.

Construct the parsed provenance information
Provide a parser for _NCProperties attribute.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`ncaux_parse_provenance`](../document.lm2#L64542):**

```lm2
document\netcdf\netcdf\ncaux_parse_provenance(input_ncprop input_pairsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1307) · [netcdf_aux.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L248) · [netcdf_aux.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L253)


<a id="method-capi_201c4d43a5a744e1"></a>
## `ncaux_plugin_path_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an  NCPluginList object giving the number and vector of directories to which 'dir' argument is appended. |
| `dir` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int ncaux_plugin_path_append ( struct NCPluginList * dirs , const char * dir )
```

Modify a plugin path set to append a new directory to the end.

**Result:** ::NC_NOERR
::NC_EINVAL for illegal arguments

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_append`](../document.lm2#L64622):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_append(input_dirs input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L187) · [netcdf_aux.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L195)


<a id="method-capi_e515e7ece6d394b3"></a>
## `ncaux_plugin_path_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an NCPluginList object giving the number and vector of directories to reclaim |

```c
EXTERNL int ncaux_plugin_path_clear ( struct NCPluginList * dirs )
```

Clear the contents of a NCPluginList object.

**Result:** ::NC_NOERR
::NC_EINVAL for illegal arguments

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_clear`](../document.lm2#L63597):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_clear(input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L166) · [netcdf_aux.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L174)


<a id="method-capi_beffc9ebcf54b58a"></a>
## `ncaux_plugin_path_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathlist` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | a string encoding a list of directories |
| `sep` | `char` | one of ';' \| ':' \| '\0' where '\0' means use the platform's default separator. |
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an  NCPluginPath object for returning the number and vector of directories from the parse. |

```c
EXTERNL int ncaux_plugin_path_parse ( const char * pathlist , char sep , struct NCPluginList * dirs )
```

Parse a nul-terminated string into a sequence of path directories.

**Result:** ::NC_NOERR | NC_EXXX
See also the comments for ncaux_plugin_path_parsen
Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_parse`](../document.lm2#L64070):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_parse(input_pathlist input_sep input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L129) · [netcdf_aux.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L138)


<a id="method-capi_437aad0891875a8a"></a>
## `ncaux_plugin_path_parsen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathlen` | `size_t` | length of pathlist arg |
| `pathlist` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | a string encoding a list of directories |
| `sep` | `char` | one of ';' \| ':' \| '\0' where '\0' means use the platform's default separator. |
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an  NCPluginPath object for returning the number and vector of directories from the parse. |

```c
EXTERNL int ncaux_plugin_path_parsen ( size_t pathlen , const char * pathlist , char sep , struct NCPluginList * dirs )
```

Parse a counted string into a sequence of path directories.

The pathlist argument has the following syntax:
paths :=   | dirlist
dirlist := dir | dirlist separator dir
separator := ';' | ':'
dir := <OS specific directory path>

**Result:** ::NC_NOERR | NC_EXXX

Note: If dirs->dirs is not NULL, then this function
will allocate the space for the vector of directory path.
The user is then responsible for free'ing that vector
(or call ncaux_plugin_path_reclaim).

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_parsen`](../document.lm2#L71458):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_parsen(input_pathlen input_pathlist input_sep input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L105) · [netcdf_aux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L127)


<a id="method-capi_6f5c4a664aa2cc0b"></a>
## `ncaux_plugin_path_prepend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an  NCPluginList object giving the number and vector of directories to which 'dir' argument is appended. |
| `dir` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
EXTERNL int ncaux_plugin_path_prepend ( struct NCPluginList * dirs , const char * dir )
```

Modify a plugin path set to prepend a new directory to the front.

**Result:** ::NC_NOERR
::NC_EINVAL for illegal arguments

Author: Dennis Heimbigner

::NC_NOERR
::NC_EINVAL for illegal arguments

WARNING: dirs->dirs may be reallocated.

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_prepend`](../document.lm2#L64632):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_prepend(input_dirs input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1160) · [netcdf_aux.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L197) · [netcdf_aux.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L205)


<a id="method-capi_c967ac9f980ee3d7"></a>
## `ncaux_plugin_path_reclaim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_struct_NCPluginList_dce32bba20` | a pointer to an  NCPluginList object giving the number and vector of directories to reclaim |

```c
EXTERNL int ncaux_plugin_path_reclaim ( struct NCPluginList * dirs )
```

Reclaim a NCPluginList object possibly produced by ncaux_plugin_parse function. WARNING: do not call with a static or stack allocated object.

**Result:** ::NC_NOERR
::NC_EINVAL for illegal arguments

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_reclaim`](../document.lm2#L63606):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_reclaim(input_dirs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L176) · [netcdf_aux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L185)


<a id="method-capi_a77d01cf8e3b8ba1"></a>
## `ncaux_plugin_path_stringget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathlen` | `int` | the length of the path argument. |
| `path` | `@char` | a string into which the current plugin paths are encodeded. |

```c
EXTERNL int ncaux_plugin_path_stringget ( int pathlen , char * path )
```

Return the current sequence of directories in the internal global plugin path list encoded as a string path using ';' as a path separator.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`ncaux_plugin_path_stringget`](../document.lm2#L70678):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringget(input_pathlen input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L223) · [netcdf_aux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L233)


<a id="method-capi_0a93cb48c4b246cc"></a>
## `ncaux_plugin_path_stringlen`

### Arguments

No arguments.

```c
EXTERNL int ncaux_plugin_path_stringlen ( void )
```

Return the length (as in strlen) of the current plugin path directories encoded as a string.

**Result:** length of the string encoded plugin path.

length of the string encoded plugin path or -1 if failed.

**Call shape [`ncaux_plugin_path_stringlen`](../document.lm2#L71536):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringlen()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [daux.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1196) · [netcdf_aux.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L214) · [netcdf_aux.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L221)


<a id="method-capi_4ee186aa57537b40"></a>
## `ncaux_plugin_path_stringset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathlen` | `int` | the length of the path argument. |
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | a string encoding the sequence of directories and using ';' to separate them. |

```c
EXTERNL int ncaux_plugin_path_stringset ( int pathlen , const char * path )
```

Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.

**Result:** NC_NOERR | NC_EXXX

**Call shape [`ncaux_plugin_path_stringset`](../document.lm2#L64707):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_stringset(input_pathlen input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L235) · [netcdf_aux.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L246)


<a id="method-capi_f3f41bd215d6c6b1"></a>
## `ncaux_plugin_path_tostring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirs` | `c.lmx_scientific_formats_netcdf_readonly_struct_NCPluginList_9213f4284f` | a pointer to an  NCPluginList object giving the number and vector of directories to concatenate. |
| `sep` | `char` | one of ';', ':', or '\0' |
| `catp` | `@@char` | — |

```c
EXTERNL int ncaux_plugin_path_tostring ( const struct NCPluginList * dirs , char sep , char * * catp )
```

Concatenate a vector of directories with the separator between. This is more-or-less the inverse of the ncaux_plugin_path_parse function

The resulting string has following syntax:
paths :=   | dirlist
dirlist := dir | dirlist separator dir
separator := ';' | ':'
dir := <OS specific directory path>

**Result:** ::NC_NOERR
::NC_EINVAL for illegal arguments

Note: If dirs->dirs is not NULL, then this function
will allocate the space for the vector of directory path.
The user is then responsible for free'ing that vector
(or call ncaux_plugin_path_reclaim).

Author: Dennis Heimbigner

**Call shape [`ncaux_plugin_path_tostring`](../document.lm2#L64607):**

```lm2
document\netcdf\netcdf\ncaux_plugin_path_tostring(input_dirs input_sep input_catp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L140) · [netcdf_aux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L164)


<a id="method-capi_14f2615eb49721b1"></a>
## `ncaux_readfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `sizep` | `@size_t` | — |
| `content` | `@@` | — |

```c
EXTERNL int ncaux_readfile ( const char * filename , size_t * sizep , void * * content )
```

Wrappers to export selected functions from libnetcdf

**Native result:** `int`.

**Call shape [`ncaux_readfile`](../document.lm2#L64573):**

```lm2
document\netcdf\netcdf\ncaux_readfile(input_filename input_sizep input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L863) · [netcdf_aux.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L76) · [netcdf_aux.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L78)


<a id="method-capi_a0bd1a559e17595b"></a>
## `ncaux_reclaim_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ncid |
| `xtype` | `int` | type id |
| `memory` | `@` | to reclaim |
| `count` | `size_t` | number of instances of the type in memory |

```c
EXTERNL int ncaux_reclaim_data ( int ncid , int xtype , void * memory , size_t count )
```

Reclaim a vector of instances of arbitrary type. Intended for use with e.g. nc_get_vara or the input to e.g. nc_put_vara. This recursively walks the top-level instances to reclaim any nested data such as vlen or strings or such.

Assumes it is passed a pointer to count instances of xtype.
Reclaims any nested data.
WARNING: ncaux_reclaim_data does not reclaim the top-level memory
because we do not know how it was allocated.
However ncaux_reclaim_data_all does reclaim top-level memory.

WARNING: all data blocks below the top-level (e.g. string instances)
will be reclaimed, so do not call if there is any static data in the instance.

Should work for any netcdf format.

WARNING: deprecated in favor the corresponding function in netcdf.h.
These are just wrappers for nc_reclaim_data and
nc_reclaim_data_all and nc_copy_data and nc_copy_data_all and
are here for back compatibility.

Reclaim the output tree of data from a call
to e.g. nc_get_vara or the input to e.g. nc_put_vara.
This recursively walks the top-level instances to
reclaim any nested data such as vlen or strings or such.

This function is just a wrapper around nc_reclaim_data.

**Result:** error code

**Call shape [`ncaux_reclaim_data`](../document.lm2#L69763):**

```lm2
document\netcdf\netcdf\ncaux_reclaim_data(input_ncid input_xtype input_memory input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L886) · [netcdf_aux.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L26) · [netcdf_aux.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L49)


<a id="method-capi_124bb3b7c0b7ec98"></a>
## `ncaux_reclaim_data_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ncid |
| `xtype` | `int` | type id |
| `memory` | `@` | to reclaim |
| `count` | `size_t` | number of instances of the type in memory |

```c
EXTERNL int ncaux_reclaim_data_all ( int ncid , int xtype , void * memory , size_t count )
```

This function is just a wrapper around nc_reclaim_data_all.

**Result:** error code

**Call shape [`ncaux_reclaim_data_all`](../document.lm2#L69773):**

```lm2
document\netcdf\netcdf\ncaux_reclaim_data_all(input_ncid input_xtype input_memory input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L908) · [netcdf_aux.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L50)


<a id="method-capi_fc506059e074e545"></a>
## `ncaux_type_alignment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xtype` | `int` | - type for which alignment is requested |
| `ncid` | `int` | - only needed for a compound type |
| `alignp` | `@size_t` | — |

```c
EXTERNL int ncaux_type_alignment ( int xtype , int ncid , size_t * alignp )
```

Takes any type

**Native result:** `int`.

**Call shape [`ncaux_type_alignment`](../document.lm2#L70367):**

```lm2
document\netcdf\netcdf\ncaux_type_alignment(input_xtype input_ncid input_alignp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [daux.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L933) · [netcdf_aux.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L83) · [netcdf_aux.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L84)


<a id="method-capi_c76db778a1f93c33"></a>
## `ncaux_writefile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `size` | `size_t` | — |
| `content` | `@` | — |

```c
EXTERNL int ncaux_writefile ( const char * filename , size_t size , void * content )
```

**Native result:** `int`.

**Call shape [`ncaux_writefile`](../document.lm2#L64587):**

```lm2
document\netcdf\netcdf\ncaux_writefile(input_filename input_size input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_aux.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8ca283c58604453"></a>
## `ncclose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |

```c
EXTERNL int ncclose ( int ncid )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncclose`](../document.lm2#L63786):**

```lm2
document\netcdf\netcdf\ncclose(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L594) · [netcdf.h:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2063)


<a id="method-capi_ab9dd7cc6b30b010"></a>
## `nccreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | path and filename of the file to be created. |
| `cmode` | `int` | see nc_create() for full discussion of the create mode. |

```c
EXTERNL int nccreate ( const char * path , int cmode )
```

**Result:** the ncid of the created file.

**Call shape [`nccreate`](../document.lm2#L64096):**

```lm2
document\netcdf\netcdf\nccreate(input_path input_cmode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L498) · [netcdf.h:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2042)


<a id="method-capi_76001eb823c0d983"></a>
## `ncdimdef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | name of dimension. |
| `len` | `c.long` | length of the dimension, NC_UNLIMITED for a record dimension. |

```c
EXTERNL int ncdimdef ( int ncid , const char * name , long len )
```

**Result:** dimid or -1 for failure.

**Call shape [`ncdimdef`](../document.lm2#L64824):**

```lm2
document\netcdf\netcdf\ncdimdef(input_ncid input_name input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L711) · [netcdf.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2069)


<a id="method-capi_da7b0194b430fe69"></a>
## `ncdimid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | name of dimension. |

```c
EXTERNL int ncdimid ( int ncid , const char * name )
```

**Result:** dimid or -1 for failure.

**Call shape [`ncdimid`](../document.lm2#L64686):**

```lm2
document\netcdf\netcdf\ncdimid(input_ncid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L748) · [netcdf.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2072)


<a id="method-capi_db0ec307a8912372"></a>
## `ncdiminq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `dimid` | `int` | the dimension ID to learn about |
| `name` | `@char` | pointer that will get name of dimension. |
| `lenp` | `@c.long` | pointer that will get length of dimension. |

```c
EXTERNL int ncdiminq ( int ncid , int dimid , char * name , long * lenp )
```

**Result:** dimid or -1 for failure.

**Call shape [`ncdiminq`](../document.lm2#L69925):**

```lm2
document\netcdf\netcdf\ncdiminq(input_ncid input_dimid input_name input_lenp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L773) · [netcdf.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2075)


<a id="method-capi_f899902f4a83870e"></a>
## `ncdimrename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `dimid` | `int` | the dimension ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the new name. |

```c
EXTERNL int ncdimrename ( int ncid , int dimid , const char * name )
```

**Result:** dimid or -1 for failure.

**Call shape [`ncdimrename`](../document.lm2#L66484):**

```lm2
document\netcdf\netcdf\ncdimrename(input_ncid input_dimid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L811) · [netcdf.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2078)


<a id="method-capi_6b48f5eeb584e14c"></a>
## `ncendef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |

```c
EXTERNL int ncendef ( int ncid )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncendef`](../document.lm2#L63792):**

```lm2
document\netcdf\netcdf\ncendef(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L571) · [netcdf.h:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2054)


<a id="method-capi_02c910be073afcca"></a>
## `ncinquire`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `ndimsp` | `@int` | pointer that will get number of dimensions. |
| `nvarsp` | `@int` | pointer that will get number of variables. |
| `nattsp` | `@int` | pointer that will get number of global attributes. |
| `unlimdimp` | `@int` | pointer that will get dimension ID of record dimension, or -1 if there is no record dimension. |

```c
EXTERNL int ncinquire ( int ncid , int * ndimsp , int * nvarsp , int * nattsp , int * unlimdimp )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncinquire`](../document.lm2#L71016):**

```lm2
document\netcdf\netcdf\ncinquire(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L618) · [netcdf.h:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2066)


<a id="method-capi_20b4cd0583b3b357"></a>
## `ncopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | path and filename of the file to be created. |
| `mode` | `int` | see nc_open() for full discussion of the open mode. |

```c
EXTERNL int ncopen ( const char * path , int mode )
```

**Result:** the ncid of the created file.

**Call shape [`ncopen`](../document.lm2#L64108):**

```lm2
document\netcdf\netcdf\ncopen(input_path input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L523) · [netcdf.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2045)


<a id="method-capi_131c08cf61302f81"></a>
## `ncproplistadd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plist` | `@c.NCproplist` | into which the value is be inserted. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `c.uintptr_t` | — |

```c
OPTEXPORT int ncproplistadd ( NCproplist * plist , const char * key , uintptr_t value )
```

Insert properties

Add an NCP_CONST  entry to the property list

**Result:** >= 0 if succeed, < 0 if fail

**Call shape [`ncproplistadd`](../seq.lm2#L4225):**

```lm2
seq\netcdf\ncproplistadd(input_plist input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L134) · [ncproplist.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L103) · [ncproplist.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L104)


<a id="method-capi_e69dc69d7ab0bd27"></a>
## `ncproplistaddbytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plist` | `@c.NCproplist` | into which the value is be inserted. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@` | ptr to memory chunk |
| `size` | `c.uintptr_t` | \|value\| |

```c
OPTEXPORT int ncproplistaddbytes ( NCproplist * plist , const char * key , void * value , uintptr_t size )
```

Insert an instance of type NCP_BYTES

Add a byte string to the property list.
The proplist takes control of the value => do not free.

**Result:** >= 0 if succeed, < 0 if fail

**Call shape [`ncproplistaddbytes`](../seq.lm2#L4171):**

```lm2
seq\netcdf\ncproplistaddbytes(input_plist input_key input_value input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L161) · [ncproplist.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L107) · [ncproplist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L108)


<a id="method-capi_efb2ed75be6c2790"></a>
## `ncproplistaddstring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plist` | `@c.NCproplist` | into which the value is be inserted. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `str` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |

```c
OPTEXPORT int ncproplistaddstring ( NCproplist * plist , const char * key , const char * str )
```

use when value is simple string (char*)

Add a  nul terminated string to the property list.
Wraps ncproplistaddbytes.
The proplist takes control of the value => do not free.

**Result:** >= 0 if succeed, < 0 if fail.

**Call shape [`ncproplistaddstring`](../seq.lm2#L4209):**

```lm2
seq\netcdf\ncproplistaddstring(input_plist input_key input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L192) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105) · [ncproplist.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105)


<a id="method-capi_4479b77529462f0c"></a>
## `ncproplistaddx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plist` | `@c.NCproplist` | into which the value is be inserted. |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `value` | `@` | — |
| `size` | `c.uintptr_t` | — |
| `userdata` | `c.uintptr_t` | extra environment data for the reclaim function. |
| `typefcn` | `c.NCPtypefcn` | the type operations function |

```c
OPTEXPORT int ncproplistaddx ( NCproplist * plist , const char * key , void * value , uintptr_t size , uintptr_t userdata , NCPtypefcn typefcn )
```

Add instance of a complex type

Most general case for adding a property.
The value is always a ptr to some arbitrary complex structure.
The proplist takes control of the value => do not free.

**Result:** >= 0 if succeed, < 0 otherwise.

**Call shape [`ncproplistaddx`](../seq.lm2#L4193):**

```lm2
seq\netcdf\ncproplistaddx(input_plist input_key input_value input_size input_userdata input_typefcn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L210) · [ncproplist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L110) · [ncproplist.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L111)


<a id="method-capi_d95d211b6bf80eba"></a>
## `ncproplistclone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | — |
| `clone` | `@c.NCproplist` | — |

```c
OPTEXPORT int ncproplistclone ( const NCproplist * src , NCproplist * clone )
```

clone; keys are copies and values are copied using the NCPtypefcn

Clone using the NCtypefcn to copy values

**Native result:** `int`.

**Call shape [`ncproplistclone`](../seq.lm2#L4153):**

```lm2
seq\netcdf\ncproplistclone(input_src input_clone)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L245) · [ncproplist.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L113) · [ncproplist.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L114)


<a id="method-capi_2cbf45b1a479efe5"></a>
## `ncproplistfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@c.NCproplist` | to reclaim |

```c
OPTEXPORT int ncproplistfree ( NCproplist * )
```

Reclaim memory used by a property list

**Result:** >= 0 if succeed, < 0 if fail

**Call shape [`ncproplistfree`](../seq.lm2#L4248):**

```lm2
seq\netcdf\ncproplistfree(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L117) · [ncproplist.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L101)


<a id="method-capi_ee0fd6dc1ce5c0a1"></a>
## `ncproplistget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | to search |
| `key` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | for which to search |
| `datap` | `@c.uintptr_t` | returned value |
| `sizep` | `@c.uintptr_t` | returned size |

```c
OPTEXPORT int ncproplistget ( const NCproplist * , const char * key , uintptr_t * datap , uintptr_t * sizep )
```

Lookup key and return value.

Lookup key and return value and size

**Result:** ::NC_NOERR if found ::NC_EINVAL otherwise; returns the data in datap if !null

NC_NOERR if key found, NC_ENOOBJECT if key not found; NC_EXXX otherwise

**Call shape [`ncproplistget`](../seq.lm2#L4120):**

```lm2
seq\netcdf\ncproplistget(input_arg1 input_key input_datap input_sizep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L300) · [ncproplist.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L116) · [ncproplist.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L120)


<a id="method-capi_20e5392d6fbe37a6"></a>
## `ncproplistith`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.lmx_scientific_formats_netcdf_readonly_NCproplist_515de6e459` | to search |
| `i` | `size_t` | which property to get. |
| `keyp` | `c.lmx_scientific_formats_netcdf_char_const_7780f7913f` | return i'th key |
| `valuep` | `c.lmx_scientific_formats_netcdf_uintptr_t_const_b8bdc65d8f` | return i'th value return i'th size |
| `sizep` | `@c.uintptr_t` | — |

```c
OPTEXPORT int ncproplistith ( const NCproplist * , size_t i , char * const * keyp , uintptr_t const * valuep , uintptr_t * sizep )
```

get the ith key+value

Get the ith key+value.a

**Result:** NC_NOERR if success, NC_EINVAL otherwise

**Call shape [`ncproplistith`](../seq.lm2#L4140):**

```lm2
seq\netcdf\ncproplistith(input_arg1 input_i input_keyp input_valuep input_sizep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ncproplist.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L333) · [ncproplist.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L127) · [ncproplist.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L128)


<a id="method-capi_f41262d052a68150"></a>
## `ncproplistnew`

### Arguments

No arguments.

```c
OPTEXPORT NCproplist * ncproplistnew ( void )
```

Create, free, etc.

Create new empty property list

**Result:** pointer to the created property list.

**Call shape [`ncproplistnew`](../seq.lm2#L4236):**

```lm2
seq\netcdf\ncproplistnew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ncproplist.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncproplist.c#L69) · [ncproplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L99) · [ncproplist.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L100)


<a id="method-capi_8c40be87d49f1d65"></a>
## `ncrecget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `recnum` | `c.long` | the record number to read. |
| `datap` | `@@` | pointer memory to hold one record's worth of data for all variables. |

```c
EXTERNL int ncrecget ( int ncid , long recnum , void * * datap )
```

**Result:** 0 for success, -1 for error.

**Call shape [`ncrecget`](../document.lm2#L65067):**

```lm2
document\netcdf\netcdf\ncrecget(input_ncid input_recnum input_datap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1706) · [netcdf.h:2151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2151)


<a id="method-capi_8d3813c95704c0f5"></a>
## `ncrecinq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `nrecvarsp` | `@int` | pointer that will get number of record variables. |
| `recvaridsp` | `@int` | pointer that will get array of record variable IDs. |
| `recsizesp` | `@c.long` | pointer that will get array of record dimension length. |

```c
EXTERNL int ncrecinq ( int ncid , int * nrecvarsp , int * recvaridsp , long * recsizesp )
```

**Result:** oldmode for success or -1 for failure.

**Call shape [`ncrecinq`](../document.lm2#L70970):**

```lm2
document\netcdf\netcdf\ncrecinq(input_ncid input_nrecvarsp input_recvaridsp input_recsizesp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1651) · [netcdf.h:2148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2148)


<a id="method-capi_ff7c2f6b919d93f9"></a>
## `ncrecput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `recnum` | `c.long` | the record number to write. |
| `datap` | `c.lmx_scientific_formats_netcdf_void_const_0fcde481e9` | pointer to one record's worth of data for all variables. |

```c
EXTERNL int ncrecput ( int ncid , long recnum , void * const * datap )
```

**Result:** 0 for success, -1 for error.

**Call shape [`ncrecput`](../document.lm2#L65052):**

```lm2
document\netcdf\netcdf\ncrecput(input_ncid input_recnum input_datap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1738) · [netcdf.h:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2154)


<a id="method-capi_118e895dd40cf210"></a>
## `ncredef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |

```c
EXTERNL int ncredef ( int ncid )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncredef`](../document.lm2#L63798):**

```lm2
document\netcdf\netcdf\ncredef(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L548) · [netcdf.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2051)


<a id="method-capi_b1bc7d42896f665e"></a>
## `ncsetfill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `fillmode` | `int` | NC_FILL or NC_NOFILL. |

```c
EXTERNL int ncsetfill ( int ncid , int fillmode )
```

**Result:** oldmode for success or -1 for failure.

**Call shape [`ncsetfill`](../document.lm2#L63816):**

```lm2
document\netcdf\netcdf\ncsetfill(input_ncid input_fillmode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1623) · [netcdf.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2048)


<a id="method-capi_c0e9b3ce4e55df32"></a>
## `ncsync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |

```c
EXTERNL int ncsync ( int ncid )
```

**Result:** 0 for success, -1 for failure.

**Call shape [`ncsync`](../document.lm2#L63804):**

```lm2
document\netcdf\netcdf\ncsync(input_ncid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L665) · [netcdf.h:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2057)


<a id="method-capi_4df8717902fc9622"></a>
## `nctypelen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `datatype` | `c.nc_type` | A netCDF atomic type. |

```c
EXTERNL int nctypelen ( nc_type datatype )
```

This v2 function is used in the nc_test program.

Find the length of a type. This is how much space is required by
the in memory to hold one element of this type.

**Result:** Length of the type in bytes, or -1 if type not found.

**Call shape [`nctypelen`](../document.lm2#L63627):**

```lm2
document\netcdf\netcdf\nctypelen(input_datatype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dvar.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvar.c#L1080) · [netcdf.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1989) · [netcdf.h:1991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1991)


<a id="method-capi_ecce0d206bc512e6"></a>
## `ncvardef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the variable. |
| `xtype` | `c.nc_type` | the data type of the variable. |
| `ndims` | `int` | the number of dimensions. |
| `dimidsp` | `c.lmx_scientific_formats_netcdf_readonly_int_98e7c0bcd3` | array of dimension IDs. |

```c
EXTERNL int ncvardef ( int ncid , const char * name , nc_type xtype , int ndims , const int * dimidsp )
```

**Result:** varid or -1 for failure.

**Call shape [`ncvardef`](../document.lm2#L64726):**

```lm2
document\netcdf\netcdf\ncvardef(input_ncid input_name input_xtype input_ndims input_dimidsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L840) · [netcdf.h:2104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2104)


<a id="method-capi_105cb237ef9768d9"></a>
## `ncvarget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `ip` | `@` | pointer to data. |

```c
EXTERNL int ncvarget ( int ncid , int varid , const long * startp , const long * countp , void * ip )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarget`](../document.lm2#L67004):**

```lm2
document\netcdf\netcdf\ncvarget(input_ncid input_varid input_startp input_countp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1066) · [netcdf.h:2125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2125)


<a id="method-capi_0c865f69cbc75cca"></a>
## `ncvarget1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of index values. |
| `ip` | `@` | pointer that will get data. |

```c
EXTERNL int ncvarget1 ( int ncid , int varid , const long * indexp , void * ip )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarget1`](../document.lm2#L67056):**

```lm2
document\netcdf\netcdf\ncvarget1(input_ncid input_varid input_indexp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L987) · [netcdf.h:2118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2118)


<a id="method-capi_42ecfed0dd66b69f"></a>
## `ncvargetg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of stride values. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of map values. |
| `ip` | `@` | pointer to data. |

```c
EXTERNL int ncvargetg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , void * ip )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvargetg`](../document.lm2#L66985):**

```lm2
document\netcdf\netcdf\ncvargetg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1286) · [netcdf.h:2141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2141)


<a id="method-capi_8a87ec1117a76e56"></a>
## `ncvargets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of stride values. |
| `ip` | `@` | pointer to data. |

```c
EXTERNL int ncvargets ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , void * ip )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvargets`](../document.lm2#L67025):**

```lm2
document\netcdf\netcdf\ncvargets(input_ncid input_varid input_startp input_countp input_stridep input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1161) · [netcdf.h:2133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2133)


<a id="method-capi_a2be2aa83bb08293"></a>
## `ncvarid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the name of the variable. |

```c
EXTERNL int ncvarid ( int ncid , const char * name )
```

**Result:** varid or -1 for failure.

**Call shape [`ncvarid`](../document.lm2#L64693):**

```lm2
document\netcdf\netcdf\ncvarid(input_ncid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L874) · [netcdf.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2108)


<a id="method-capi_bd9405dc21467ce6"></a>
## `ncvarinq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `name` | `@char` | pointer to array of char that will get name of variable. |
| `xtypep` | `@c.nc_type` | pointer that will get variable data type. |
| `ndimsp` | `@int` | pointer that will get number of dimensions. |
| `dimidsp` | `@int` | pointer to array that will get dimension IDs. |
| `nattsp` | `@int` | pointer that will get number of variable attributes. |

```c
EXTERNL int ncvarinq ( int ncid , int varid , char * name , nc_type * xtypep , int * ndimsp , int * dimidsp , int * nattsp )
```

**Result:** varid or -1 for failure.

**Call shape [`ncvarinq`](../document.lm2#L69962):**

```lm2
document\netcdf\netcdf\ncvarinq(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L902) · [netcdf.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2111)


<a id="method-capi_94d1e29f5b1d09b7"></a>
## `ncvarput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer to data. |

```c
EXTERNL int ncvarput ( int ncid , int varid , const long * startp , const long * countp , const void * op )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarput`](../document.lm2#L66962):**

```lm2
document\netcdf\netcdf\ncvarput(input_ncid input_varid input_startp input_countp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1024) · [netcdf.h:2121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2121)


<a id="method-capi_39b1f2ce5d6fc5f9"></a>
## `ncvarput1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `indexp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of index values. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer to data. |

```c
EXTERNL int ncvarput1 ( int ncid , int varid , const long * indexp , const void * op )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarput1`](../document.lm2#L66899):**

```lm2
document\netcdf\netcdf\ncvarput1(input_ncid input_varid input_indexp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L950) · [netcdf.h:2115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2115)


<a id="method-capi_5eb529f3dbea9c4e"></a>
## `ncvarputg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of stride values. |
| `imapp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of map values. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer to data. |

```c
EXTERNL int ncvarputg ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const long * imapp , const void * op )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarputg`](../document.lm2#L66922):**

```lm2
document\netcdf\netcdf\ncvarputg(input_ncid input_varid input_startp input_countp input_stridep input_imapp input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1213) · [netcdf.h:2137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2137)


<a id="method-capi_7dee1f9aa8798747"></a>
## `ncvarputs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `startp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of start values. |
| `countp` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of count values. |
| `stridep` | `c.lmx_scientific_formats_netcdf_readonly_long_08d362c2e1` | pointer to array of stride values. |
| `op` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | pointer to data. |

```c
EXTERNL int ncvarputs ( int ncid , int varid , const long * startp , const long * countp , const long * stridep , const void * op )
```

**Result:** 0 for success or -1 for failure.

**Call shape [`ncvarputs`](../document.lm2#L66943):**

```lm2
document\netcdf\netcdf\ncvarputs(input_ncid input_varid input_startp input_countp input_stridep input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1108) · [netcdf.h:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2129)


<a id="method-capi_7bcfe96656534401"></a>
## `ncvarrename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ncid` | `int` | file ID |
| `varid` | `int` | the variable ID. |
| `name` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | the new name. |

```c
EXTERNL int ncvarrename ( int ncid , int varid , const char * name )
```

**Result:** varid or -1 for failure.

**Call shape [`ncvarrename`](../document.lm2#L66554):**

```lm2
document\netcdf\netcdf\ncvarrename(input_ncid input_varid input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dv2i.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1359) · [netcdf.h:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2145)


<a id="method-capi_ff5310808baab0d2"></a>
## `util_initialize`

### Arguments

No arguments.

```c
static void util_initialize ( void )
```

**Native result:** `void`.

**Call shape [`util_initialize`](../document.lm2#L71560):**

```lm2
document\netcdf\netcdf\util_initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netcdf_vutils.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5719671dd8dbbeed"></a>
## `vlistexpand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistexpand ( VList * l )
```

**Native result:** `void`.

**Call shape [`vlistexpand`](../document.lm2#L71608):**

```lm2
document\netcdf\netcdf\vlistexpand(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6c2856cbdb1fcd5"></a>
## `vlistfirst`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void * vlistfirst ( VList * l )
```

**Native result:** `void *`.

**Call shape [`vlistfirst`](../document.lm2#L71600):**

```lm2
document\netcdf\netcdf\vlistfirst(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b8583f265ae9656"></a>
## `vlistfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistfree ( VList * l )
```

**Native result:** `void`.

**Call shape [`vlistfree`](../document.lm2#L71613):**

```lm2
document\netcdf\netcdf\vlistfree(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9a04dabbb2dc566"></a>
## `vlistfreeall`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |

```c
static void vlistfreeall ( VList * l )
```

**Native result:** `void`.

**Call shape [`vlistfreeall`](../document.lm2#L71618):**

```lm2
document\netcdf\netcdf\vlistfreeall(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3dc5c0526ad8445"></a>
## `vlistget`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |
| `index` | `size_t` | — |

```c
static void * vlistget ( VList * l , size_t index )
```

**Native result:** `void *`.

**Call shape [`vlistget`](../document.lm2#L71283):**

```lm2
document\netcdf\netcdf\vlistget(input_l input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea16cc0be2a84f21"></a>
## `vlistinsert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |
| `pos` | `size_t` | — |
| `elem` | `@` | — |

```c
static void vlistinsert ( VList * l , size_t pos , void * elem )
```

**Native result:** `void`.

**Call shape [`vlistinsert`](../document.lm2#L71307):**

```lm2
document\netcdf\netcdf\vlistinsert(input_l input_pos input_elem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24dd40c8bff6cc62"></a>
## `vlistnew`

### Arguments

No arguments.

```c
static VList * vlistnew ( void )
```

Forward

**Native result:** `VList *`.

**Call shape [`vlistnew`](../document.lm2#L71545):**

```lm2
document\netcdf\netcdf\vlistnew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netcdf_vutils.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L37) · [netcdf_vutils.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L38)


<a id="method-capi_926620eb57bfc2e1"></a>
## `vlistpush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |
| `elem` | `@` | — |

```c
static void vlistpush ( VList * l , void * elem )
```

**Native result:** `void`.

**Call shape [`vlistpush`](../document.lm2#L71271):**

```lm2
document\netcdf\netcdf\vlistpush(input_l input_elem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13977f82cee124a3"></a>
## `vlistremove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@c.VList` | — |
| `pos` | `size_t` | — |

```c
static void * vlistremove ( VList * l , size_t pos )
```

**Native result:** `void *`.

**Call shape [`vlistremove`](../document.lm2#L71294):**

```lm2
document\netcdf\netcdf\vlistremove(input_l input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd9e4e78ff86de1e"></a>
## `vsappend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `elem` | `c.lmx_scientific_formats_netcdf_readonly_char_939cac4f77` | — |

```c
static void vsappend ( VString * vs , const char elem )
```

**Native result:** `void`.

**Call shape [`vsappend`](../document.lm2#L71331):**

```lm2
document\netcdf\netcdf\vsappend(input_vs input_elem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_87ea651f35fc039f"></a>
## `vsappendn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `elem` | `c.lmx_scientific_formats_netcdf_readonly_char_1ffa234cc1` | — |
| `n` | `size_t` | — |

```c
static void vsappendn ( VString * vs , const char * elem , size_t n )
```

**Native result:** `void`.

**Call shape [`vsappendn`](../document.lm2#L71320):**

```lm2
document\netcdf\netcdf\vsappendn(input_vs input_elem input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6270f0a19da664c1"></a>
## `vsclone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static VString * vsclone ( VString * vs )
```

**Native result:** `VString *`.

**Call shape [`vsclone`](../document.lm2#L71628):**

```lm2
document\netcdf\netcdf\vsclone(input_vs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_882244810747fdac"></a>
## `vsexpand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static void vsexpand ( VString * vs )
```

**Native result:** `void`.

**Call shape [`vsexpand`](../document.lm2#L71645):**

```lm2
document\netcdf\netcdf\vsexpand(input_vs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d8a083a160de61b"></a>
## `vsextract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static char * vsextract ( VString * vs )
```

**Native result:** `char *`.

**Call shape [`vsextract`](../document.lm2#L71637):**

```lm2
document\netcdf\netcdf\vsextract(input_vs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_180b42b8c2548ae1"></a>
## `vsfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |

```c
static void vsfree ( VString * vs )
```

**Native result:** `void`.

**Call shape [`vsfree`](../document.lm2#L71650):**

```lm2
document\netcdf\netcdf\vsfree(input_vs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db764dd8d4e55a47"></a>
## `vsgetp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `index` | `size_t` | — |

```c
static char * vsgetp ( VString * vs , size_t index )
```

**Native result:** `char *`.

**Call shape [`vsgetp`](../document.lm2#L71356):**

```lm2
document\netcdf\netcdf\vsgetp(input_vs input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ac1f4db248178f0"></a>
## `vsinsertn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `pos` | `size_t` | where to insert; if pos > \|vs->content\| then expand vs. |
| `s` | `c.lmx_scientific_formats_netcdf_readonly_void_f78d128382` | — |
| `slen` | `size_t` | — |

```c
static void vsinsertn ( VString * vs , size_t pos , const void * s , size_t slen )
```

**Native result:** `void`.

**Call shape [`vsinsertn`](../document.lm2#L71391):**

```lm2
document\netcdf\netcdf\vsinsertn(input_vs input_pos input_s input_slen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L52) · [netcdf_vutils.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L253)


<a id="method-capi_373ec333ed3118bf"></a>
## `vsnew`

### Arguments

No arguments.

```c
static VString * vsnew ( void )
```

**Native result:** `VString *`.

**Call shape [`vsnew`](../document.lm2#L71553):**

```lm2
document\netcdf\netcdf\vsnew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netcdf_vutils.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc7e778c59af9dc7"></a>
## `vsremoven`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `pos` | `size_t` | where to remove; if pos > \|vs->content\| then do nothing |
| `elide` | `size_t` | no. of elems remove |

```c
static void vsremoven ( VString * vs , size_t pos , size_t elide )
```

**Native result:** `void`.

**Call shape [`vsremoven`](../document.lm2#L71404):**

```lm2
document\netcdf\netcdf\vsremoven(input_vs input_pos input_elide)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L53) · [netcdf_vutils.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L305) · [netcdf_vutils.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L304)


<a id="method-capi_8f4e0e45c56aebfe"></a>
## `vssetalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | the array to expand |
| `newalloc` | `size_t` | make sure alloc is at least this amount |

```c
static void vssetalloc ( VString * vs , size_t newalloc )
```

**Native result:** `void`.

**Call shape [`vssetalloc`](../document.lm2#L71366):**

```lm2
document\netcdf\netcdf\vssetalloc(input_vs input_newalloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L54) · [netcdf_vutils.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L335) · [netcdf_vutils.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L334)


<a id="method-capi_fb4d22ed06793bf1"></a>
## `vssetcontents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `contents` | `@char` | — |
| `length` | `size_t` | — |

```c
static void vssetcontents ( VString * vs , char * contents , size_t length )
```

**Native result:** `void`.

**Call shape [`vssetcontents`](../document.lm2#L71344):**

```lm2
document\netcdf\netcdf\vssetcontents(input_vs input_contents input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8767810bf7c623a"></a>
## `vssetlength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vs` | `@c.VString` | — |
| `newlen` | `size_t` | — |

```c
static void vssetlength ( VString * vs , size_t newlen )
```

**Native result:** `void`.

**Call shape [`vssetlength`](../document.lm2#L71376):**

```lm2
document\netcdf\netcdf\vssetlength(input_vs input_newlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netcdf_vutils.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
