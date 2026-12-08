# documents:libyaml — method reference

Pinned source version: `0.2.7`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_aa8772a89603b566"></a>
## `yaml_alias_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `@const_yaml_char_t` | [in] The anchor value. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )
```

**Native result:** `int`.

**Call shape [`yaml_alias_event_initialize`](../document.lm2#L23084):**

```lm2
document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-797)

Source: [yaml.h:555](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555) · [yaml.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L549) · [yaml.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L548)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_alias_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555)


<a id="method-capi_d208e0a9f6c2cf40"></a>
## `yaml_document_add_mapping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `@const_yaml_char_t` | [in] The sequence tag. |
| `style` | `yaml_mapping_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_mapping`](../document.lm2#L22900):**

```lm2
document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1290)

Source: [yaml.h:931](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931) · [yaml.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L923) · [yaml.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L925) · [yaml.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L924)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_mapping](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931)


<a id="method-capi_75203c21606f8642"></a>
## `yaml_document_add_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `@const_yaml_char_t` | [in] The scalar tag. |
| `value` | `@const_yaml_char_t` | [in] The scalar value. |
| `length` | `int` | [in] The length of the scalar value. |
| `style` | `yaml_scalar_style_t` | [in] The scalar style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_scalar`](../document.lm2#L22886):**

```lm2
document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1195)

Source: [yaml.h:898](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898) · [yaml.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L888) · [yaml.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L891) · [yaml.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L892) · [yaml.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L889) · [yaml.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L890)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_scalar](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898)


<a id="method-capi_616ae835c8c7f099"></a>
## `yaml_document_add_sequence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `@const_yaml_char_t` | [in] The sequence tag. |
| `style` | `yaml_sequence_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_sequence`](../document.lm2#L22914):**

```lm2
document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1245)

Source: [yaml.h:915](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915) · [yaml.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L907) · [yaml.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L909) · [yaml.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L908)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_sequence](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915)


<a id="method-capi_e8549628be11afe1"></a>
## `yaml_document_append_mapping_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `mapping` | `int` | [in] The mapping node id. |
| `key` | `int` | [in] The key node id. |
| `value` | `int` | [in] The value node id. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_append_mapping_pair ( yaml_document_t * document , int mapping , int key , int value )
```

**Native result:** `int`.

**Call shape [`yaml_document_append_mapping_pair`](../document.lm2#L22868):**

```lm2
document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1363)

Source: [yaml.h:960](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960) · [yaml.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L951) · [yaml.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L953) · [yaml.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L952) · [yaml.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L954)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_append_mapping_pair](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960)


<a id="method-capi_f828f9735d289732"></a>
## `yaml_document_append_sequence_item`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `sequence` | `int` | [in] The sequence node id. |
| `item` | `int` | [in] The item node id. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_append_sequence_item ( yaml_document_t * document , int sequence , int item )
```

**Native result:** `int`.

**Call shape [`yaml_document_append_sequence_item`](../document.lm2#L22852):**

```lm2
document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1335)

Source: [yaml.h:945](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945) · [yaml.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L937) · [yaml.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L939) · [yaml.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L938)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_append_sequence_item](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945)


<a id="method-capi_2d3a77310999549b"></a>
## `yaml_document_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |

```c
YAML_DECLARE ( void ) yaml_document_delete ( yaml_document_t * document )
```

**Native result:** `void`.

**Call shape [`yaml_document_delete`](../document.lm2#L23306):**

```lm2
document\config\libyaml\yaml_document_delete(input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1123)

Source: [yaml.h:847](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847) · [yaml.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L843)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847)


<a id="method-capi_e4b0bb01db806874"></a>
## `yaml_document_end_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `implicit` | `int` | [in] If the document end indicator is implicit. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_end_event_initialize ( yaml_event_t * event , int implicit )
```

**Native result:** `int`.

**Call shape [`yaml_document_end_event_initialize`](../document.lm2#L23072):**

```lm2
document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-781)

Source: [yaml.h:543](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543) · [yaml.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L536) · [yaml.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L537)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543)


<a id="method-capi_374859ede9aab319"></a>
## `yaml_document_get_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in] A document object. |
| `index` | `int` | [in] The node id. |

**LMX result type:** `@yaml_node_t`.

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_node ( yaml_document_t * document , int index )
```

**Native result:** `yaml_node_t *`.

**Call shape [`yaml_document_get_node`](../document.lm2#L22838):**

```lm2
document\config\libyaml\yaml_document_get_node(input_document input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1165)

Source: [yaml.h:862](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862) · [yaml.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L855) · [yaml.h:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L856)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_get_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862)


<a id="method-capi_407a4af8de805eae"></a>
## `yaml_document_get_root_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in] A document object. |

**LMX result type:** `@yaml_node_t`.

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_root_node ( yaml_document_t * document )
```

**Native result:** `yaml_node_t *`.

**Call shape [`yaml_document_get_root_node`](../document.lm2#L23298):**

```lm2
document\config\libyaml\yaml_document_get_root_node(input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1180)

Source: [yaml.h:881](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881) · [yaml.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L875)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_get_root_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881)


<a id="method-capi_2bdee284069d4a92"></a>
## `yaml_document_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [out] An empty document object. |
| `version_directive` | `@yaml_version_directive_t` | [in] The %YAML directive value or `NULL.` |
| `tag_directives_start` | `@yaml_tag_directive_t` | [in] The beginning of the %TAG directives list. |
| `tag_directives_end` | `@yaml_tag_directive_t` | [in] The end of the %TAG directives list. |
| `start_implicit` | `int` | [in] If the document start indicator is implicit. |
| `end_implicit` | `int` | [in] If the document end indicator is implicit. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_initialize ( yaml_document_t * document , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int start_implicit , int end_implicit )
```

**Native result:** `int`.

**Call shape [`yaml_document_initialize`](../document.lm2#L22934):**

```lm2
document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1036)

Source: [yaml.h:834](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834) · [yaml.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L818) · [yaml.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L827) · [yaml.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L825) · [yaml.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L823) · [yaml.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L821) · [yaml.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L819)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834)


<a id="method-capi_34a292517f1964a0"></a>
## `yaml_document_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `version_directive` | `@yaml_version_directive_t` | [in] The %YAML directive value or `NULL.` |
| `tag_directives_start` | `@yaml_tag_directive_t` | [in] The beginning of the %TAG directives list. |
| `tag_directives_end` | `@yaml_tag_directive_t` | [in] The end of the %TAG directives list. |
| `implicit` | `int` | [in] If the document start indicator is implicit. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_start_event_initialize ( yaml_event_t * event , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int implicit )
```

**Native result:** `int`.

**Call shape [`yaml_document_start_event_initialize`](../document.lm2#L23162):**

```lm2
document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-702)

Source: [yaml.h:524](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524) · [yaml.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L510) · [yaml.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L517) · [yaml.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L515) · [yaml.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L513) · [yaml.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L511)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524)


<a id="method-capi_1470938906b3d461"></a>
## `yaml_emitter_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_close ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Call shape [`yaml_emitter_close`](../document.lm2#L23316):**

```lm2
document\config\libyaml\yaml_emitter_close(input_emitter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dumper.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-86)

Source: [yaml.h:1982](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982) · [yaml.h:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1976)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_close](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982)


<a id="method-capi_026502298859ccb8"></a>
## `yaml_emitter_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |

```c
YAML_DECLARE ( void ) yaml_emitter_delete ( yaml_emitter_t * emitter )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        if (!yaml_emitter_emit(&emitter, &event))
            goto emitter_error;
    }

    yaml_parser_delete(&parser);
    yaml_emitter_delete(&emitter);

    return 0;

parser_error:

    /* Display a parser error message. */

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_delete`](../document.lm2#L23339):**

```lm2
document\config\libyaml\yaml_emitter_delete(input_emitter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-392)

Source: [yaml.h:1833](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833) · [example-reformatter.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L107) · [yaml.h:1829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1829)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833)


<a id="method-capi_519ad1ebd882cc1f"></a>
## `yaml_emitter_dump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `document` | `@yaml_document_t` | [in,out] A document object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_dump ( yaml_emitter_t * emitter , yaml_document_t * document )
```

**Native result:** `int`.

**Call shape [`yaml_emitter_dump`](../document.lm2#L23013):**

```lm2
document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dumper.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-112)

Source: [yaml.h:1999](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999) · [yaml.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1993) · [yaml.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1992)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_dump](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999)


<a id="method-capi_db07db0376b5f832"></a>
## `yaml_emitter_emit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `event` | `@yaml_event_t` | [in,out] An event object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_emit ( yaml_emitter_t * emitter , yaml_event_t * event )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
        done = 1;
    }

    /* Emit the event. */

    if (!yaml_emitter_emit(&emitter, &event))
        goto emitter_error;
}

yaml_parser_delete(&parser);
yaml_emitter_delete(&emitter);

return 0;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_emit`](../document.lm2#L23025):**

```lm2
document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [emitter.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=en#line-281)

Source: [yaml.h:1956](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956) · [example-reformatter.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L102) · [yaml.h:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1949) · [yaml.h:1950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1950)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_emit](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956)


<a id="method-capi_b31cc29627ac10a0"></a>
## `yaml_emitter_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_flush ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Call shape [`yaml_emitter_flush`](../document.lm2#L23321):**

```lm2
document\config\libyaml\yaml_emitter_flush(input_emitter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [writer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=en#line-32)

Source: [yaml.h:2010](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010) · [yaml.h:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L2004)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_flush](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010)


<a id="method-capi_146a6e56f19d81ea"></a>
## `yaml_emitter_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [out] An empty parser object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_initialize ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
/* Initialize the parser and emitter objects. */

if (!yaml_parser_initialize(&parser))
    goto parser_error;

if (!yaml_emitter_initialize(&emitter))
    goto emitter_error;

/* Set the parser parameters. */

yaml_parser_set_input_file(&parser, stdin);

/* Set the emitter parameters. */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_initialize`](../document.lm2#L23326):**

```lm2
document\config\libyaml\yaml_emitter_initialize(input_emitter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-355)

Source: [yaml.h:1824](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824) · [example-reformatter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L71) · [yaml.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1818)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824)


<a id="method-capi_dfee24bf8ae67038"></a>
## `yaml_emitter_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_open ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Call shape [`yaml_emitter_open`](../document.lm2#L23331):**

```lm2
document\config\libyaml\yaml_emitter_open(input_emitter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dumper.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-62)

Source: [yaml.h:1969](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969) · [yaml.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1963)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_open](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969)


<a id="method-capi_47cd6092b191ed54"></a>
## `yaml_emitter_set_break`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `line_break` | `yaml_break_t` | [in] The preferred line break. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_break ( yaml_emitter_t * emitter , yaml_break_t line_break )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_break`](../document.lm2#L23049):**

```lm2
document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-572)

Source: [yaml.h:1939](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939) · [yaml.h:1934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1934) · [yaml.h:1935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1935)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_break](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939)


<a id="method-capi_0daf0d54090aca0e"></a>
## `yaml_emitter_set_canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `canonical` | `int` | [in] If the output is canonical. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_canonical ( yaml_emitter_t * emitter , int canonical )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

/* Set the emitter parameters. */

yaml_emitter_set_output_file(&emitter, stdout);

yaml_emitter_set_canonical(&emitter, canonical);
yaml_emitter_set_unicode(&emitter, unicode);

/* The main loop. */

while (!done)
{
    /* Get the next event. */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_set_canonical`](../document.lm2#L22945):**

```lm2
document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-524)

Source: [yaml.h:1899](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899) · [example-reformatter.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L82) · [yaml.h:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1895) · [yaml.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1894)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_canonical](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899)


<a id="method-capi_2f7502fa4e4616bc"></a>
## `yaml_emitter_set_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `encoding` | `yaml_encoding_t` | [in] The output encoding. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_encoding ( yaml_emitter_t * emitter , yaml_encoding_t encoding )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_encoding`](../document.lm2#L23060):**

```lm2
document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-511)

Source: [yaml.h:1888](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888) · [yaml.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1883) · [yaml.h:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1884)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888)


<a id="method-capi_3ef51ff19062bd6d"></a>
## `yaml_emitter_set_indent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `indent` | `int` | [in] The indentation increment (1 < . < 10). |

```c
YAML_DECLARE ( void ) yaml_emitter_set_indent ( yaml_emitter_t * emitter , int indent )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_indent`](../document.lm2#L22955):**

```lm2
document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-536)

Source: [yaml.h:1909](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909) · [yaml.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1904) · [yaml.h:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1905)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_indent](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909)


<a id="method-capi_a3553ff50ea31b1a"></a>
## `yaml_emitter_set_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `handler` | `@yaml_write_handler_t` | [in] A write handler. |
| `data` | `@` | [in] Any application data for passing to the write handler. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output ( yaml_emitter_t * emitter , yaml_write_handler_t * handler , void * data )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_output`](../document.lm2#L23038):**

```lm2
document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-495)

Source: [yaml.h:1877](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877) · [yaml.h:1872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1872) · [yaml.h:1870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1870) · [yaml.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1871)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877)


<a id="method-capi_298c088b0780f441"></a>
## `yaml_emitter_set_output_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `file` | `@FILE` | [in] An open file. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_file ( yaml_emitter_t * emitter , FILE * file )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

yaml_parser_set_input_file(&parser, stdin);

/* Set the emitter parameters. */

yaml_emitter_set_output_file(&emitter, stdout);

yaml_emitter_set_canonical(&emitter, canonical);
yaml_emitter_set_unicode(&emitter, unicode);

/* The main loop. */

while (!done)
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_set_output_file`](../document.lm2#L22986):**

```lm2
document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-478)

Source: [yaml.h:1865](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865) · [example-reformatter.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L80) · [yaml.h:1860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1860) · [yaml.h:1861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1861)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865)


<a id="method-capi_b87d3db75bc675f6"></a>
## `yaml_emitter_set_output_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `output` | `@uchar` | [in] An output buffer. |
| `size` | `size_t` | [in] The buffer size. |
| `size_written` | `@size_t` | [in] The pointer to save the number of written bytes. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_string ( yaml_emitter_t * emitter , unsigned char * output , size_t size , size_t * size_written )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_output_string`](../document.lm2#L23001):**

```lm2
document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-457)

Source: [yaml.h:1851](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851) · [yaml.h:1843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1843) · [yaml.h:1844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1844) · [yaml.h:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1845) · [yaml.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1846)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851)


<a id="method-capi_d7e71f1a79311bca"></a>
## `yaml_emitter_set_unicode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `unicode` | `int` | [in] If unescaped Unicode characters are allowed. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_unicode ( yaml_emitter_t * emitter , int unicode )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
/* Set the emitter parameters. */

yaml_emitter_set_output_file(&emitter, stdout);

yaml_emitter_set_canonical(&emitter, canonical);
yaml_emitter_set_unicode(&emitter, unicode);

/* The main loop. */

while (!done)
{
    /* Get the next event. */

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_emitter_set_unicode`](../document.lm2#L22965):**

```lm2
document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-560)

Source: [yaml.h:1929](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929) · [example-reformatter.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L83) · [yaml.h:1924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1924) · [yaml.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1925)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_unicode](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929)


<a id="method-capi_f3e7d40768469049"></a>
## `yaml_emitter_set_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] An emitter object. |
| `width` | `int` | [in] The preferred line width. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_width ( yaml_emitter_t * emitter , int width )
```

**Native result:** `void`.

**Call shape [`yaml_emitter_set_width`](../document.lm2#L22975):**

```lm2
document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-548)

Source: [yaml.h:1919](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919) · [yaml.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1914) · [yaml.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1915)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_width](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919)


<a id="method-capi_5adb1a7fb7cbbba3"></a>
## `yaml_event_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [in,out] An event object. |

```c
YAML_DECLARE ( void ) yaml_event_delete ( yaml_event_t * event )
```

**Native result:** `void`.

**Call shape [`yaml_event_delete`](../document.lm2#L23367):**

```lm2
document\config\libyaml\yaml_event_delete(input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-985)

Source: [yaml.h:657](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657) · [yaml.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L653)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_event_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657)


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Native result:** `int`.

**Call shape [`yaml_get_max_nest_level`](../document.lm2#L23275):**

```lm2
document\config\libyaml\yaml_get_max_nest_level()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [parser.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-172)

Source: [yaml.h:1477](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)


<a id="method-capi_c51473f694120975"></a>
## `yaml_get_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `major` | `@int` | [out] Major version number. |
| `minor` | `@int` | [out] Minor version number. |
| `patch` | `@int` | [out] Patch version number. |

```c
YAML_DECLARE ( void ) yaml_get_version ( int * major , int * minor , int * patch )
```

**Native result:** `void`.

**Call shape [`yaml_get_version`](../document.lm2#L23288):**

```lm2
document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-19)

Source: [yaml.h:70](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70) · [yaml.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L64) · [yaml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L65) · [yaml.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L66)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_version](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70)


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`yaml_get_version_string`](../document.lm2#L23267):**

```lm2
document\config\libyaml\yaml_get_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [api.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-9)

Source: [yaml.h:59](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_version_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)


<a id="method-capi_bafafde262dd29cf"></a>
## `yaml_mapping_end_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Call shape [`yaml_mapping_end_event_initialize`](../document.lm2#L23349):**

```lm2
document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-969)

Source: [yaml.h:648](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648) · [yaml.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L642)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_mapping_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648)


<a id="method-capi_eab280842ec8bc29"></a>
## `yaml_mapping_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `@const_yaml_char_t` | [in] The mapping anchor or `NULL.` |
| `tag` | `@const_yaml_char_t` | [in] The mapping tag or `NULL.` |
| `implicit` | `int` | [in] If the tag may be omitted. |
| `style` | `yaml_mapping_style_t` | [in] The mapping style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_mapping_start_event_initialize`](../document.lm2#L23120):**

```lm2
document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-930)

Source: [yaml.h:635](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635) · [yaml.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L626) · [yaml.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L625) · [yaml.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L628) · [yaml.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L629) · [yaml.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L627)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_mapping_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635)


<a id="method-capi_ff77ab45a161a1e3"></a>
## `yaml_parser_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |

```c
YAML_DECLARE ( void ) yaml_parser_delete ( yaml_parser_t * parser )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

        if (!yaml_emitter_emit(&emitter, &event))
            goto emitter_error;
    }

    yaml_parser_delete(&parser);
    yaml_emitter_delete(&emitter);

    return 0;

parser_error:

    /* Display a parser error message. */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_parser_delete`](../document.lm2#L23385):**

```lm2
document\config\libyaml\yaml_parser_delete(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-220)

Source: [yaml.h:1332](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332) · [example-reformatter.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L106) · [yaml.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1328)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332)


<a id="method-capi_0b9aafe4da5a38ce"></a>
## `yaml_parser_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [out] An empty parser object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_initialize ( yaml_parser_t * parser )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    return 0;
}

/* Initialize the parser and emitter objects. */

if (!yaml_parser_initialize(&parser))
    goto parser_error;

if (!yaml_emitter_initialize(&emitter))
    goto emitter_error;

/* Set the parser parameters. */

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_parser_initialize`](../document.lm2#L23377):**

```lm2
document\config\libyaml\yaml_parser_initialize(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-177)

Source: [yaml.h:1323](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323) · [example-reformatter.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L68) · [yaml.h:1317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1317)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323)


<a id="method-capi_123d0afba056685c"></a>
## `yaml_parser_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `document` | `@yaml_document_t` | [out] An empty document object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_load ( yaml_parser_t * parser , yaml_document_t * document )
```

**Native result:** `int`.

**Call shape [`yaml_parser_load`](../document.lm2#L23210):**

```lm2
document\config\libyaml\yaml_parser_load(input_parser input_document)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [loader.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=en#line-87)

Source: [yaml.h:1457](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457) · [yaml.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1451) · [yaml.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1450)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_load](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457)


<a id="method-capi_3c71e56ca4bb5cc4"></a>
## `yaml_parser_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `event` | `@yaml_event_t` | [out] An empty event object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_parse ( yaml_parser_t * parser , yaml_event_t * event )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

while (!done)
{
    /* Get the next event. */

    if (!yaml_parser_parse(&parser, &event))
        goto parser_error;

    /* Check if this is the stream end. */

    if (event.type == YAML_STREAM_END_EVENT) {
        done = 1;
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_parser_parse`](../document.lm2#L23222):**

```lm2
document\config\libyaml\yaml_parser_parse(input_parser input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-189)

Source: [yaml.h:1432](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432) · [example-reformatter.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L91) · [yaml.h:1426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1426) · [yaml.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1425)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_parse](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432)


<a id="method-capi_1d61867547553cc2"></a>
## `yaml_parser_scan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `token` | `@yaml_token_t` | [out] An empty token object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_scan ( yaml_parser_t * parser , yaml_token_t * token )
```

**Native result:** `int`.

**Call shape [`yaml_parser_scan`](../document.lm2#L23247):**

```lm2
document\config\libyaml\yaml_parser_scan(input_parser input_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scanner.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=en#line-749)

Source: [yaml.h:1408](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408) · [yaml.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1401) · [yaml.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1402)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_scan](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408)


<a id="method-capi_4fd6a018efd7f0d5"></a>
## `yaml_parser_set_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `encoding` | `yaml_encoding_t` | [in] The source encoding. |

```c
YAML_DECLARE ( void ) yaml_parser_set_encoding ( yaml_parser_t * parser , yaml_encoding_t encoding )
```

**Native result:** `void`.

**Call shape [`yaml_parser_set_encoding`](../document.lm2#L23258):**

```lm2
document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-342)

Source: [yaml.h:1384](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384) · [yaml.h:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1380) · [yaml.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1379)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384)


<a id="method-capi_1c3463a2b87c72db"></a>
## `yaml_parser_set_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `handler` | `@yaml_read_handler_t` | [in] A read handler. |
| `data` | `@` | [in] Any application data for passing to the read handler. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input ( yaml_parser_t * parser , yaml_read_handler_t * handler , void * data )
```

**Native result:** `void`.

**Call shape [`yaml_parser_set_input`](../document.lm2#L23235):**

```lm2
document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-326)

Source: [yaml.h:1373](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373) · [yaml.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1368) · [yaml.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1367) · [yaml.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373)


<a id="method-capi_4cb66fe9f4078aed"></a>
## `yaml_parser_set_input_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `file` | `@FILE` | [in] An open file. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_file ( yaml_parser_t * parser , FILE * file )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
if (!yaml_emitter_initialize(&emitter))
    goto emitter_error;

/* Set the parser parameters. */

yaml_parser_set_input_file(&parser, stdin);

/* Set the emitter parameters. */

yaml_emitter_set_output_file(&emitter, stdout);

yaml_emitter_set_canonical(&emitter, canonical);
yaml_emitter_set_unicode(&emitter, unicode);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

**Call shape [`yaml_parser_set_input_file`](../document.lm2#L23198):**

```lm2
document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-309)

Source: [yaml.h:1361](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361) · [example-reformatter.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L76) · [yaml.h:1357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1357) · [yaml.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1356)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361)


<a id="method-capi_a8565292d2ff7967"></a>
## `yaml_parser_set_input_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `input` | `const_uchar_ptr` | [in] A source data. |
| `size` | `size_t` | [in] The length of the source data in bytes. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )
```

**Native result:** `void`.

**Call shape [`yaml_parser_set_input_string`](../document.lm2#L23187):**

```lm2
document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-289)

Source: [yaml.h:1347](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347) · [yaml.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1342) · [yaml.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1341) · [yaml.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1343)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347)


<a id="method-capi_9349c36760223bc5"></a>
## `yaml_scalar_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `@const_yaml_char_t` | [in] The scalar anchor or `NULL.` |
| `tag` | `@const_yaml_char_t` | [in] The scalar tag or `NULL.` |
| `value` | `@const_yaml_char_t` | [in] The scalar value. |
| `length` | `int` | [in] The length of the scalar value. |
| `plain_implicit` | `int` | [in] If the tag may be omitted for the plain style. |
| `quoted_implicit` | `int` | [in] If the tag may be omitted for any non-plain style. |
| `style` | `yaml_scalar_style_t` | [in] The scalar style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_scalar_event_initialize`](../document.lm2#L23144):**

```lm2
document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-821)

Source: [yaml.h:580](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580) · [yaml.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L566) · [yaml.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L565) · [yaml.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L569) · [yaml.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L570) · [yaml.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L572) · [yaml.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L574) · [yaml.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L567) · [yaml.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L568)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_scalar_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580)


<a id="method-capi_88cb000880398ea7"></a>
## `yaml_sequence_end_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Call shape [`yaml_sequence_end_event_initialize`](../document.lm2#L23354):**

```lm2
document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-914)

Source: [yaml.h:616](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616) · [yaml.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L610)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_sequence_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616)


<a id="method-capi_d7175f78dfe9b20f"></a>
## `yaml_sequence_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `@const_yaml_char_t` | [in] The sequence anchor or `NULL.` |
| `tag` | `@const_yaml_char_t` | [in] The sequence tag or `NULL.` |
| `implicit` | `int` | [in] If the tag may be omitted. |
| `style` | `yaml_sequence_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_sequence_start_event_initialize`](../document.lm2#L23102):**

```lm2
document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-875)

Source: [yaml.h:603](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603) · [yaml.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L594) · [yaml.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L593) · [yaml.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L596) · [yaml.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L597) · [yaml.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L595)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_sequence_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603)


<a id="method-capi_b61e8c0853d4a3dc"></a>
## `yaml_set_max_nest_level`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `max` | `int` | [in] The maximum number of allowed nested events |

```c
YAML_DECLARE ( void ) yaml_set_max_nest_level ( int max )
```

**Native result:** `void`.

**Call shape [`yaml_set_max_nest_level`](../document.lm2#L22826):**

```lm2
document\config\libyaml\yaml_set_max_nest_level(input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [parser.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-179)

Source: [yaml.h:1491](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491) · [yaml.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1487)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_set_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491)


<a id="method-capi_f94ec5d9acb59493"></a>
## `yaml_stream_end_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_stream_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Call shape [`yaml_stream_end_event_initialize`](../document.lm2#L23359):**

```lm2
document\config\libyaml\yaml_stream_end_event_initialize(input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-686)

Source: [yaml.h:502](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502) · [yaml.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L496)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_stream_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502)


<a id="method-capi_388ac85491bb65b4"></a>
## `yaml_stream_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `encoding` | `yaml_encoding_t` | [in] The stream encoding. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_stream_start_event_initialize ( yaml_event_t * event , yaml_encoding_t encoding )
```

**Native result:** `int`.

**Call shape [`yaml_stream_start_event_initialize`](../document.lm2#L23174):**

```lm2
document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-669)

Source: [yaml.h:490](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490) · [yaml.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L484) · [yaml.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L483)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_stream_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490)


<a id="method-capi_41d5ade9f8a89567"></a>
## `yaml_token_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `token` | `@yaml_token_t` | [in,out] A token object. |

```c
YAML_DECLARE ( void ) yaml_token_delete ( yaml_token_t * token )
```

**Native result:** `void`.

**Call shape [`yaml_token_delete`](../document.lm2#L23394):**

```lm2
document\config\libyaml\yaml_token_delete(input_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [api.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-584)

Source: [yaml.h:345](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345) · [yaml.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L341)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_token_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345)
