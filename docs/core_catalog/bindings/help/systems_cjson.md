# systems:cjson — method reference

Pinned source version: `v1.7.19`. License: MIT.

<a id="example"></a>
## LMX example · `cJSON_GetArraySize`

Parse JSON `[1,2,3]` and verify that the result is an array. Find the zero-based index of its last item.

```lm2
LastItemIndex:
    const: @document\json\cjson\cJSON: items
    return: int
    run:
        int: length := document\json\cjson\GetArraySize(items)
        return: length - 1
```

The array has three items, giving last index 2. An empty array gives −1.

[`cJSON_GetArraySize`](#method-capi_7996a557560719f4)

## Practical examples

- [Read a numeric JSON array](#scenario-data_json_array_total)
- [Build JSON and read it back](#scenario-data_json_build_roundtrip)
- [Apply JSON Patch operations](#scenario-data_json_patch)

## Function examples

[`cJSONUtils_GeneratePatches`](#worked-capi_da0dc2df211ea13d) · [`cJSON_AddNumberToObject`](#worked-capi_baa5a20a052977bd) · [`cJSON_GetNumberValue`](#worked-capi_298964f847a81abd) · [`cJSON_ParseWithLength`](#worked-capi_38d234b288ea6b0c)

[`cJSON_Print`](#worked-capi_daa1ad85f1c3d335) · [`cJSON_Version`](#worked-capi_f06f233d0a8ebb48)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

Utility for generating patch array entries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `operation` | `const: @char` | JSON Patch operation name, such as add, remove or replace. † |
| `path` | `const: @char` | JSON Pointer identifying the location changed by the patch operation. † |
| `value` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

**Native result:** `void`.

**Call shape [`cJSONUtils_AddPatchToArray`](../document.lm2#L64080):**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
```

**C implementation:** [cJSON_Utils.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1136)

Source: [cJSON_Utils.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-41) · [LMX adapter: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069) · [cJSON_Utils.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-42) · [LMX adapter: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:42 (cjson: cJSONUtils_AddPatchToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-42) · [LMX adapter: document.lm2:64069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64069)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

Returns 0 for success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patches` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatches`](../document.lm2#L63960):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
```

**C implementation:** [cJSON_Utils.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1038)

Source: [cJSON_Utils.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-43) · [LMX adapter: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952) · [cJSON_Utils.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-44) · [LMX adapter: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:44 (cjson: cJSONUtils_ApplyPatches)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-44) · [LMX adapter: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patches` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../document.lm2#L63966):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
```

**C implementation:** [cJSON_Utils.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1067)

Source: [cJSON_Utils.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-45) · [LMX adapter: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:45 (cjson: cJSONUtils_ApplyPatchesCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-45) · [LMX adapter: document.lm2:63952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63952)

<a id="scenario-data_json_patch"></a>
**Apply JSON Patch operations**

JSON Patch represents edits as an array of operations. Replace a task priority and append another tag without rebuilding the entire document.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonPatch:
    return: int
    run:
        []char: taskJson := "{\"priority\":1,\"tags\":[\"todo\"]}\0"
        []char: changesJson := "[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]\0"
        []char: priorityKey := "priority\0"
        []char: tagsKey := "tags\0"
        @document\json\cjson\cJSON: root := document\json\Parse(@taskJson[0])
        @document\json\cjson\cJSON: patch := document\json\Parse(@changesJson[0])
        Standard\assert(root != 0 && patch != 0)
        Standard\assert(document\json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
        Standard\assert(document\json\GetNumberValue(document\json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
        Standard\assert(document\json\GetArraySize(document\json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
        @char: encoded := document\json\PrintUnformatted(root)
        Standard\assert(encoded != 0)
        Standard\puts(encoded)
        document\json\free(encoded)
        document\json\Delete(patch)
        document\json\Delete(root)
        return: 0
```

The priority becomes 3 and the tag array contains two elements. Print the updated document and release both it and the patch array.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=en&ref=main#line-1)


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

Given a root object and a target object, construct a pointer from one to the other.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `target` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

**Native result:** `char *`.

**Call shape [`cJSONUtils_FindPointerFromObjectTo`](../document.lm2#L63887):**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
```

**C implementation:** [cJSON_Utils.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-198)

Source: [cJSON_Utils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-77) · [LMX adapter: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879) · [cJSON_Utils.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-78) · [LMX adapter: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:78 (cjson: cJSONUtils_FindPointerFromObjectTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-78) · [LMX adapter: document.lm2:63879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63879)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatch`](../document.lm2#L63767):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
```

**C implementation:** [cJSON_Utils.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1473)

Source: [cJSON_Utils.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-73) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759) · [cJSON_Utils.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-74) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:74 (cjson: cJSONUtils_GenerateMergePatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-74) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../document.lm2#L63773):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
```

**C implementation:** [cJSON_Utils.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1478)

Source: [cJSON_Utils.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-75) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:75 (cjson: cJSONUtils_GenerateMergePatchCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-75) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatches`](../document.lm2#L63780):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
```

<a id="worked-capi_da0dc2df211ea13d"></a>
**LMX example · `cJSONUtils_GeneratePatches`**

Save the address returned by `cJSONUtils_GeneratePatches` and check it before accessing the data.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\cJSONUtils_GeneratePatches(from to)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [cJSON_Utils.c:1281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1281)

Source: [cJSON_Utils.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-38) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759) · [cJSON_Utils.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-39) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:39 (cjson: cJSONUtils_GeneratePatches)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-39) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `to` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../document.lm2#L63786):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
```

**C implementation:** [cJSON_Utils.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1296)

Source: [cJSON_Utils.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-40) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:40 (cjson: cJSONUtils_GeneratePatchesCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-40) · [LMX adapter: document.lm2:63759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63759)


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `pointer` | `const: @char` | JSON Pointer path identifying the value inside the document. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointer`](../document.lm2#L63979):**

```lm2
document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
```

**C implementation:** [cJSON_Utils.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-348)

Source: [cJSON_Utils.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-33) · [LMX adapter: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971) · [cJSON_Utils.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-34) · [LMX adapter: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:34 (cjson: cJSONUtils_GetPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-34) · [LMX adapter: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `pointer` | `const: @char` | JSON Pointer path identifying the value inside the document. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointerCaseSensitive`](../document.lm2#L63985):**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
```

**C implementation:** [cJSON_Utils.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-353)

Source: [cJSON_Utils.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-35) · [LMX adapter: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:35 (cjson: cJSONUtils_GetPointerCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-35) · [LMX adapter: document.lm2:63971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63971)


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

target will be modified by patch. return value is new ptr for target.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patch` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatch`](../document.lm2#L64253):**

```lm2
document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
```

**C implementation:** [cJSON_Utils.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1381)

Source: [cJSON_Utils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-69) · [LMX adapter: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245) · [cJSON_Utils.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-70) · [LMX adapter: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:70 (cjson: cJSONUtils_MergePatch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-70) · [LMX adapter: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `patch` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatchCaseSensitive`](../document.lm2#L64259):**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
```

**C implementation:** [cJSON_Utils.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1386)

Source: [cJSON_Utils.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-71) · [LMX adapter: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:71 (cjson: cJSONUtils_MergePatchCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-71) · [LMX adapter: document.lm2:64245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64245)


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

Sorts the members of the object into alphabetical order.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObject`](../document.lm2#L63795):**

```lm2
document\json\cjson\cJSONUtils_SortObject(input_object)
```

**C implementation:** [cJSON_Utils.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1311)

Source: [cJSON_Utils.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-80) · [LMX adapter: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790) · [cJSON_Utils.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-81) · [LMX adapter: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:81 (cjson: cJSONUtils_SortObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-81) · [LMX adapter: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObjectCaseSensitive`](../document.lm2#L63800):**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
```

**C implementation:** [cJSON_Utils.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1316)

Source: [cJSON_Utils.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-82) · [LMX adapter: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON_Utils.h:82 (cjson: cJSONUtils_SortObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-82) · [LMX adapter: document.lm2:63790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63790)


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddArrayToObject`](../document.lm2#L63997):**

```lm2
document\json\cjson\AddArrayToObject(input_object input_name)
```

**C implementation:** [cJSON.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2231)

Source: [cJSON.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-278) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:278 (cjson: cJSON_AddArrayToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-278) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |
| `boolean` | `const: cJSON_bool` | Boolean value represented by the created JSON node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddBoolToObject`](../document.lm2#L64037):**

```lm2
document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
```

**C implementation:** [cJSON.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2171)

Source: [cJSON.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-273) · [LMX adapter: document.lm2:64028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64028)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:273 (cjson: cJSON_AddBoolToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-273) · [LMX adapter: document.lm2:64028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64028)


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |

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

Example license — MIT.

**Call shape [`cJSON_AddFalseToObject`](../document.lm2#L64003):**

```lm2
document\json\cjson\AddFalseToObject(input_object input_name)
```

**C implementation:** [cJSON.c:2159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2159)

Source: [cJSON.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-272) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990) · [test.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-174)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:272 (cjson: cJSON_AddFalseToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-272) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToArray`](../document.lm2#L64554):**

```lm2
document\json\cjson\AddItemReferenceToArray(input_array input_item)
```

**C implementation:** [cJSON.c:2115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2115)

Source: [cJSON.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-234) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545) · [cJSON.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-235) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:235 (cjson: cJSON_AddItemReferenceToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-235) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToObject`](../document.lm2#L64319):**

```lm2
document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
```

**C implementation:** [cJSON.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2125)

Source: [cJSON.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-236) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:236 (cjson: cJSON_AddItemReferenceToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-236) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

Append item to the specified array/object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )
```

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

Example license — MIT.

**Call shape [`cJSON_AddItemToArray`](../document.lm2#L64561):**

```lm2
document\json\cjson\AddItemToArray(input_array input_item)
```

**C implementation:** [cJSON.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2046)

Source: [cJSON.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-227) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545) · [cJSON.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-228) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545) · [test.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:228 (cjson: cJSON_AddItemToArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-228) · [LMX adapter: document.lm2:64545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64545)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |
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

Example license — MIT.

**Call shape [`cJSON_AddItemToObject`](../document.lm2#L64326):**

```lm2
document\json\cjson\AddItemToObject(input_object input_string input_item)
```

**C implementation:** [cJSON.c:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2104)

Source: [cJSON.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-229) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310) · [test.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:229 (cjson: cJSON_AddItemToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-229) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemToObjectCS`](../document.lm2#L64336):**

```lm2
document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
```

**C implementation:** [cJSON.c:2110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2110)

Source: [cJSON.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-230) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310) · [cJSON.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-233) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:233 (cjson: cJSON_AddItemToObjectCS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-233) · [LMX adapter: document.lm2:64310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64310)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddNullToObject`](../document.lm2#L64011):**

```lm2
document\json\cjson\AddNullToObject(input_object input_name)
```

**C implementation:** [cJSON.c:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2135)

Source: [cJSON.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-268) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990) · [cJSON.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-270) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:270 (cjson: cJSON_AddNullToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-270) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |
| `number` | `const: double` | Numeric value stored in the JSON number node. † |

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

Example license — MIT.

**Call shape [`cJSON_AddNumberToObject`](../document.lm2#L64094):**

```lm2
document\json\cjson\AddNumberToObject(input_object input_name input_number)
```

<a id="worked-capi_baa5a20a052977bd"></a>
**LMX example · `cJSON_AddNumberToObject`**

Save the address returned by `AddNumberToObject` and check it before accessing the data.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\AddNumberToObject(object name number)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [cJSON.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2183)

Source: [cJSON.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-274) · [LMX adapter: document.lm2:64085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64085) · [test.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-172)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:274 (cjson: cJSON_AddNumberToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-274) · [LMX adapter: document.lm2:64085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64085)


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddObjectToObject`](../document.lm2#L64017):**

```lm2
document\json\cjson\AddObjectToObject(input_object input_name)
```

**C implementation:** [cJSON.c:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2219)

Source: [cJSON.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-277) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:277 (cjson: cJSON_AddObjectToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-277) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |
| `raw` | `const: @char` | Already serialized JSON fragment stored without parsing or escaping. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddRawToObject`](../document.lm2#L64051):**

```lm2
document\json\cjson\AddRawToObject(input_object input_name input_raw)
```

**C implementation:** [cJSON.c:2207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2207)

Source: [cJSON.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-276) · [LMX adapter: document.lm2:64042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64042)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:276 (cjson: cJSON_AddRawToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-276) · [LMX adapter: document.lm2:64042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64042)


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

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

Example license — MIT.

**Call shape [`cJSON_AddStringToObject`](../document.lm2#L64064):**

```lm2
document\json\cjson\AddStringToObject(input_object input_name input_string)
```

**C implementation:** [cJSON.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2195)

Source: [cJSON.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-275) · [LMX adapter: document.lm2:64055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64055) · [test.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-171)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:275 (cjson: cJSON_AddStringToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-275) · [LMX adapter: document.lm2:64055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64055)


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `name` | `const: @char` | Object-member name assigned to the newly added JSON value. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddTrueToObject`](../document.lm2#L64023):**

```lm2
document\json\cjson\AddTrueToObject(input_object input_name)
```

**C implementation:** [cJSON.c:2147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2147)

Source: [cJSON.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-271) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:271 (cjson: cJSON_AddTrueToObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-271) · [LMX adapter: document.lm2:63990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63990)


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `b` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `case_sensitive` | `const: cJSON_bool` | Nonzero compares object-member names with case sensitivity. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_Compare`](../document.lm2#L64110):**

```lm2
document\json\cjson\Compare(input_a input_b input_case_sensitive)
```

**C implementation:** [cJSON.c:3057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3057)

Source: [cJSON.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-259) · [LMX adapter: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099) · [cJSON.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-261) · [LMX adapter: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:261 (cjson: cJSON_Compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-261) · [LMX adapter: document.lm2:64099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64099)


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

Example license — MIT.

**Call shape [`cJSON_CreateArray`](../document.lm2#L64510):**

```lm2
document\json\cjson\CreateArray()
```

**C implementation:** [cJSON.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2583)

Source: [cJSON.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-209) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [test.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-194)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:209 (cjson: cJSON_CreateArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-209) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateArrayReference`](../document.lm2#L64612):**

```lm2
document\json\cjson\CreateArrayReference(input_child)
```

**C implementation:** [cJSON.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2556)

Source: [cJSON.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-218) · [LMX adapter: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:218 (cjson: cJSON_CreateArrayReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-218) · [LMX adapter: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)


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

**Call shape [`cJSON_CreateBool`](../document.lm2#L63754):**

```lm2
document\json\cjson\CreateBool(input_boolean)
```

**C implementation:** [cJSON.c:2479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2479)

Source: [cJSON.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-204) · [LMX adapter: document.lm2:63749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63749)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:204 (cjson: cJSON_CreateBool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-204) · [LMX adapter: document.lm2:63749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63749)


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const: @double` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateDoubleArray`](../document.lm2#L64201):**

```lm2
document\json\cjson\CreateDoubleArray(input_numbers input_count)
```

**C implementation:** [cJSON.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2686)

Source: [cJSON.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-224) · [LMX adapter: document.lm2:64194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64194)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:224 (cjson: cJSON_CreateDoubleArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-224) · [LMX adapter: document.lm2:64194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64194)


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFalse`](../document.lm2#L64515):**

```lm2
document\json\cjson\CreateFalse()
```

**C implementation:** [cJSON.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2468)

Source: [cJSON.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-203) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:203 (cjson: cJSON_CreateFalse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-203) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const: @float` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFloatArray`](../document.lm2#L64213):**

```lm2
document\json\cjson\CreateFloatArray(input_numbers input_count)
```

**C implementation:** [cJSON.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2646)

Source: [cJSON.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-223) · [LMX adapter: document.lm2:64206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64206)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:223 (cjson: cJSON_CreateFloatArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-223) · [LMX adapter: document.lm2:64206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64206)


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

These utilities create an Array of count items. The parameter count cannot be greater than the number of elements in the number array, otherwise array access will be out of bounds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `const: @int` | Input numeric array copied into JSON number elements. † |
| `count` | `int` | Number of input elements to include in the JSON array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )
```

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

Example license — MIT.

**Call shape [`cJSON_CreateIntArray`](../document.lm2#L64227):**

```lm2
document\json\cjson\CreateIntArray(input_numbers input_count)
```

**C implementation:** [cJSON.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2606)

Source: [cJSON.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-220) · [LMX adapter: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218) · [cJSON.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-222) · [LMX adapter: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218) · [test.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:222 (cjson: cJSON_CreateIntArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-222) · [LMX adapter: document.lm2:64218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

These calls create a cJSON item of the appropriate type.

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateNull`](../document.lm2#L64521):**

```lm2
document\json\cjson\CreateNull()
```

**C implementation:** [cJSON.c:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2446)

Source: [cJSON.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-200) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [cJSON.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-201) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:201 (cjson: cJSON_CreateNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-201) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)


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

**Call shape [`cJSON_CreateNumber`](../document.lm2#L63933):**

```lm2
document\json\cjson\CreateNumber(input_num)
```

**C implementation:** [cJSON.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2490)

Source: [cJSON.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-205) · [LMX adapter: document.lm2:63928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63928)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:205 (cjson: cJSON_CreateNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-205) · [LMX adapter: document.lm2:63928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63928)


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

Example license — MIT.

**Call shape [`cJSON_CreateObject`](../document.lm2#L64526):**

```lm2
document\json\cjson\CreateObject()
```

**C implementation:** [cJSON.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2594)

Source: [cJSON.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-210) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505) · [test.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-168)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:210 (cjson: cJSON_CreateObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-210) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateObjectReference`](../document.lm2#L64618):**

```lm2
document\json\cjson\CreateObjectReference(input_child)
```

**C implementation:** [cJSON.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2545)

Source: [cJSON.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-215) · [LMX adapter: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607) · [cJSON.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-217) · [LMX adapter: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:217 (cjson: cJSON_CreateObjectReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-217) · [LMX adapter: document.lm2:64607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64607)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

raw json

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `raw` | `const: @char` | Already serialized JSON fragment stored without parsing or escaping. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateRaw`](../document.lm2#L63898):**

```lm2
document\json\cjson\CreateRaw(input_raw)
```

**C implementation:** [cJSON.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2566)

Source: [cJSON.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-207) · [LMX adapter: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892) · [cJSON.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-208) · [LMX adapter: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:208 (cjson: cJSON_CreateRaw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-208) · [LMX adapter: document.lm2:63892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63892)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |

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

Example license — MIT.

**Call shape [`cJSON_CreateString`](../document.lm2#L63907):**

```lm2
document\json\cjson\CreateString(input_string)
```

**C implementation:** [cJSON.c:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2516)

Source: [cJSON.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-206) · [LMX adapter: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902) · [test.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:206 (cjson: cJSON_CreateString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-206) · [LMX adapter: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)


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

Example license — MIT.

**Call shape [`cJSON_CreateStringArray`](../document.lm2#L64159):**

```lm2
document\json\cjson\CreateStringArray(input_strings input_count)
```

**C implementation:** [cJSON.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2726)

Source: [cJSON.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-225) · [LMX adapter: document.lm2:64152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64152) · [test.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:225 (cjson: cJSON_CreateStringArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-225) · [LMX adapter: document.lm2:64152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64152)


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

Create a string where valuestring references a string so it will not be freed by cJSON_Delete

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateStringReference`](../document.lm2#L63913):**

```lm2
document\json\cjson\CreateStringReference(input_string)
```

**C implementation:** [cJSON.c:2533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2533)

Source: [cJSON.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-212) · [LMX adapter: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902) · [cJSON.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-214) · [LMX adapter: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:214 (cjson: cJSON_CreateStringReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-214) · [LMX adapter: document.lm2:63902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63902)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Arguments

No arguments.

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateTrue`](../document.lm2#L64531):**

```lm2
document\json\cjson\CreateTrue()
```

**C implementation:** [cJSON.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2457)

Source: [cJSON.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-202) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:202 (cjson: cJSON_CreateTrue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-202) · [LMX adapter: document.lm2:64505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

Delete a cJSON entity and all subentities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

```c
CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )
```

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

Example license — MIT.

**Call shape [`cJSON_Delete`](../document.lm2#L64570):**

```lm2
document\json\cjson\Delete(input_item)
```

**C implementation:** [cJSON.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-253)

Source: [cJSON.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-170) · [LMX adapter: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565) · [cJSON.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-171) · [LMX adapter: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565) · [test.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-179)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:171 (cjson: cJSON_Delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-171) · [LMX adapter: document.lm2:64565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64565)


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

**Call shape [`cJSON_DeleteItemFromArray`](../document.lm2#L64391):**

```lm2
document\json\cjson\DeleteItemFromArray(input_array input_which)
```

**C implementation:** [cJSON.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2289)

Source: [cJSON.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-241) · [LMX adapter: document.lm2:64385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64385)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:241 (cjson: cJSON_DeleteItemFromArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-241) · [LMX adapter: document.lm2:64385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64385)


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObject`](../document.lm2#L64287):**

```lm2
document\json\cjson\DeleteItemFromObject(input_object input_string)
```

**C implementation:** [cJSON.c:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2308)

Source: [cJSON.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-244) · [LMX adapter: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:244 (cjson: cJSON_DeleteItemFromObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-244) · [LMX adapter: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../document.lm2#L64293):**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
```

**C implementation:** [cJSON.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2313)

Source: [cJSON.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-245) · [LMX adapter: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:245 (cjson: cJSON_DeleteItemFromObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-245) · [LMX adapter: document.lm2:64281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)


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

**Call shape [`cJSON_DetachItemFromArray`](../document.lm2#L64381):**

```lm2
document\json\cjson\DetachItemFromArray(input_array input_which)
```

**C implementation:** [cJSON.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2279)

Source: [cJSON.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-240) · [LMX adapter: document.lm2:64374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64374)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:240 (cjson: cJSON_DetachItemFromArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-240) · [LMX adapter: document.lm2:64374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64374)


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObject`](../document.lm2#L64271):**

```lm2
document\json\cjson\DetachItemFromObject(input_object input_string)
```

**C implementation:** [cJSON.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2294)

Source: [cJSON.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-242) · [LMX adapter: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:242 (cjson: cJSON_DetachItemFromObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-242) · [LMX adapter: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../document.lm2#L64277):**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
```

**C implementation:** [cJSON.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2301)

Source: [cJSON.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-243) · [LMX adapter: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:243 (cjson: cJSON_DetachItemFromObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-243) · [LMX adapter: document.lm2:64264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64264)


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

Remove/Detach items from Arrays/Objects.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemViaPointer`](../document.lm2#L64240):**

```lm2
document\json\cjson\DetachItemViaPointer(input_parent input_item)
```

**C implementation:** [cJSON.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2243)

Source: [cJSON.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-238) · [LMX adapter: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232) · [cJSON.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-239) · [LMX adapter: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:239 (cjson: cJSON_DetachItemViaPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-239) · [LMX adapter: document.lm2:64232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64232)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

Duplicate a cJSON item

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `recurse` | `cJSON_bool` | Nonzero recursively duplicates child nodes as well as the selected node. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_Duplicate`](../document.lm2#L64444):**

```lm2
document\json\cjson\Duplicate(input_item input_recurse)
```

**C implementation:** [cJSON.c:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2769)

Source: [cJSON.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-254) · [LMX adapter: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436) · [cJSON.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-255) · [LMX adapter: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:255 (cjson: cJSON_Duplicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-255) · [LMX adapter: document.lm2:64436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64436)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `index` | `int` | Zero-based position of the JSON array element to access or modify. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetArrayItem`](../document.lm2#L64469):**

```lm2
document\json\cjson\GetArrayItem(input_array input_index)
```

**C implementation:** [cJSON.c:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1926)

Source: [cJSON.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-175) · [LMX adapter: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461) · [cJSON.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-176) · [LMX adapter: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:176 (cjson: cJSON_GetArrayItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-176) · [LMX adapter: document.lm2:64461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64461)

<a id="scenario-data_json_array_total"></a>
**Read a numeric JSON array**

Find the price array in a JSON document and visit its elements. Read the array size instead of assuming how many items the document contains.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonArrayTotal:
    return: int
    run:
        []char: pricesJson := "{\"prices\":[12,18,7]}\0"
        []char: pricesKey := "prices\0"
        @document\json\cjson\cJSON: root := document\json\Parse(@pricesJson[0])
        Standard\assert(root != 0)
        @document\json\cjson\cJSON: prices := document\json\GetObjectItemCaseSensitive(root, @pricesKey[0])
        Standard\assert(document\json\IsArray(prices))
        int: count := document\json\GetArraySize(prices)
        double: total := 0
        int: i := 0
        while: i < count
            total := total + document\json\GetNumberValue(document\json\GetArrayItem(prices, i))
            i := i + 1
        Standard\assert(count = 3 && total = 37)
        document\json\Delete(root)
        Standard\assert(count = 3 && total = 37)
        Standard\puts("prices: 3, total: 37")
        return: 0
```

The values 12, 18 and 7 sum to 37. Deleting the root also releases its array and elements; the program prints prices: 3, total: 37.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

Returns the number of items in an array (or object).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `int`.

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

**Native result:** `int`.

**Call shape [`cJSON_GetArraySize`](../document.lm2#L64603):**

```lm2
document\json\cjson\GetArraySize(input_array)
```

**C implementation:** [cJSON.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1884)

Source: [cJSON.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-173) · [LMX adapter: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597) · [cJSON.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-174) · [LMX adapter: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:174 (cjson: cJSON_GetArraySize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-174) · [LMX adapter: document.lm2:64597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64597)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

**Native result:** `const char *`.

**Call shape [`cJSON_GetErrorPtr`](../document.lm2#L64496):**

```lm2
document\json\cjson\GetErrorPtr()
```

**C implementation:** [cJSON.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-94)

Source: [cJSON.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-181) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489) · [cJSON.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-182) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:182 (cjson: cJSON_GetErrorPtr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-182) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Native result:** `double`.

**Call shape [`cJSON_GetNumberValue`](../document.lm2#L63865):**

```lm2
document\json\cjson\GetNumberValue(input_item)
```

<a id="worked-capi_298964f847a81abd"></a>
**LMX example · `cJSON_GetNumberValue`**

The number node item stores a unit price of 12.5. Find the cost of three items.

```lm2
double: unitPrice := document\json\cjson\GetNumberValue(item)
double: total := 3.0 * unitPrice
```

The total is 37.5. Check the node type first because other types yield NaN.

**C implementation:** [cJSON.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-109)

Source: [cJSON.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-186) · [LMX adapter: document.lm2:63860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63860)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:186 (cjson: cJSON_GetNumberValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-186) · [LMX adapter: document.lm2:63860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63860)


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

Get item "string" from object. Case insensitive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItem`](../document.lm2#L64123):**

```lm2
document\json\cjson\GetObjectItem(input_object input_string)
```

**C implementation:** [cJSON.c:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1968)

Source: [cJSON.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-177) · [LMX adapter: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115) · [cJSON.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-178) · [LMX adapter: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:178 (cjson: cJSON_GetObjectItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-178) · [LMX adapter: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItemCaseSensitive`](../document.lm2#L64129):**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
```

**C implementation:** [cJSON.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1973)

Source: [cJSON.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-179) · [LMX adapter: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:179 (cjson: cJSON_GetObjectItemCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-179) · [LMX adapter: document.lm2:64115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64115)


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

Check item type and return its value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

**Native result:** `char *`.

**Call shape [`cJSON_GetStringValue`](../document.lm2#L63875):**

```lm2
document\json\cjson\GetStringValue(input_item)
```

**C implementation:** [cJSON.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-99)

Source: [cJSON.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-184) · [LMX adapter: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869) · [cJSON.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-185) · [LMX adapter: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:185 (cjson: cJSON_GetStringValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-185) · [LMX adapter: document.lm2:63869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63869)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_HasObjectItem`](../document.lm2#L64456):**

```lm2
document\json\cjson\HasObjectItem(input_object input_string)
```

**C implementation:** [cJSON.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1978)

Source: [cJSON.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-180) · [LMX adapter: document.lm2:64449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64449)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:180 (cjson: cJSON_HasObjectItem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-180) · [LMX adapter: document.lm2:64449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64449)


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

Supply malloc, realloc and free functions to cJSON

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hooks` | `@cJSON_Hooks` | Allocation/free callback pair used for cJSON-owned memory. † |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

**Native result:** `void`.

**Call shape [`cJSON_InitHooks`](../document.lm2#L64580):**

```lm2
document\json\cjson\InitHooks(input_hooks)
```

**C implementation:** [cJSON.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-209)

Source: [cJSON.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-149) · [LMX adapter: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575) · [cJSON.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-150) · [LMX adapter: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:150 (cjson: cJSON_InitHooks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-150) · [LMX adapter: document.lm2:64575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64575)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

Update array items.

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

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_InsertItemInArray`](../document.lm2#L64406):**

```lm2
document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
```

**C implementation:** [cJSON.c:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2319)

Source: [cJSON.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-247) · [LMX adapter: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396) · [cJSON.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-248) · [LMX adapter: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:248 (cjson: cJSON_InsertItemInArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-248) · [LMX adapter: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsArray`](../document.lm2#L63810):**

```lm2
document\json\cjson\IsArray(input_item)
```

**C implementation:** [cJSON.c:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3027)

Source: [cJSON.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-196) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:196 (cjson: cJSON_IsArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-196) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsBool`](../document.lm2#L63815):**

```lm2
document\json\cjson\IsBool(input_item)
```

**C implementation:** [cJSON.c:2988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2988)

Source: [cJSON.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-192) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:192 (cjson: cJSON_IsBool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-192) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsFalse`](../document.lm2#L63820):**

```lm2
document\json\cjson\IsFalse(input_item)
```

**C implementation:** [cJSON.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2967)

Source: [cJSON.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-190) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:190 (cjson: cJSON_IsFalse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-190) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

These functions check the type of an item

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsInvalid`](../document.lm2#L63826):**

```lm2
document\json\cjson\IsInvalid(input_item)
```

**C implementation:** [cJSON.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2957)

Source: [cJSON.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-188) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805) · [cJSON.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-189) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:189 (cjson: cJSON_IsInvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-189) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNull`](../document.lm2#L63831):**

```lm2
document\json\cjson\IsNull(input_item)
```

**C implementation:** [cJSON.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2997)

Source: [cJSON.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-193) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:193 (cjson: cJSON_IsNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-193) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNumber`](../document.lm2#L63836):**

```lm2
document\json\cjson\IsNumber(input_item)
```

**C implementation:** [cJSON.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3007)

Source: [cJSON.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-194) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:194 (cjson: cJSON_IsNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-194) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsObject`](../document.lm2#L63841):**

```lm2
document\json\cjson\IsObject(input_item)
```

**C implementation:** [cJSON.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3037)

Source: [cJSON.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-197) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:197 (cjson: cJSON_IsObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-197) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsRaw`](../document.lm2#L63846):**

```lm2
document\json\cjson\IsRaw(input_item)
```

**C implementation:** [cJSON.c:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3047)

Source: [cJSON.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-198) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:198 (cjson: cJSON_IsRaw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-198) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsString`](../document.lm2#L63851):**

```lm2
document\json\cjson\IsString(input_item)
```

**C implementation:** [cJSON.c:3017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3017)

Source: [cJSON.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-195) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:195 (cjson: cJSON_IsString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-195) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsTrue`](../document.lm2#L63856):**

```lm2
document\json\cjson\IsTrue(input_item)
```

**C implementation:** [cJSON.c:2977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2977)

Source: [cJSON.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-191) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:191 (cjson: cJSON_IsTrue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-191) · [LMX adapter: document.lm2:63805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63805)


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@char` | Mutable JSON text whose insignificant whitespace and supported comments are removed in place. † |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

**Native result:** `void`.

**Call shape [`cJSON_Minify`](../document.lm2#L64592):**

```lm2
document\json\cjson\Minify(input_json)
```

**C implementation:** [cJSON.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2909)

Source: [cJSON.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-263) · [LMX adapter: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585) · [cJSON.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-266) · [LMX adapter: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:266 (cjson: cJSON_Minify)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-266) · [LMX adapter: document.lm2:64585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64585)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

Supply a block of JSON, and this returns a cJSON object you can interrogate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | Input JSON text to parse into a tree of values. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_Parse`](../document.lm2#L63923):**

```lm2
document\json\cjson\Parse(input_value)
```

**C implementation:** [cJSON.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1222)

Source: [cJSON.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-153) · [LMX adapter: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917) · [cJSON.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-154) · [LMX adapter: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:154 (cjson: cJSON_Parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-154) · [LMX adapter: document.lm2:63917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63917)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | Input JSON text to parse into a tree of values. † |
| `buffer_length` | `size_t` | Number of accessible bytes in the input JSON buffer. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLength`](../document.lm2#L64171):**

```lm2
document\json\cjson\ParseWithLength(input_value input_buffer_length)
```

<a id="worked-capi_38d234b288ea6b0c"></a>
**LMX example · `cJSON_ParseWithLength`**

Save the address returned by `ParseWithLength` and check it before accessing the data.

```lm2
@document\json\cjson\cJSON: address := document\json\cjson\ParseWithLength(givenValue buffer_length)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [cJSON.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1227)

Source: [cJSON.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-155) · [LMX adapter: document.lm2:64164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64164)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:155 (cjson: cJSON_ParseWithLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-155) · [LMX adapter: document.lm2:64164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64164)


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | Input JSON text to parse into a tree of values. † |
| `buffer_length` | `size_t` | Number of accessible bytes in the input JSON buffer. † |
| `return_parse_end` | `const: @@char` | Receives the position after the parsed value, or the error position on failure. † |
| `require_null_terminated` | `cJSON_bool` | Nonzero requires the parsed JSON value to be followed by the terminating zero. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLengthOpts`](../document.lm2#L64189):**

```lm2
document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
```

**C implementation:** [cJSON.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1142)

Source: [cJSON.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-159) · [LMX adapter: document.lm2:64176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64176)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:159 (cjson: cJSON_ParseWithLengthOpts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-159) · [LMX adapter: document.lm2:64176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64176)


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @char` | Input JSON text to parse into a tree of values. † |
| `return_parse_end` | `const: @@char` | Receives the position after the parsed value, or the error position on failure. † |
| `require_null_terminated` | `cJSON_bool` | Nonzero requires the parsed JSON value to be followed by the terminating zero. † |

**LMX result type:** `@cJSON`.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithOpts`](../document.lm2#L64147):**

```lm2
document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
```

**C implementation:** [cJSON.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1126)

Source: [cJSON.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-157) · [LMX adapter: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134) · [cJSON.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-158) · [LMX adapter: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:158 (cjson: cJSON_ParseWithOpts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-158) · [LMX adapter: document.lm2:64134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64134)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

Render a cJSON entity to text for transfer/storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )
```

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

Example license — MIT.

**Call shape [`cJSON_Print`](../document.lm2#L64628):**

```lm2
document\json\cjson\Print(input_item)
```

<a id="worked-capi_daa1ad85f1c3d335"></a>
**LMX example · `cJSON_Print`**

Save the address returned by `Print` and check it before accessing the data.

```lm2
@char: address := document\json\cjson\Print(item)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [cJSON.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1302)

Source: [cJSON.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-161) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622) · [cJSON.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-162) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622) · [test.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-53)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:162 (cjson: cJSON_Print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-162) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `prebuffer` | `int` | Initial output-buffer capacity estimate in bytes before automatic growth. † |
| `fmt` | `cJSON_bool` | Nonzero requests formatted output with indentation and whitespace. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

**Native result:** `char *`.

**Call shape [`cJSON_PrintBuffered`](../document.lm2#L64485):**

```lm2
document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
```

**C implementation:** [cJSON.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1312)

Source: [cJSON.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-165) · [LMX adapter: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474) · [cJSON.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-166) · [LMX adapter: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:166 (cjson: cJSON_PrintBuffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-166) · [LMX adapter: document.lm2:64474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64474)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

NOTE: cJSON is not always 100% accurate in estimating how much memory it will use, so to be safe allocate 5 bytes more than you actually need

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `buffer` | `@char` | Caller-provided destination for the serialized JSON text. † |
| `length` | `const: int` | Capacity of the caller-provided output buffer in bytes. † |
| `format` | `const: cJSON_bool` | Nonzero requests indented, human-readable output. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )
```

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

Example license — MIT.

**Call shape [`cJSON_PrintPreallocated`](../document.lm2#L64431):**

```lm2
document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
```

**C implementation:** [cJSON.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1343)

Source: [cJSON.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-168) · [LMX adapter: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418) · [cJSON.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-169) · [LMX adapter: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418) · [test.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-75)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:169 (cjson: cJSON_PrintPreallocated)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-169) · [LMX adapter: document.lm2:64418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

Render a cJSON entity to text for transfer/storage without any formatting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

**Native result:** `char *`.

**Call shape [`cJSON_PrintUnformatted`](../document.lm2#L64634):**

```lm2
document\json\cjson\PrintUnformatted(input_item)
```

**C implementation:** [cJSON.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1307)

Source: [cJSON.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-163) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622) · [cJSON.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-164) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:164 (cjson: cJSON_PrintUnformatted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-164) · [LMX adapter: document.lm2:64622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64622)

<a id="scenario-data_json_build_roundtrip"></a>
**Build JSON and read it back**

Create an object from individual fields and serialize it. The library escapes quotes inside the name; parse the resulting string and compare the new tree with the original.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

JsonBuildRoundtrip:
    return: int
    run:
        []char: nameKey := "name\0"
        []char: personName := "Ada \"L.\"\0"
        []char: tasksKey := "tasks\0"
        @document\json\cjson\cJSON: root := document\json\CreateObject()
        Standard\assert(root != 0)
        Standard\assert(document\json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
        Standard\assert(document\json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
        @char: encoded := document\json\PrintUnformatted(root)
        Standard\assert(encoded != 0)
        Standard\assert(Standard\strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
        @document\json\cjson\cJSON: restored := document\json\Parse(encoded)
        Standard\assert(restored != 0 && document\json\Compare(root, restored, 1))
        Standard\puts(encoded)
        document\json\Delete(restored)
        document\json\free(encoded)
        document\json\Delete(root)
        return: 0
```

The two trees are equal. The serialized string and the trees are independently owned, so release all three after printing the result.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=en&ref=main#line-1)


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

**Call shape [`cJSON_ReplaceItemInArray`](../document.lm2#L64413):**

```lm2
document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
```

**C implementation:** [cJSON.c:2402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2402)

Source: [cJSON.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-250) · [LMX adapter: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:250 (cjson: cJSON_ReplaceItemInArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-250) · [LMX adapter: document.lm2:64396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64396)


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObject`](../document.lm2#L64349):**

```lm2
document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
```

**C implementation:** [cJSON.c:2435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2435)

Source: [cJSON.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-251) · [LMX adapter: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:251 (cjson: cJSON_ReplaceItemInObject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-251) · [LMX adapter: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `string` | `const: @char` | Name of the JSON object member selected or stored by this operation. † |
| `newitem` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../document.lm2#L64356):**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
```

**C implementation:** [cJSON.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2440)

Source: [cJSON.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-252) · [LMX adapter: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:252 (cjson: cJSON_ReplaceItemInObjectCaseSensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-252) · [LMX adapter: document.lm2:64340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64340)


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `item` | `const: @cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `replacement` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |

**LMX result type:** `cJSON_bool`.

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemViaPointer`](../document.lm2#L63947):**

```lm2
document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
```

**C implementation:** [cJSON.c:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2353)

Source: [cJSON.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-249) · [LMX adapter: document.lm2:63938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63938)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:249 (cjson: cJSON_ReplaceItemViaPointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-249) · [LMX adapter: document.lm2:63938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63938)


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

helper for the cJSON_SetNumberValue macro

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `number` | `double` | Numeric value stored in the JSON number node. † |

**LMX result type:** `double`.

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

**Native result:** `double`.

**Call shape [`cJSON_SetNumberHelper`](../document.lm2#L64369):**

```lm2
document\json\cjson\SetNumberHelper(input_object input_number)
```

**C implementation:** [cJSON.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-411)

Source: [cJSON.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-282) · [LMX adapter: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361) · [cJSON.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-283) · [LMX adapter: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:283 (cjson: cJSON_SetNumberHelper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-283) · [LMX adapter: document.lm2:64361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64361)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@cJSON` | Node representing a JSON value and its links within a JSON object or array. † |
| `valuestring` | `const: @char` | Replacement string value copied into the existing JSON string node. † |

**LMX result type:** `@char`.

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

**Native result:** `char *`.

**Call shape [`cJSON_SetValuestring`](../document.lm2#L64305):**

```lm2
document\json\cjson\SetValuestring(input_object input_valuestring)
```

**C implementation:** [cJSON.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-430)

Source: [cJSON.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-285) · [LMX adapter: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297) · [cJSON.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-286) · [LMX adapter: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:286 (cjson: cJSON_SetValuestring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-286) · [LMX adapter: document.lm2:64297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64297)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

returns the version of cJSON as a string

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
CJSON_PUBLIC ( const char * ) cJSON_Version ( void )
```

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

Example license — MIT.

**Call shape [`cJSON_Version`](../document.lm2#L64502):**

```lm2
document\json\cjson\Version()
```

<a id="worked-capi_f06f233d0a8ebb48"></a>
**LMX example · `cJSON_Version`**

Save the address returned by `Version` and check it before accessing the data.

```lm2
const: @char: address := document\json\cjson\Version()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [cJSON.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-124)

Source: [cJSON.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-146) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489) · [cJSON.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-147) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489) · [test.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:147 (cjson: cJSON_Version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-147) · [LMX adapter: document.lm2:64489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64489)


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

**Call shape [`cJSON_free`](../document.lm2#L64540):**

```lm2
document\json\cjson\free(input_object)
```

**C implementation:** [cJSON.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3187)

Source: [cJSON.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-300) · [LMX adapter: document.lm2:64536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64536)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:300 (cjson: cJSON_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-300) · [LMX adapter: document.lm2:64536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64536)


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested from cJSON's configured allocator. † |

**LMX result type:** `@`.

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`cJSON_malloc`](../document.lm2#L64645):**

```lm2
document\json\cjson\malloc(input_size)
```

**C implementation:** [cJSON.c:3182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3182)

Source: [cJSON.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-298) · [LMX adapter: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639) · [cJSON.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-299) · [LMX adapter: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: cJSON.h:299 (cjson: cJSON_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-299) · [LMX adapter: document.lm2:64639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64639)
