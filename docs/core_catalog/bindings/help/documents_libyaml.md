# documents:libyaml — method reference

Pinned source version: `0.2.7`. License: MIT.

<a id="example"></a>
## LMX example · `yaml_get_max_nest_level`

Check whether 20 nested YAML levels fit within the parser’s depth limit.

```lm2
DepthWithinLimit:
    return: int
    run:
        int: limit := document\config\libyaml\yaml_get_max_nest_level()
        return: limit >= 20
```

The default limit of 1000 levels leaves ample room. The parser checks the document syntax separately.

[`yaml_get_max_nest_level`](#method-capi_1a91736824a0826b)

## Practical examples

- [Read a YAML sequence](#scenario-more_data_yaml_sequence)

## Function examples

[`yaml_emitter_set_width`](#worked-capi_f3e7d40768469049) · [`yaml_get_version_string`](#worked-capi_fe32af449fdb6bfb)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_aa8772a89603b566"></a>
## `yaml_alias_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `const: @yaml_char_t` | [in] The anchor value. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )
```

**Native result:** `int`.

**Call shape [`yaml_alias_event_initialize`](../document.lm2#L23228):**

```lm2
document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
```

**C implementation:** [api.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-797)

Source: [yaml.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221) · [yaml.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-549) · [LMX adapter: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221) · [yaml.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-548) · [LMX adapter: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:555 (libyaml: yaml_alias_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221)


<a id="method-capi_d208e0a9f6c2cf40"></a>
## `yaml_document_add_mapping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `const: @yaml_char_t` | [in] The sequence tag. |
| `style` | `yaml_mapping_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_mapping`](../document.lm2#L23044):**

```lm2
document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
```

**C implementation:** [api.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1290)

Source: [yaml.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035) · [yaml.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-923) · [LMX adapter: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035) · [yaml.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-925) · [LMX adapter: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035) · [yaml.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-924) · [LMX adapter: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:931 (libyaml: yaml_document_add_mapping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035)


<a id="method-capi_75203c21606f8642"></a>
## `yaml_document_add_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `const: @yaml_char_t` | [in] The scalar tag. |
| `value` | `const: @yaml_char_t` | [in] The scalar value. |
| `length` | `int` | [in] The length of the scalar value. |
| `style` | `yaml_scalar_style_t` | [in] The scalar style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_scalar`](../document.lm2#L23030):**

```lm2
document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
```

**C implementation:** [api.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1195)

Source: [yaml.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-888) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-891) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-892) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-889) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-890) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:898 (libyaml: yaml_document_add_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017)


<a id="method-capi_616ae835c8c7f099"></a>
## `yaml_document_add_sequence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] A document object. |
| `tag` | `const: @yaml_char_t` | [in] The sequence tag. |
| `style` | `yaml_sequence_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_document_add_sequence`](../document.lm2#L23058):**

```lm2
document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
```

**C implementation:** [api.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1245)

Source: [yaml.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049) · [yaml.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-907) · [LMX adapter: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049) · [yaml.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-909) · [LMX adapter: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049) · [yaml.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-908) · [LMX adapter: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:915 (libyaml: yaml_document_add_sequence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049)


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

**Call shape [`yaml_document_append_mapping_pair`](../document.lm2#L23012):**

```lm2
document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
```

**C implementation:** [api.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1363)

Source: [yaml.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001) · [yaml.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-951) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001) · [yaml.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-953) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001) · [yaml.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-952) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001) · [yaml.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-954) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:960 (libyaml: yaml_document_append_mapping_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001)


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

**Call shape [`yaml_document_append_sequence_item`](../document.lm2#L22996):**

```lm2
document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
```

**C implementation:** [api.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1335)

Source: [yaml.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987) · [yaml.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-937) · [LMX adapter: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987) · [yaml.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-939) · [LMX adapter: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987) · [yaml.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-938) · [LMX adapter: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:945 (libyaml: yaml_document_append_sequence_item)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987)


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

**Call shape [`yaml_document_delete`](../document.lm2#L23450):**

```lm2
document\config\libyaml\yaml_document_delete(input_document)
```

**C implementation:** [api.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1123)

Source: [yaml.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446) · [yaml.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-843) · [LMX adapter: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:847 (libyaml: yaml_document_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446)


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

**Call shape [`yaml_document_end_event_initialize`](../document.lm2#L23216):**

```lm2
document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
```

**C implementation:** [api.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-781)

Source: [yaml.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209) · [yaml.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-536) · [LMX adapter: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209) · [yaml.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-537) · [LMX adapter: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:543 (libyaml: yaml_document_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209)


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

**Call shape [`yaml_document_get_node`](../document.lm2#L22982):**

```lm2
document\config\libyaml\yaml_document_get_node(input_document input_index)
```

**C implementation:** [api.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1165)

Source: [yaml.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975) · [yaml.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-855) · [LMX adapter: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975) · [yaml.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-856) · [LMX adapter: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:862 (libyaml: yaml_document_get_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975)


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

**Call shape [`yaml_document_get_root_node`](../document.lm2#L23442):**

```lm2
document\config\libyaml\yaml_document_get_root_node(input_document)
```

**C implementation:** [api.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1180)

Source: [yaml.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437) · [yaml.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-875) · [LMX adapter: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:881 (libyaml: yaml_document_get_root_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437)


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

**Call shape [`yaml_document_initialize`](../document.lm2#L23078):**

```lm2
document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
```

**C implementation:** [api.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1036)

Source: [yaml.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-818) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-827) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-825) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-823) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-821) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-819) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:834 (libyaml: yaml_document_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063)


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

**Call shape [`yaml_document_start_event_initialize`](../document.lm2#L23306):**

```lm2
document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
```

**C implementation:** [api.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-702)

Source: [yaml.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-510) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-517) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-515) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-513) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-511) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:524 (libyaml: yaml_document_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293)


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

**Call shape [`yaml_emitter_close`](../document.lm2#L23460):**

```lm2
document\config\libyaml\yaml_emitter_close(input_emitter)
```

**C implementation:** [dumper.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-86)

Source: [yaml.h:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1976) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1982 (libyaml: yaml_emitter_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_delete`](../document.lm2#L23483):**

```lm2
document\config\libyaml\yaml_emitter_delete(input_emitter)
```

**C implementation:** [api.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-392)

Source: [yaml.h:1833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23479) · [example-reformatter.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-107) · [yaml.h:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1829) · [LMX adapter: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23479)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1833 (libyaml: yaml_emitter_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23479)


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

**Call shape [`yaml_emitter_dump`](../document.lm2#L23157):**

```lm2
document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
```

**C implementation:** [dumper.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-112)

Source: [yaml.h:1999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150) · [yaml.h:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1993) · [LMX adapter: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150) · [yaml.h:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1992) · [LMX adapter: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1999 (libyaml: yaml_emitter_dump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_emit`](../document.lm2#L23169):**

```lm2
document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
```

**C implementation:** [emitter.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=en#line-281)

Source: [yaml.h:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162) · [example-reformatter.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-102) · [yaml.h:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1949) · [LMX adapter: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162) · [yaml.h:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1950) · [LMX adapter: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1956 (libyaml: yaml_emitter_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162)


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

**Call shape [`yaml_emitter_flush`](../document.lm2#L23465):**

```lm2
document\config\libyaml\yaml_emitter_flush(input_emitter)
```

**C implementation:** [writer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=en#line-32)

Source: [yaml.h:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:2004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2004) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:2010 (libyaml: yaml_emitter_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_initialize`](../document.lm2#L23470):**

```lm2
document\config\libyaml\yaml_emitter_initialize(input_emitter)
```

**C implementation:** [api.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-355)

Source: [yaml.h:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [example-reformatter.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-71) · [yaml.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1818) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1824 (libyaml: yaml_emitter_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)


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

**Call shape [`yaml_emitter_open`](../document.lm2#L23475):**

```lm2
document\config\libyaml\yaml_emitter_open(input_emitter)
```

**C implementation:** [dumper.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-62)

Source: [yaml.h:1969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1963) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1969 (libyaml: yaml_emitter_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)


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

**Call shape [`yaml_emitter_set_break`](../document.lm2#L23193):**

```lm2
document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
```

**C implementation:** [api.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-572)

Source: [yaml.h:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187) · [yaml.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1934) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187) · [yaml.h:1935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1935) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1939 (libyaml: yaml_emitter_set_break)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_set_canonical`](../document.lm2#L23089):**

```lm2
document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
```

**C implementation:** [api.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-524)

Source: [yaml.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083) · [example-reformatter.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-82) · [yaml.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1895) · [LMX adapter: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083) · [yaml.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1894) · [LMX adapter: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1899 (libyaml: yaml_emitter_set_canonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083)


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

**Call shape [`yaml_emitter_set_encoding`](../document.lm2#L23204):**

```lm2
document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
```

**C implementation:** [api.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-511)

Source: [yaml.h:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198) · [yaml.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1883) · [LMX adapter: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198) · [yaml.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1884) · [LMX adapter: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1888 (libyaml: yaml_emitter_set_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198)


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

**Call shape [`yaml_emitter_set_indent`](../document.lm2#L23099):**

```lm2
document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
```

**C implementation:** [api.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-536)

Source: [yaml.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093) · [yaml.h:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1904) · [LMX adapter: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093) · [yaml.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1905) · [LMX adapter: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1909 (libyaml: yaml_emitter_set_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093)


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

**Call shape [`yaml_emitter_set_output`](../document.lm2#L23182):**

```lm2
document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
```

**C implementation:** [api.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-495)

Source: [yaml.h:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174) · [yaml.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1872) · [LMX adapter: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174) · [yaml.h:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1870) · [LMX adapter: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174) · [yaml.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1871) · [LMX adapter: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1877 (libyaml: yaml_emitter_set_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_set_output_file`](../document.lm2#L23130):**

```lm2
document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
```

**C implementation:** [api.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-478)

Source: [yaml.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124) · [example-reformatter.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-80) · [yaml.h:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1860) · [LMX adapter: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124) · [yaml.h:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1861) · [LMX adapter: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1865 (libyaml: yaml_emitter_set_output_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124)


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

**Call shape [`yaml_emitter_set_output_string`](../document.lm2#L23145):**

```lm2
document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
```

**C implementation:** [api.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-457)

Source: [yaml.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135) · [yaml.h:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1843) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135) · [yaml.h:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1844) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135) · [yaml.h:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1845) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135) · [yaml.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1846) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1851 (libyaml: yaml_emitter_set_output_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_emitter_set_unicode`](../document.lm2#L23109):**

```lm2
document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
```

**C implementation:** [api.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-560)

Source: [yaml.h:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103) · [example-reformatter.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-83) · [yaml.h:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1924) · [LMX adapter: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103) · [yaml.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1925) · [LMX adapter: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1929 (libyaml: yaml_emitter_set_unicode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103)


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

**Call shape [`yaml_emitter_set_width`](../document.lm2#L23119):**

```lm2
document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
```

<a id="worked-capi_f3e7d40768469049"></a>
**LMX example · `yaml_emitter_set_width`**

Call `yaml_emitter_set_width` only after a settings change.

```lm2
if: settingsChanged
    document\config\libyaml\yaml_emitter_set_width(emitter width)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [api.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-548)

Source: [yaml.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113) · [yaml.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1914) · [LMX adapter: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113) · [yaml.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1915) · [LMX adapter: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1919 (libyaml: yaml_emitter_set_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113)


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

**Call shape [`yaml_event_delete`](../document.lm2#L23511):**

```lm2
document\config\libyaml\yaml_event_delete(input_event)
```

**C implementation:** [api.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-985)

Source: [yaml.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507) · [yaml.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-653) · [LMX adapter: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:657 (libyaml: yaml_event_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507)


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Native result:** `int`.

**Call shape [`yaml_get_max_nest_level`](../document.lm2#L23419):**

```lm2
document\config\libyaml\yaml_get_max_nest_level()
```

**C implementation:** [parser.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-172)

Source: [yaml.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1477 (libyaml: yaml_get_max_nest_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)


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

**Call shape [`yaml_get_version`](../document.lm2#L23432):**

```lm2
document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
```

**C implementation:** [api.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-19)

Source: [yaml.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424) · [yaml.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-64) · [LMX adapter: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424) · [yaml.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-65) · [LMX adapter: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424) · [yaml.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-66) · [LMX adapter: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:70 (libyaml: yaml_get_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424)


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`yaml_get_version_string`](../document.lm2#L23411):**

```lm2
document\config\libyaml\yaml_get_version_string()
```

<a id="worked-capi_fe32af449fdb6bfb"></a>
**LMX example · `yaml_get_version_string`**

Save the address returned by `yaml_get_version_string` and check it before accessing the data.

```lm2
const: @char: address := document\config\libyaml\yaml_get_version_string()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [api.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-9)

Source: [yaml.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23406)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:59 (libyaml: yaml_get_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23406)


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

**Call shape [`yaml_mapping_end_event_initialize`](../document.lm2#L23493):**

```lm2
document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
```

**C implementation:** [api.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-969)

Source: [yaml.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-642) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:648 (libyaml: yaml_mapping_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)


<a id="method-capi_eab280842ec8bc29"></a>
## `yaml_mapping_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `const: @yaml_char_t` | [in] The mapping anchor or `NULL.` |
| `tag` | `const: @yaml_char_t` | [in] The mapping tag or `NULL.` |
| `implicit` | `int` | [in] If the tag may be omitted. |
| `style` | `yaml_mapping_style_t` | [in] The mapping style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_mapping_start_event_initialize`](../document.lm2#L23264):**

```lm2
document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**C implementation:** [api.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-930)

Source: [yaml.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-626) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-625) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-628) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-629) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-627) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:635 (libyaml: yaml_mapping_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_parser_delete`](../document.lm2#L23529):**

```lm2
document\config\libyaml\yaml_parser_delete(input_parser)
```

**C implementation:** [api.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-220)

Source: [yaml.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525) · [example-reformatter.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-106) · [yaml.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1328) · [LMX adapter: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1332 (libyaml: yaml_parser_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_parser_initialize`](../document.lm2#L23521):**

```lm2
document\config\libyaml\yaml_parser_initialize(input_parser)
```

**C implementation:** [api.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-177)

Source: [yaml.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23516) · [example-reformatter.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-68) · [yaml.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1317) · [LMX adapter: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23516)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1323 (libyaml: yaml_parser_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23516)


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

**Call shape [`yaml_parser_load`](../document.lm2#L23354):**

```lm2
document\config\libyaml\yaml_parser_load(input_parser input_document)
```

**C implementation:** [loader.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=en#line-87)

Source: [yaml.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347) · [yaml.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1451) · [LMX adapter: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347) · [yaml.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1450) · [LMX adapter: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1457 (libyaml: yaml_parser_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347)

<a id="scenario-more_data_yaml_sequence"></a>
**Read a YAML sequence**

Load a YAML sequence containing two scalar values. Sequence items hold node numbers; retrieve each node with yaml_document_get_node.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_libyaml.lm2"

YamlSequence:
    return: int
    run:
        []char: input := "- red\n- blue\n\0"
        document\config\libyaml\yaml_parser_t: parser
        document\config\libyaml\yaml_document_t: yamlDocument
        Standard\assert(document\config\yaml_parser_initialize(@parser))
        document\config\yaml_parser_set_input_string(@parser, (cast: (const: @uchar) @input[0]), 13)
        Standard\assert(document\config\yaml_parser_load(@parser, @yamlDocument))
        @document\config\libyaml\yaml_node_t: root := document\config\yaml_document_get_root_node(@yamlDocument)
        Standard\assert(root != 0 && root\type = YamlNative\YAML_SEQUENCE_NODE())
        Standard\assert(YamlNative\sequenceLength(root) = 2)
        @document\config\libyaml\yaml_node_t: first := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
        @document\config\libyaml\yaml_node_t: second := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
        Standard\assert(first\type = YamlNative\YAML_SCALAR_NODE() && second\type = YamlNative\YAML_SCALAR_NODE())
        Standard\assert(Standard\strcmp((cast: (const: @char) first\data\scalar\value), "red") = 0)
        Standard\assert(Standard\strcmp((cast: (const: @char) second\data\scalar\value), "blue") = 0)
        document\config\yaml_document_delete(@yamlDocument)
        document\config\yaml_parser_delete(@parser)
        Standard\puts("YAML colors: red, blue")
        return: 0
```

Verify two items and the strings red and blue. Delete the document that owns the nodes, then release the parser state.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.lm3&lang=en&ref=main#line-1)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_parser_parse`](../document.lm2#L23366):**

```lm2
document\config\libyaml\yaml_parser_parse(input_parser input_event)
```

**C implementation:** [parser.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-189)

Source: [yaml.h:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359) · [example-reformatter.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-91) · [yaml.h:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1426) · [LMX adapter: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359) · [yaml.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1425) · [LMX adapter: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1432 (libyaml: yaml_parser_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359)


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

**Call shape [`yaml_parser_scan`](../document.lm2#L23391):**

```lm2
document\config\libyaml\yaml_parser_scan(input_parser input_token)
```

**C implementation:** [scanner.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=en#line-749)

Source: [yaml.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384) · [yaml.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1401) · [LMX adapter: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384) · [yaml.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1402) · [LMX adapter: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1408 (libyaml: yaml_parser_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384)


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

**Call shape [`yaml_parser_set_encoding`](../document.lm2#L23402):**

```lm2
document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
```

**C implementation:** [api.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-342)

Source: [yaml.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396) · [yaml.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1380) · [LMX adapter: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396) · [yaml.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1379) · [LMX adapter: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1384 (libyaml: yaml_parser_set_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396)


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

**Call shape [`yaml_parser_set_input`](../document.lm2#L23379):**

```lm2
document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
```

**C implementation:** [api.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-326)

Source: [yaml.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371) · [yaml.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1368) · [LMX adapter: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371) · [yaml.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1367) · [LMX adapter: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371) · [yaml.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1366) · [LMX adapter: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1373 (libyaml: yaml_parser_set_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371)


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

Read YAML from standard input and send the result to standard output. Example license — MIT.

**Call shape [`yaml_parser_set_input_file`](../document.lm2#L23342):**

```lm2
document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
```

**C implementation:** [api.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-309)

Source: [yaml.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336) · [example-reformatter.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-76) · [yaml.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1357) · [LMX adapter: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336) · [yaml.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1356) · [LMX adapter: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1361 (libyaml: yaml_parser_set_input_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336)


<a id="method-capi_a8565292d2ff7967"></a>
## `yaml_parser_set_input_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] A parser object. |
| `input` | `const: @uchar` | [in] A source data. |
| `size` | `size_t` | [in] The length of the source data in bytes. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )
```

**Native result:** `void`.

**Call shape [`yaml_parser_set_input_string`](../document.lm2#L23331):**

```lm2
document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
```

**C implementation:** [api.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-289)

Source: [yaml.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323) · [yaml.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1342) · [LMX adapter: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323) · [yaml.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1341) · [LMX adapter: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323) · [yaml.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1343) · [LMX adapter: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1347 (libyaml: yaml_parser_set_input_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323)


<a id="method-capi_9349c36760223bc5"></a>
## `yaml_scalar_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `const: @yaml_char_t` | [in] The scalar anchor or `NULL.` |
| `tag` | `const: @yaml_char_t` | [in] The scalar tag or `NULL.` |
| `value` | `const: @yaml_char_t` | [in] The scalar value. |
| `length` | `int` | [in] The length of the scalar value. |
| `plain_implicit` | `int` | [in] If the tag may be omitted for the plain style. |
| `quoted_implicit` | `int` | [in] If the tag may be omitted for any non-plain style. |
| `style` | `yaml_scalar_style_t` | [in] The scalar style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_scalar_event_initialize`](../document.lm2#L23288):**

```lm2
document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
```

**C implementation:** [api.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-821)

Source: [yaml.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-566) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-565) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-569) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-570) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-572) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-574) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-567) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-568) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:580 (libyaml: yaml_scalar_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)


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

**Call shape [`yaml_sequence_end_event_initialize`](../document.lm2#L23498):**

```lm2
document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
```

**C implementation:** [api.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-914)

Source: [yaml.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-610) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:616 (libyaml: yaml_sequence_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)


<a id="method-capi_d7175f78dfe9b20f"></a>
## `yaml_sequence_start_event_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `event` | `@yaml_event_t` | [out] An empty event object. |
| `anchor` | `const: @yaml_char_t` | [in] The sequence anchor or `NULL.` |
| `tag` | `const: @yaml_char_t` | [in] The sequence tag or `NULL.` |
| `implicit` | `int` | [in] If the tag may be omitted. |
| `style` | `yaml_sequence_style_t` | [in] The sequence style. |

**LMX result type:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Call shape [`yaml_sequence_start_event_initialize`](../document.lm2#L23246):**

```lm2
document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**C implementation:** [api.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-875)

Source: [yaml.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-594) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-593) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-596) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-597) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-595) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:603 (libyaml: yaml_sequence_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233)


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

**Call shape [`yaml_set_max_nest_level`](../document.lm2#L22970):**

```lm2
document\config\libyaml\yaml_set_max_nest_level(input_max)
```

**C implementation:** [parser.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-179)

Source: [yaml.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966) · [yaml.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1487) · [LMX adapter: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1491 (libyaml: yaml_set_max_nest_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966)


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

**Call shape [`yaml_stream_end_event_initialize`](../document.lm2#L23503):**

```lm2
document\config\libyaml\yaml_stream_end_event_initialize(input_event)
```

**C implementation:** [api.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-686)

Source: [yaml.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-496) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:502 (libyaml: yaml_stream_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)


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

**Call shape [`yaml_stream_start_event_initialize`](../document.lm2#L23318):**

```lm2
document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
```

**C implementation:** [api.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-669)

Source: [yaml.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311) · [yaml.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-484) · [LMX adapter: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311) · [yaml.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-483) · [LMX adapter: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:490 (libyaml: yaml_stream_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311)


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

**Call shape [`yaml_token_delete`](../document.lm2#L23538):**

```lm2
document\config\libyaml\yaml_token_delete(input_token)
```

**C implementation:** [api.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-584)

Source: [yaml.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534) · [yaml.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-341) · [LMX adapter: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:345 (libyaml: yaml_token_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534)
