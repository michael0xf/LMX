# systems:cjson — method reference

Pinned source version: `v1.7.19`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_a07c7d30624aa936"></a>
## `cJSONUtils_AddPatchToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `operation` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `path` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `value` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )
```

Utility for generating patch array entries.

**Native result:** `void`.

**Call shape [`cJSONUtils_AddPatchToArray`](../document.lm2#L58245):**

```lm2
document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)


<a id="method-capi_6f3e6a0190bcb582"></a>
## `cJSONUtils_ApplyPatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `patches` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )
```

Returns 0 for success.

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatches`](../document.lm2#L58310):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)


<a id="method-capi_0d65ca09e311aefb"></a>
## `cJSONUtils_ApplyPatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `patches` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )
```

**Native result:** `int`.

**Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../document.lm2#L58316):**

```lm2
document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49935e5612b8f5ae"></a>
## `cJSONUtils_FindPointerFromObjectTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |
| `target` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )
```

Given a root object and a target object, construct a pointer from one to the other.

**Native result:** `char *`.

**Call shape [`cJSONUtils_FindPointerFromObjectTo`](../document.lm2#L58150):**

```lm2
document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)


<a id="method-capi_fb19933555533426"></a>
## `cJSONUtils_GenerateMergePatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `to` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )
```

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatch`](../document.lm2#L57988):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)


<a id="method-capi_fdea25977f4a30bd"></a>
## `cJSONUtils_GenerateMergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `to` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../document.lm2#L57994):**

```lm2
document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da0dc2df211ea13d"></a>
## `cJSONUtils_GeneratePatches`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `to` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )
```

NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatches`](../document.lm2#L58001):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)


<a id="method-capi_c1342475a3494547"></a>
## `cJSONUtils_GeneratePatchesCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `to` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../document.lm2#L58007):**

```lm2
document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1489abc5688aab5d"></a>
## `cJSONUtils_GetPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `pointer` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )
```

Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointer`](../document.lm2#L58209):**

```lm2
document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)


<a id="method-capi_1081368bfd397ef5"></a>
## `cJSONUtils_GetPointerCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `pointer` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_GetPointerCaseSensitive`](../document.lm2#L58215):**

```lm2
document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3027d21dc7dec654"></a>
## `cJSONUtils_MergePatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@c.cJSON` | — |
| `patch` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )
```

target will be modified by patch. return value is new ptr for target.

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatch`](../document.lm2#L58566):**

```lm2
document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)


<a id="method-capi_5e58eb7d4eeafcb5"></a>
## `cJSONUtils_MergePatchCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `target` | `@c.cJSON` | — |
| `patch` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )
```

**Native result:** `cJSON *`.

**Call shape [`cJSONUtils_MergePatchCaseSensitive`](../document.lm2#L58572):**

```lm2
document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fefb9b455083d88c"></a>
## `cJSONUtils_SortObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )
```

Sorts the members of the object into alphabetical order.

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObject`](../document.lm2#L58016):**

```lm2
document\json\cjson\cJSONUtils_SortObject(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)


<a id="method-capi_9981830564d954f0"></a>
## `cJSONUtils_SortObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )
```

**Native result:** `void`.

**Call shape [`cJSONUtils_SortObjectCaseSensitive`](../document.lm2#L58021):**

```lm2
document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c928ad112b484a48"></a>
## `cJSON_AddArrayToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddArrayToObject`](../document.lm2#L58257):**

```lm2
document\json\cjson\AddArrayToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae503c3f6aa00f53"></a>
## `cJSON_AddBoolToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `boolean` | `c.lmx_systems_cjson_readonly_cJSON_bool_65627fd002` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddBoolToObject`](../document.lm2#L58229):**

```lm2
document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_619bfe8fef63a269"></a>
## `cJSON_AddFalseToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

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

**Call shape [`cJSON_AddFalseToObject`](../document.lm2#L58263):**

```lm2
document\json\cjson\AddFalseToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4e1b120b313bb47"></a>
## `cJSON_AddItemReferenceToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `item` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )
```

Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToArray`](../document.lm2#L58813):**

```lm2
document\json\cjson\AddItemReferenceToArray(input_array input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)


<a id="method-capi_ccb9c7b509eb5562"></a>
## `cJSON_AddItemReferenceToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `item` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemReferenceToObject`](../document.lm2#L58632):**

```lm2
document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef79228db58cf768"></a>
## `cJSON_AddItemToArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `item` | `@c.cJSON` | — |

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

**Call shape [`cJSON_AddItemToArray`](../document.lm2#L58820):**

```lm2
document\json\cjson\AddItemToArray(input_array input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)


<a id="method-capi_a7bba9352476a968"></a>
## `cJSON_AddItemToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `item` | `@c.cJSON` | — |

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

**Call shape [`cJSON_AddItemToObject`](../document.lm2#L58639):**

```lm2
document\json\cjson\AddItemToObject(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f0b8b8e2e420729"></a>
## `cJSON_AddItemToObjectCS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `item` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )
```

Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_AddItemToObjectCS`](../document.lm2#L58649):**

```lm2
document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)


<a id="method-capi_0b051d5f7a7d4b73"></a>
## `cJSON_AddNullToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )
```

Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddNullToObject`](../document.lm2#L58271):**

```lm2
document\json\cjson\AddNullToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)


<a id="method-capi_baa5a20a052977bd"></a>
## `cJSON_AddNumberToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `number` | `c.lmx_systems_cjson_readonly_double_7d5280293d` | — |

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

**Call shape [`cJSON_AddNumberToObject`](../document.lm2#L58297):**

```lm2
document\json\cjson\AddNumberToObject(input_object input_name input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad1fcafe6f903629"></a>
## `cJSON_AddObjectToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddObjectToObject`](../document.lm2#L58277):**

```lm2
document\json\cjson\AddObjectToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b2aade8d745c3fa"></a>
## `cJSON_AddRawToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `raw` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddRawToObject`](../document.lm2#L58344):**

```lm2
document\json\cjson\AddRawToObject(input_object input_name input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_123a39cfe586905a"></a>
## `cJSON_AddStringToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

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

**Call shape [`cJSON_AddStringToObject`](../document.lm2#L58357):**

```lm2
document\json\cjson\AddStringToObject(input_object input_name input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96b4a336b95e6828"></a>
## `cJSON_AddTrueToObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `name` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_AddTrueToObject`](../document.lm2#L58283):**

```lm2
document\json\cjson\AddTrueToObject(input_object input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f265bd96daedb57"></a>
## `cJSON_Compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |
| `b` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |
| `case_sensitive` | `c.lmx_systems_cjson_readonly_cJSON_bool_65627fd002` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )
```

Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_Compare`](../document.lm2#L58427):**

```lm2
document\json\cjson\Compare(input_a input_b input_case_sensitive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)


<a id="method-capi_ddc3525e2fb4c934"></a>
## `cJSON_CreateArray`

### Arguments

No arguments.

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

**Call shape [`cJSON_CreateArray`](../document.lm2#L58769):**

```lm2
document\json\cjson\CreateArray()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12d7a6c318ff6b47"></a>
## `cJSON_CreateArrayReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateArrayReference`](../document.lm2#L58041):**

```lm2
document\json\cjson\CreateArrayReference(input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ec1f23e77ce61c8"></a>
## `cJSON_CreateBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `boolean` | `c.cJSON_bool` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateBool ( cJSON_bool boolean )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateBool`](../document.lm2#L57975):**

```lm2
document\json\cjson\CreateBool(input_boolean)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6de62591e40aaef6"></a>
## `cJSON_CreateDoubleArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `c.lmx_systems_cjson_readonly_double_a0eee36a03` | — |
| `count` | `int` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateDoubleArray`](../document.lm2#L58514):**

```lm2
document\json\cjson\CreateDoubleArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d882cbd2e36b344"></a>
## `cJSON_CreateFalse`

### Arguments

No arguments.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFalse`](../document.lm2#L58774):**

```lm2
document\json\cjson\CreateFalse()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73a73a8a11767810"></a>
## `cJSON_CreateFloatArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `c.lmx_systems_cjson_readonly_float_427b5c73c8` | — |
| `count` | `int` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateFloatArray`](../document.lm2#L58526):**

```lm2
document\json\cjson\CreateFloatArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d868d9881e6c8bea"></a>
## `cJSON_CreateIntArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numbers` | `c.lmx_systems_cjson_readonly_int_81d686fd1e` | — |
| `count` | `int` | — |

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

**Call shape [`cJSON_CreateIntArray`](../document.lm2#L58540):**

```lm2
document\json\cjson\CreateIntArray(input_numbers input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222) · [test.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L197)


<a id="method-capi_55eb6cb3082f6b16"></a>
## `cJSON_CreateNull`

### Arguments

No arguments.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )
```

These calls create a cJSON item of the appropriate type.

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateNull`](../document.lm2#L58780):**

```lm2
document\json\cjson\CreateNull()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)


<a id="method-capi_72fec9bea70cfa89"></a>
## `cJSON_CreateNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num` | `double` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateNumber ( double num )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateNumber`](../document.lm2#L58196):**

```lm2
document\json\cjson\CreateNumber(input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06f026ea9c0a7001"></a>
## `cJSON_CreateObject`

### Arguments

No arguments.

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

**Call shape [`cJSON_CreateObject`](../document.lm2#L58785):**

```lm2
document\json\cjson\CreateObject()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4572a5afe012f72c"></a>
## `cJSON_CreateObjectReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `child` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )
```

Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateObjectReference`](../document.lm2#L58047):**

```lm2
document\json\cjson\CreateObjectReference(input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)


<a id="method-capi_15c90a02fae96779"></a>
## `cJSON_CreateRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `raw` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )
```

raw json

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateRaw`](../document.lm2#L58161):**

```lm2
document\json\cjson\CreateRaw(input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)


<a id="method-capi_0896bc4d15671f96"></a>
## `cJSON_CreateString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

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

**Call shape [`cJSON_CreateString`](../document.lm2#L58170):**

```lm2
document\json\cjson\CreateString(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a4825ad69241e2d"></a>
## `cJSON_CreateStringArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strings` | `c.lmx_systems_cjson_readonly_char_const_3ca6505563` | — |
| `count` | `int` | — |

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

**Call shape [`cJSON_CreateStringArray`](../document.lm2#L58502):**

```lm2
document\json\cjson\CreateStringArray(input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_572f2d4478e81705"></a>
## `cJSON_CreateStringReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )
```

Create a string where valuestring references a string so it will not be freed by cJSON_Delete

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateStringReference`](../document.lm2#L58176):**

```lm2
document\json\cjson\CreateStringReference(input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)


<a id="method-capi_c22f956b8c477581"></a>
## `cJSON_CreateTrue`

### Arguments

No arguments.

```c
CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_CreateTrue`](../document.lm2#L58790):**

```lm2
document\json\cjson\CreateTrue()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c285911607d0ab37"></a>
## `cJSON_Delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@c.cJSON` | — |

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

**Call shape [`cJSON_Delete`](../document.lm2#L58829):**

```lm2
document\json\cjson\Delete(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171) · [test.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L179)


<a id="method-capi_5516e9f341108c34"></a>
## `cJSON_DeleteItemFromArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `which` | `int` | — |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromArray ( cJSON * array , int which )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromArray`](../document.lm2#L58704):**

```lm2
document\json\cjson\DeleteItemFromArray(input_array input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a81a6b560582431"></a>
## `cJSON_DeleteItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObject`](../document.lm2#L58600):**

```lm2
document\json\cjson\DeleteItemFromObject(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f9e66223f1bfa29"></a>
## `cJSON_DeleteItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `void`.

**Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../document.lm2#L58606):**

```lm2
document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96fd59068a047c58"></a>
## `cJSON_DetachItemFromArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `which` | `int` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromArray ( cJSON * array , int which )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromArray`](../document.lm2#L58694):**

```lm2
document\json\cjson\DetachItemFromArray(input_array input_which)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7e2e074353e57a1"></a>
## `cJSON_DetachItemFromObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObject`](../document.lm2#L58584):**

```lm2
document\json\cjson\DetachItemFromObject(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7e695f9f8d08be0"></a>
## `cJSON_DetachItemFromObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../document.lm2#L58590):**

```lm2
document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0efa9342246610d"></a>
## `cJSON_DetachItemViaPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@c.cJSON` | — |
| `item` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )
```

Remove/Detach items from Arrays/Objects.

**Native result:** `cJSON *`.

**Call shape [`cJSON_DetachItemViaPointer`](../document.lm2#L58553):**

```lm2
document\json\cjson\DetachItemViaPointer(input_parent input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)


<a id="method-capi_bc19b8166d03b36f"></a>
## `cJSON_Duplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |
| `recurse` | `c.cJSON_bool` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )
```

Duplicate a cJSON item

**Native result:** `cJSON *`.

**Call shape [`cJSON_Duplicate`](../document.lm2#L58370):**

```lm2
document\json\cjson\Duplicate(input_item input_recurse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)


<a id="method-capi_7ab11c51415909db"></a>
## `cJSON_GetArrayItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |
| `index` | `int` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )
```

Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetArrayItem`](../document.lm2#L58395):**

```lm2
document\json\cjson\GetArrayItem(input_array input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)


<a id="method-capi_7996a557560719f4"></a>
## `cJSON_GetArraySize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |

```c
CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )
```

Returns the number of items in an array (or object).

**Native result:** `int`.

**Call shape [`cJSON_GetArraySize`](../document.lm2#L58032):**

```lm2
document\json\cjson\GetArraySize(input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)


<a id="method-capi_34d6625128c4b72a"></a>
## `cJSON_GetErrorPtr`

### Arguments

No arguments.

```c
CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )
```

For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

**Native result:** `const char *`.

**Call shape [`cJSON_GetErrorPtr`](../document.lm2#L58755):**

```lm2
document\json\cjson\GetErrorPtr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)


<a id="method-capi_298964f847a81abd"></a>
## `cJSON_GetNumberValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )
```

**Native result:** `double`.

**Call shape [`cJSON_GetNumberValue`](../document.lm2#L58128):**

```lm2
document\json\cjson\GetNumberValue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fc6f4796a64735d"></a>
## `cJSON_GetObjectItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )
```

Get item "string" from object. Case insensitive.

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItem`](../document.lm2#L58440):**

```lm2
document\json\cjson\GetObjectItem(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)


<a id="method-capi_d0b754680b26cd14"></a>
## `cJSON_GetObjectItemCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_const_8054fafe87` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_GetObjectItemCaseSensitive`](../document.lm2#L58446):**

```lm2
document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_262fa54ff6113e0d"></a>
## `cJSON_GetStringValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )
```

Check item type and return its value

**Native result:** `char *`.

**Call shape [`cJSON_GetStringValue`](../document.lm2#L58138):**

```lm2
document\json\cjson\GetStringValue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)


<a id="method-capi_0c8915191b68c279"></a>
## `cJSON_HasObjectItem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_HasObjectItem`](../document.lm2#L58382):**

```lm2
document\json\cjson\HasObjectItem(input_object input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df737a5add77b3f8"></a>
## `cJSON_InitHooks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hooks` | `@c.cJSON_Hooks` | — |

```c
CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )
```

Supply malloc, realloc and free functions to cJSON

**Native result:** `void`.

**Call shape [`cJSON_InitHooks`](../document.lm2#L58839):**

```lm2
document\json\cjson\InitHooks(input_hooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)


<a id="method-capi_0f91941d3da3dfc9"></a>
## `cJSON_InsertItemInArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `which` | `int` | — |
| `newitem` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_InsertItemInArray ( cJSON * array , int which , cJSON * newitem )
```

Update array items.

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_InsertItemInArray`](../document.lm2#L58719):**

```lm2
document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)


<a id="method-capi_40f72071b318024b"></a>
## `cJSON_IsArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsArray`](../document.lm2#L58073):**

```lm2
document\json\cjson\IsArray(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a0ddea37a20d74e"></a>
## `cJSON_IsBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsBool`](../document.lm2#L58078):**

```lm2
document\json\cjson\IsBool(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c571cb2e33aa3ded"></a>
## `cJSON_IsFalse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsFalse`](../document.lm2#L58083):**

```lm2
document\json\cjson\IsFalse(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6edb7b8f71c3b58"></a>
## `cJSON_IsInvalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )
```

These functions check the type of an item

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsInvalid`](../document.lm2#L58089):**

```lm2
document\json\cjson\IsInvalid(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)


<a id="method-capi_947bbfc53ed53b1c"></a>
## `cJSON_IsNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNull`](../document.lm2#L58094):**

```lm2
document\json\cjson\IsNull(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9de74b4c3d2ce70"></a>
## `cJSON_IsNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsNumber`](../document.lm2#L58099):**

```lm2
document\json\cjson\IsNumber(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a563c3dcd6c9d40b"></a>
## `cJSON_IsObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsObject`](../document.lm2#L58104):**

```lm2
document\json\cjson\IsObject(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c12740fda6d7661"></a>
## `cJSON_IsRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsRaw`](../document.lm2#L58109):**

```lm2
document\json\cjson\IsRaw(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfea6d78c22a84c5"></a>
## `cJSON_IsString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsString`](../document.lm2#L58114):**

```lm2
document\json\cjson\IsString(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_451fad2f91a06a8f"></a>
## `cJSON_IsTrue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_const_22a77aadf5` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_IsTrue`](../document.lm2#L58119):**

```lm2
document\json\cjson\IsTrue(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9b4174e0abfe58c"></a>
## `cJSON_Minify`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `@char` | — |

```c
CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )
```

Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

**Native result:** `void`.

**Call shape [`cJSON_Minify`](../document.lm2#L58851):**

```lm2
document\json\cjson\Minify(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)


<a id="method-capi_c222152e596a3f84"></a>
## `cJSON_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )
```

Supply a block of JSON, and this returns a cJSON object you can interrogate.

**Native result:** `cJSON *`.

**Call shape [`cJSON_Parse`](../document.lm2#L58186):**

```lm2
document\json\cjson\Parse(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)


<a id="method-capi_38d234b288ea6b0c"></a>
## `cJSON_ParseWithLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `buffer_length` | `size_t` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLength`](../document.lm2#L58474):**

```lm2
document\json\cjson\ParseWithLength(input_value input_buffer_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f39b2e2b0a8865a"></a>
## `cJSON_ParseWithLengthOpts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `buffer_length` | `size_t` | — |
| `return_parse_end` | `c.lmx_systems_cjson_readonly_char_e9f0fed220` | — |
| `require_null_terminated` | `c.cJSON_bool` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithLengthOpts`](../document.lm2#L58490):**

```lm2
document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd90774df991f74c"></a>
## `cJSON_ParseWithOpts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `return_parse_end` | `c.lmx_systems_cjson_readonly_char_e9f0fed220` | — |
| `require_null_terminated` | `c.cJSON_bool` | — |

```c
CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )
```

If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

**Native result:** `cJSON *`.

**Call shape [`cJSON_ParseWithOpts`](../document.lm2#L58462):**

```lm2
document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)


<a id="method-capi_daa1ad85f1c3d335"></a>
## `cJSON_Print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |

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

**Call shape [`cJSON_Print`](../document.lm2#L58057):**

```lm2
document\json\cjson\Print(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162) · [test.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L53)


<a id="method-capi_637eec934817bced"></a>
## `cJSON_PrintBuffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |
| `prebuffer` | `int` | — |
| `fmt` | `c.cJSON_bool` | — |

```c
CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )
```

Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

**Native result:** `char *`.

**Call shape [`cJSON_PrintBuffered`](../document.lm2#L58411):**

```lm2
document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)


<a id="method-capi_f95daf60173b78e0"></a>
## `cJSON_PrintPreallocated`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `@c.cJSON` | — |
| `buffer` | `@char` | — |
| `length` | `c.lmx_systems_cjson_readonly_int_90e8d7dc8c` | — |
| `format` | `c.lmx_systems_cjson_readonly_cJSON_bool_65627fd002` | — |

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

**Call shape [`cJSON_PrintPreallocated`](../document.lm2#L58744):**

```lm2
document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169) · [test.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L75)


<a id="method-capi_7a063f6659c8e1d6"></a>
## `cJSON_PrintUnformatted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item` | `c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d` | — |

```c
CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )
```

Render a cJSON entity to text for transfer/storage without any formatting.

**Native result:** `char *`.

**Call shape [`cJSON_PrintUnformatted`](../document.lm2#L58063):**

```lm2
document\json\cjson\PrintUnformatted(input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)


<a id="method-capi_e8fcbd1498ab55f2"></a>
## `cJSON_ReplaceItemInArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@c.cJSON` | — |
| `which` | `int` | — |
| `newitem` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInArray ( cJSON * array , int which , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInArray`](../document.lm2#L58726):**

```lm2
document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b287c1ebacdd63b8"></a>
## `cJSON_ReplaceItemInObject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `newitem` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObject`](../document.lm2#L58662):**

```lm2
document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91544beecd21763f"></a>
## `cJSON_ReplaceItemInObjectCaseSensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `string` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |
| `newitem` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../document.lm2#L58669):**

```lm2
document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6ef052750e8a8e5"></a>
## `cJSON_ReplaceItemViaPointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `item` | `c.lmx_systems_cjson_cJSON_const_978b1282f1` | — |
| `replacement` | `@c.cJSON` | — |

```c
CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )
```

**Native result:** `cJSON_bool`.

**Call shape [`cJSON_ReplaceItemViaPointer`](../document.lm2#L58330):**

```lm2
document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64fd9ff7160b37f2"></a>
## `cJSON_SetNumberHelper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `number` | `double` | — |

```c
CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )
```

helper for the cJSON_SetNumberValue macro

**Native result:** `double`.

**Call shape [`cJSON_SetNumberHelper`](../document.lm2#L58682):**

```lm2
document\json\cjson\SetNumberHelper(input_object input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)


<a id="method-capi_e0fcbbfe16a474bd"></a>
## `cJSON_SetValuestring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@c.cJSON` | — |
| `valuestring` | `c.lmx_systems_cjson_readonly_char_16ec5bc7dd` | — |

```c
CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )
```

Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

**Native result:** `char *`.

**Call shape [`cJSON_SetValuestring`](../document.lm2#L58618):**

```lm2
document\json\cjson\SetValuestring(input_object input_valuestring)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)


<a id="method-capi_f06f233d0a8ebb48"></a>
## `cJSON_Version`

### Arguments

No arguments.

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

**Call shape [`cJSON_Version`](../document.lm2#L58761):**

```lm2
document\json\cjson\Version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147) · [test.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L262)


<a id="method-capi_82f823ad5301e890"></a>
## `cJSON_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `@` | — |

```c
CJSON_PUBLIC ( void ) cJSON_free ( void * object )
```

**Native result:** `void`.

**Call shape [`cJSON_free`](../document.lm2#L58799):**

```lm2
document\json\cjson\free(input_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a969b97d074e0f05"></a>
## `cJSON_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | — |

```c
CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )
```

malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

**Native result:** `void *`.

**Call shape [`cJSON_malloc`](../document.lm2#L58862):**

```lm2
document\json\cjson\malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)
