# systems:cjson — method reference

Pinned source version: `v1.7.19`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `operation` | `const_char_ptr_const` | JSON Patch operation name, such as add, remove or replace. † |
| `path` | `const_char_ptr_const` | JSON Pointer identifying the location changed by the patch operation. † |
| `value` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

Utility for generating patch array entries.

**Native result:** `void`.

**Call shape [`cJSONUtils_AddPatchToArray`](../document.lm2#L64022):**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1136)

Source: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_AddPatchToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `patches` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

Returns 0 for success.

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatches`](../document.lm2#L63902):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1038)

Source: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_ApplyPatches](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `patches` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../document.lm2#L63908):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1067)

Source: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_ApplyPatchesCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `target` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

Given a root object and a target object, construct a pointer from one to the other.

**Native result:** `char *`.

**Call shape [`cJSONUtils_FindPointerFromObjectTo`](../document.lm2#L63829):**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-198)

Source: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_FindPointerFromObjectTo](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatch`](../document.lm2#L63679):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1473)

Source: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GenerateMergePatch](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../document.lm2#L63685):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1478)

Source: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GenerateMergePatchCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatches`](../document.lm2#L63692):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1281)

Source: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GeneratePatches](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../document.lm2#L63698):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1296)

Source: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GeneratePatchesCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `pointer` | `const_char_ptr` | JSON Pointer path identifying the value inside the document. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointer`](../document.lm2#L63921):**

```lm2
document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-348)

Source: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GetPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `pointer` | `const_char_ptr` | JSON Pointer path identifying the value inside the document. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointerCaseSensitive`](../document.lm2#L63927):**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-353)

Source: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_GetPointerCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patch` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

target will be modified by patch. return value is new ptr for target.

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatch`](../document.lm2#L64191):**

```lm2
document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1381)

Source: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_MergePatch](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patch` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatchCaseSensitive`](../document.lm2#L64197):**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1386)

Source: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_MergePatchCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

Sorts the members of the object into alphabetical order.

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObject`](../document.lm2#L63707):**

```lm2
document\json\cjson\cJSONUtils_SortObject(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1311)

Source: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_SortObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObjectCaseSensitive`](../document.lm2#L63712):**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON_Utils.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1316)

Source: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSONUtils_SortObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddArrayToObject`](../document.lm2#L63939):**

```lm2
document\json\cjson\AddArrayToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2231)

Source: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddArrayToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |
| `boolean` | `const_cJSON_bool` | Boolean value represented by the created JSON node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddBoolToObject`](../document.lm2#L63979):**

```lm2
document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2171)

Source: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddBoolToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddFalseToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_AddFalseToObject`](../document.lm2#L63945):**

```lm2
document\json\cjson\AddFalseToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2159)

Source: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddFalseToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272)


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToArray`](../document.lm2#L64492):**

```lm2
document\json\cjson\AddItemReferenceToArray(input_array input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2115)

Source: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddItemReferenceToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToObject`](../document.lm2#L64257):**

```lm2
document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2125)

Source: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddItemReferenceToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )
```

Append item to the specified array/object.

**Native result:** `cJSON_bool`.

**Upstream usage excerpt:**

```c

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_AddItemToArray`](../document.lm2#L64499):**

```lm2
document\json\cjson\AddItemToArray(input_array input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2046)

Source: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddItemToArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Upstream usage excerpt:**

```c

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_AddItemToObject`](../document.lm2#L64264):**

```lm2
document\json\cjson\AddItemToObject(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2104)

Source: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddItemToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229)


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemToObjectCS`](../document.lm2#L64274):**

```lm2
document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2110)

Source: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddItemToObjectCS](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddNullToObject`](../document.lm2#L63953):**

```lm2
document\json\cjson\AddNullToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2135)

Source: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddNullToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |
| `number` | `const_double` | Numeric value stored in the JSON number node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNumberToObject ( cJSON * const object , const char * const name , const double number )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c
/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_AddNumberToObject`](../document.lm2#L64036):**

```lm2
document\json\cjson\AddNumberToObject(input_object input_name input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2183)

Source: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddNumberToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274)


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddObjectToObject`](../document.lm2#L63959):**

```lm2
document\json\cjson\AddObjectToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2219)

Source: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddObjectToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |
| `raw` | `const_char_ptr_const` | Already serialized JSON fragment stored without parsing or escaping. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddRawToObject`](../document.lm2#L63993):**

```lm2
document\json\cjson\AddRawToObject(input_object input_name input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2207)

Source: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddRawToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |
| `string` | `const_char_ptr_const` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddStringToObject ( cJSON * const object , const char * const name , const char * const string )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_AddStringToObject`](../document.lm2#L64006):**

```lm2
document\json\cjson\AddStringToObject(input_object input_name input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2195)

Source: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddStringToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275)


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const_char_ptr_const` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddTrueToObject`](../document.lm2#L63965):**

```lm2
document\json\cjson\AddTrueToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2147)

Source: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_AddTrueToObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `b` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `case_sensitive` | `const_cJSON_bool` | Nonzero compares object-member names with case sensitivity. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_Compare`](../document.lm2#L64052):**

```lm2
document\json\cjson\Compare(input_a input_b input_case_sensitive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3057)

Source: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Compare](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)


<a id="method-capi_ddc3525e2fb4c934"></a>
## `cJSON_CreateArray`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArray ( void )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_CreateArray`](../document.lm2#L64448):**

```lm2
document\json\cjson\CreateArray()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2583)

Source: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209)


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateArrayReference`](../document.lm2#L64550):**

```lm2
document\json\cjson\CreateArrayReference(input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2556)

Source: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateArrayReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)


<a id="method-capi_0ec1f23e77ce61c8"></a>
## `cJSON_CreateBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `boolean` | `cJSON_bool` | Boolean value represented by the created JSON node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateBool ( cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateBool`](../document.lm2#L63656):**

```lm2
document\json\cjson\CreateBool(input_boolean)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2479)

Source: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateBool](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const_double_ptr` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateDoubleArray`](../document.lm2#L64139):**

```lm2
document\json\cjson\CreateDoubleArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2686)

Source: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateDoubleArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFalse`](../document.lm2#L64453):**

```lm2
document\json\cjson\CreateFalse()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2468)

Source: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateFalse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const_float_ptr` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFloatArray`](../document.lm2#L64151):**

```lm2
document\json\cjson\CreateFloatArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2646)

Source: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateFloatArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const_int_ptr` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )
```

These utilities create an Array of count items. The parameter count cannot be greater than the number of elements in the number array, otherwise array access will be out of bounds.

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c

/* Our matrix: */
root = cJSON_CreateArray();
for (i = 0; i < 3; i++)
{
    cJSON_AddItemToArray(root, cJSON_CreateIntArray(numbers[i], 3));
}

/* cJSON_ReplaceItemInArray(root, 1, cJSON_CreateString("Replacement")); */

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_CreateIntArray`](../document.lm2#L64165):**

```lm2
document\json\cjson\CreateIntArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2606)

Source: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateIntArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

These calls create a cJSON item of the appropriate type.

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateNull`](../document.lm2#L64459):**

```lm2
document\json\cjson\CreateNull()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2446)

Source: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateNull](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)


<a id="method-capi_72fec9bea70cfa89"></a>
## `cJSON_CreateNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num` | `double` | Numeric value stored in the JSON number node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNumber ( double num )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateNumber`](../document.lm2#L63875):**

```lm2
document\json\cjson\CreateNumber(input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2490)

Source: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateNumber](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)


<a id="method-capi_06f026ea9c0a7001"></a>
## `cJSON_CreateObject`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObject ( void )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c
volatile double zero = 0.0;

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_CreateObject`](../document.lm2#L64464):**

```lm2
document\json\cjson\CreateObject()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2594)

Source: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210)


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateObjectReference`](../document.lm2#L64556):**

```lm2
document\json\cjson\CreateObjectReference(input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2545)

Source: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateObjectReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `raw` | `const_char_ptr` | Already serialized JSON fragment stored without parsing or escaping. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

raw json

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateRaw`](../document.lm2#L63840):**

```lm2
document\json\cjson\CreateRaw(input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2566)

Source: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateRaw](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateString ( const char * string )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c

/* Here we construct some JSON standards, from the JSON site. */

/* Our "Video" datatype: */
root = cJSON_CreateObject();
cJSON_AddItemToObject(root, "name", cJSON_CreateString("Jack (\"Bee\") Nimble"));
cJSON_AddItemToObject(root, "format", fmt = cJSON_CreateObject());
cJSON_AddStringToObject(fmt, "type", "rect");
cJSON_AddNumberToObject(fmt, "width", 1920);
cJSON_AddNumberToObject(fmt, "height", 1080);
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_CreateString`](../document.lm2#L63849):**

```lm2
document\json\cjson\CreateString(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2516)

Source: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateString](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206)


<a id="method-capi_6a4825ad69241e2d"></a>
## `cJSON_CreateStringArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strings` | `const_char_ptr_const_ptr` | Input string array copied into JSON string elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringArray ( const char * const * strings , int count )
```

**Native result:** `cJSON *`.

**Upstream usage excerpt:**

```c
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our "days of the week" array: */
root = cJSON_CreateStringArray(strings, 7);

if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_CreateStringArray`](../document.lm2#L64099):**

```lm2
document\json\cjson\CreateStringArray(input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2726)

Source: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateStringArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225)


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

Create a string where valuestring references a string so it will not be freed by cJSON_Delete

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateStringReference`](../document.lm2#L63855):**

```lm2
document\json\cjson\CreateStringReference(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2533)

Source: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateStringReference](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateTrue`](../document.lm2#L64469):**

```lm2
document\json\cjson\CreateTrue()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2457)

Source: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_CreateTrue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )
```

Delete a cJSON entity and all subentities.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
cJSON_AddFalseToObject (fmt, "interlace");
cJSON_AddNumberToObject(fmt, "frame rate", 24);

/* Print to text */
if (print_preallocated(root) != 0) {
    cJSON_Delete(root);
    exit(EXIT_FAILURE);
}
cJSON_Delete(root);

/* Our "days of the week" array: */
root = cJSON_CreateStringArray(strings, 7);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_Delete`](../document.lm2#L64508):**

```lm2
document\json\cjson\Delete(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-253)

Source: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171) · [test.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L179)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Delete](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171)


<a id="method-capi_5516e9f341108c34"></a>
## `cJSON_DeleteItemFromArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `which` | `int` | Zero-based position of the JSON array element to access or modify. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromArray ( cJSON * array , int which )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromArray`](../document.lm2#L64329):**

```lm2
document\json\cjson\DeleteItemFromArray(input_array input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2289)

Source: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DeleteItemFromArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObject`](../document.lm2#L64225):**

```lm2
document\json\cjson\DeleteItemFromObject(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2308)

Source: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DeleteItemFromObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../document.lm2#L64231):**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2313)

Source: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DeleteItemFromObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)


<a id="method-capi_96fd59068a047c58"></a>
## `cJSON_DetachItemFromArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `which` | `int` | Zero-based position of the JSON array element to access or modify. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromArray ( cJSON * array , int which )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromArray`](../document.lm2#L64319):**

```lm2
document\json\cjson\DetachItemFromArray(input_array input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2279)

Source: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DetachItemFromArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObject`](../document.lm2#L64209):**

```lm2
document\json\cjson\DetachItemFromObject(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2294)

Source: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DetachItemFromObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../document.lm2#L64215):**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2301)

Source: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DetachItemFromObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

Remove/Detach items from Arrays/Objects.

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemViaPointer`](../document.lm2#L64178):**

```lm2
document\json\cjson\DetachItemViaPointer(input_parent input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2243)

Source: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_DetachItemViaPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `recurse` | `cJSON_bool` | Nonzero recursively duplicates child nodes as well as the selected node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

Duplicate a cJSON item

**Native result:** `cJSON *`.

**Call shape [`cJSON_Duplicate`](../document.lm2#L64382):**

```lm2
document\json\cjson\Duplicate(input_item input_recurse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2769)

Source: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Duplicate](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `index` | `int` | Zero-based position of the JSON array element to access or modify. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetArrayItem`](../document.lm2#L64407):**

```lm2
document\json\cjson\GetArrayItem(input_array input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1926)

Source: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetArrayItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

Returns the number of items in an array (or object).

**Native result:** `int`.

**Call shape [`cJSON_GetArraySize`](../document.lm2#L64541):**

```lm2
document\json\cjson\GetArraySize(input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1884)

Source: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetArraySize](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

**Native result:** `const char *`.

**Call shape [`cJSON_GetErrorPtr`](../document.lm2#L64434):**

```lm2
document\json\cjson\GetErrorPtr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-94)

Source: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetErrorPtr](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Native result:** `double`.

**Call shape [`cJSON_GetNumberValue`](../document.lm2#L63807):**

```lm2
document\json\cjson\GetNumberValue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-109)

Source: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetNumberValue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr_const` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

Get item "string" from object. Case insensitive.

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItem`](../document.lm2#L64065):**

```lm2
document\json\cjson\GetObjectItem(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1968)

Source: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetObjectItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr_const` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItemCaseSensitive`](../document.lm2#L64071):**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1973)

Source: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetObjectItemCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

Check item type and return its value

**Native result:** `char *`.

**Call shape [`cJSON_GetStringValue`](../document.lm2#L63817):**

```lm2
document\json\cjson\GetStringValue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-99)

Source: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_GetStringValue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_HasObjectItem`](../document.lm2#L64394):**

```lm2
document\json\cjson\HasObjectItem(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1978)

Source: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_HasObjectItem](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hooks` | `@cJSON_Hooks` | Allocation/free callback pair used for cJSON-owned memory. † |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

Supply malloc, realloc and free functions to cJSON

**Native result:** `void`.

**Call shape [`cJSON_InitHooks`](../document.lm2#L64518):**

```lm2
document\json\cjson\InitHooks(input_hooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-209)

Source: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_InitHooks](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `which` | `int` | Zero-based position of the JSON array element to access or modify. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_InsertItemInArray ( cJSON * array , int which , cJSON * newitem )
```

Update array items.

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_InsertItemInArray`](../document.lm2#L64344):**

```lm2
document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2319)

Source: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_InsertItemInArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsArray`](../document.lm2#L63752):**

```lm2
document\json\cjson\IsArray(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3027)

Source: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsBool`](../document.lm2#L63757):**

```lm2
document\json\cjson\IsBool(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2988)

Source: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsBool](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsFalse`](../document.lm2#L63762):**

```lm2
document\json\cjson\IsFalse(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2967)

Source: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsFalse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

These functions check the type of an item

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsInvalid`](../document.lm2#L63768):**

```lm2
document\json\cjson\IsInvalid(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2957)

Source: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsInvalid](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNull`](../document.lm2#L63773):**

```lm2
document\json\cjson\IsNull(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2997)

Source: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsNull](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNumber`](../document.lm2#L63778):**

```lm2
document\json\cjson\IsNumber(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3007)

Source: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsNumber](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsObject`](../document.lm2#L63783):**

```lm2
document\json\cjson\IsObject(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3037)

Source: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsRaw`](../document.lm2#L63788):**

```lm2
document\json\cjson\IsRaw(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3047)

Source: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsRaw](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsString`](../document.lm2#L63793):**

```lm2
document\json\cjson\IsString(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3017)

Source: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsString](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const_cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsTrue`](../document.lm2#L63798):**

```lm2
document\json\cjson\IsTrue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2977)

Source: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_IsTrue](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@char` | Mutable JSON text whose insignificant whitespace and supported comments are removed in place. † |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

**Native result:** `void`.

**Call shape [`cJSON_Minify`](../document.lm2#L64530):**

```lm2
document\json\cjson\Minify(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2909)

Source: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Minify](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | Input JSON text to parse into a tree of values. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

Supply a block of JSON, and this returns a cJSON object you can interrogate.

**Native result:** `cJSON *`.

**Call shape [`cJSON_Parse`](../document.lm2#L63865):**

```lm2
document\json\cjson\Parse(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1222)

Source: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Parse](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | Input JSON text to parse into a tree of values. † |
| `buffer_length` | `size_t` | Number of accessible bytes in the input JSON buffer. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLength`](../document.lm2#L64111):**

```lm2
document\json\cjson\ParseWithLength(input_value input_buffer_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1227)

Source: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ParseWithLength](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | Input JSON text to parse into a tree of values. † |
| `buffer_length` | `size_t` | Number of accessible bytes in the input JSON buffer. † |
| `return_parse_end` | `const_char_ptr_ptr` | Receives the position after the parsed value, or the error position on failure. † |
| `require_null_terminated` | `cJSON_bool` | Nonzero requires the parsed JSON value to be followed by the terminating zero. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLengthOpts`](../document.lm2#L64127):**

```lm2
document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1142)

Source: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ParseWithLengthOpts](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const_char_ptr` | Input JSON text to parse into a tree of values. † |
| `return_parse_end` | `const_char_ptr_ptr` | Receives the position after the parsed value, or the error position on failure. † |
| `require_null_terminated` | `cJSON_bool` | Nonzero requires the parsed JSON value to be followed by the terminating zero. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithOpts`](../document.lm2#L64087):**

```lm2
document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1126)

Source: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ParseWithOpts](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )
```

Render a cJSON entity to text for transfer/storage.

**Native result:** `char *`.

**Upstream usage excerpt:**

```c
char *buf_fail = NULL;
size_t len = 0;
size_t len_fail = 0;

/* formatted print */
out = cJSON_Print(root);

/* create buffer to succeed */
/* the extra 5 bytes are because of inaccuracies when reserving memory */
len = strlen(out) + 5;
buf = (char*)malloc(len);
if (buf == NULL)
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_Print`](../document.lm2#L64566):**

```lm2
document\json\cjson\Print(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1302)

Source: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162) · [test.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L53)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Print](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `prebuffer` | `int` | Initial output-buffer capacity estimate in bytes before automatic growth. † |
| `fmt` | `cJSON_bool` | Nonzero requests formatted output with indentation and whitespace. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

**Native result:** `char *`.

**Call shape [`cJSON_PrintBuffered`](../document.lm2#L64423):**

```lm2
document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1312)

Source: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_PrintBuffered](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `buffer` | `@char` | Caller-provided destination for the serialized JSON text. † |
| `length` | `const_int` | Capacity of the caller-provided output buffer in bytes. † |
| `format` | `const_cJSON_bool` | Nonzero requests indented, human-readable output. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )
```

NOTE: cJSON is not always 100% accurate in estimating how much memory it will use, so to be safe allocate 5 bytes more than you actually need

**Native result:** `cJSON_bool`.

**Upstream usage excerpt:**

```c
    printf("Failed to allocate memory.\n");
    exit(1);
}

/* Print to buffer */
if (!cJSON_PrintPreallocated(root, buf, (int)len, 1)) {
    printf("cJSON_PrintPreallocated failed!\n");
    if (strcmp(out, buf) != 0) {
        printf("cJSON_PrintPreallocated not the same as cJSON_Print!\n");
        printf("cJSON_Print result:\n%s\n", out);
        printf("cJSON_PrintPreallocated result:\n%s\n", buf);
    }
    free(out);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_PrintPreallocated`](../document.lm2#L64369):**

```lm2
document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1343)

Source: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169) · [test.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L75)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_PrintPreallocated](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@const_cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

Render a cJSON entity to text for transfer/storage without any formatting.

**Native result:** `char *`.

**Call shape [`cJSON_PrintUnformatted`](../document.lm2#L64572):**

```lm2
document\json\cjson\PrintUnformatted(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1307)

Source: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_PrintUnformatted](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)


<a id="method-capi_e8fcbd1498ab55f2"></a>
## `cJSON_ReplaceItemInArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `which` | `int` | Zero-based position of the JSON array element to access or modify. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInArray ( cJSON * array , int which , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInArray`](../document.lm2#L64351):**

```lm2
document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2402)

Source: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ReplaceItemInArray](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObject`](../document.lm2#L64287):**

```lm2
document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2435)

Source: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ReplaceItemInObject](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const_char_ptr` | Name of the JSON object member selected or stored by this operation. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../document.lm2#L64294):**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2440)

Source: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ReplaceItemInObjectCaseSensitive](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `cJSON_ptr_const` | Node representing a JSON value and its links within a JSON object or array. † |
| `replacement` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemViaPointer`](../document.lm2#L63889):**

```lm2
document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2353)

Source: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_ReplaceItemViaPointer](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `number` | `double` | Numeric value stored in the JSON number node. † |

**LMX result type:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

helper for the cJSON_SetNumberValue macro

**Native result:** `double`.

**Call shape [`cJSON_SetNumberHelper`](../document.lm2#L64307):**

```lm2
document\json\cjson\SetNumberHelper(input_object input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-411)

Source: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_SetNumberHelper](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `valuestring` | `const_char_ptr` | Replacement string value copied into the existing JSON string node. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

**Native result:** `char *`.

**Call shape [`cJSON_SetValuestring`](../document.lm2#L64243):**

```lm2
document\json\cjson\SetValuestring(input_object input_valuestring)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-430)

Source: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_SetValuestring](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
CJSON_PUBLIC ( const char * ) cJSON_Version ( void )
```

returns the version of cJSON as a string

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c
}

int CJSON_CDECL main(void)
{
    /* print the version */
    printf("Version: %s\n", cJSON_Version());

    /* Now some samplecode for building objects concisely: */
    create_objects();

    return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`cJSON_Version`](../document.lm2#L64440):**

```lm2
document\json\cjson\Version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cJSON.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-124)

Source: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147) · [test.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_Version](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147)


<a id="method-capi_82f823ad5301e890"></a>
## `cJSON_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@` | Memory allocated with cJSON's configured allocator to release. † |

```c
CJSON_PUBLIC ( void ) cJSON_free ( void * object )
```

**Native result:** `void`.

**Call shape [`cJSON_free`](../document.lm2#L64478):**

```lm2
document\json\cjson\free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3187)

Source: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_free](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested from cJSON's configured allocator. † |

**LMX result type:** `@`.

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

**Native result:** `void *`.

**Call shape [`cJSON_malloc`](../document.lm2#L64583):**

```lm2
document\json\cjson\malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cJSON.c:3182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3182)

Source: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: cjson: cJSON_malloc](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)
