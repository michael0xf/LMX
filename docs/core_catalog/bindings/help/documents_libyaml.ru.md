# documents:libyaml — справка по методам

Закреплённая версия исходников: `0.2.7`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `yaml_get_max_nest_level`

Оценим, укладывается ли вложенность YAML из 20 уровней в предел, установленный разборщиком.

```lm2
DepthWithinLimit:
    return: int
    run:
        limit :int document.config\libyaml\yaml_get_max_nest_level()
        return: limit >= 20
```

При стандартном пределе 1000 уровней запас достаточен. Синтаксис документа проверяется отдельно при чтении.

[`yaml_get_max_nest_level`](#method-capi_1a91736824a0826b)

## Практические примеры

- [Прочитать последовательность YAML](#scenario-more_data_yaml_sequence)

## Примеры вызовов

[`yaml_emitter_set_width`](#worked-capi_f3e7d40768469049) · [`yaml_get_version_string`](#worked-capi_fe32af449fdb6bfb)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_aa8772a89603b566"></a>
## `yaml_alias_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `const: @yaml_char_t` | [in] Значение anchor. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_alias_event_initialize`](../document.lm2#L23148):**

```lm2
document.config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
```

**Реализация C:** [api.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-797)

Источник: [yaml.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [LMX adapter: document.lm2:23141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23141) · [yaml.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-549) · [LMX adapter: document.lm2:23141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23141) · [yaml.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-548) · [LMX adapter: document.lm2:23141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23141)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_d208e0a9f6c2cf40"></a>
## `yaml_document_add_mapping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `const: @yaml_char_t` | [in] Sequence tag. |
| `style` | `yaml_mapping_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_mapping`](../document.lm2#L22966):**

```lm2
document.config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
```

**Реализация C:** [api.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1290)

Источник: [yaml.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [LMX adapter: document.lm2:22957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957) · [yaml.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-923) · [LMX adapter: document.lm2:22957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957) · [yaml.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-925) · [LMX adapter: document.lm2:22957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957) · [yaml.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-924) · [LMX adapter: document.lm2:22957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22957)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_75203c21606f8642"></a>
## `yaml_document_add_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `const: @yaml_char_t` | [in] Scalar tag. |
| `value` | `const: @yaml_char_t` | [in] Scalar value. |
| `length` | `int` | [in] Длина scalar value. |
| `style` | `yaml_scalar_style_t` | [in] Scalar style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_scalar`](../document.lm2#L22952):**

```lm2
document.config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
```

**Реализация C:** [api.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1195)

Источник: [yaml.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-888) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-891) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-892) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-889) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940) · [yaml.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-890) · [LMX adapter: document.lm2:22940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22940)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_616ae835c8c7f099"></a>
## `yaml_document_add_sequence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `const: @yaml_char_t` | [in] Sequence tag. |
| `style` | `yaml_sequence_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_sequence`](../document.lm2#L22980):**

```lm2
document.config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
```

**Реализация C:** [api.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1245)

Источник: [yaml.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [LMX adapter: document.lm2:22971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971) · [yaml.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-907) · [LMX adapter: document.lm2:22971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971) · [yaml.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-909) · [LMX adapter: document.lm2:22971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971) · [yaml.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-908) · [LMX adapter: document.lm2:22971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22971)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_e8549628be11afe1"></a>
## `yaml_document_append_mapping_pair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `mapping` | `int` | [in] Node ID mapping. |
| `key` | `int` | [in] Node ID key. |
| `value` | `int` | [in] Node ID value. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_append_mapping_pair ( yaml_document_t * document , int mapping , int key , int value )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_append_mapping_pair`](../document.lm2#L22935):**

```lm2
document.config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
```

**Реализация C:** [api.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1363)

Источник: [yaml.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [LMX adapter: document.lm2:22926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926) · [yaml.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-951) · [LMX adapter: document.lm2:22926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926) · [yaml.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-953) · [LMX adapter: document.lm2:22926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926) · [yaml.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-952) · [LMX adapter: document.lm2:22926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926) · [yaml.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-954) · [LMX adapter: document.lm2:22926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22926)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_f828f9735d289732"></a>
## `yaml_document_append_sequence_item`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `sequence` | `int` | [in] Node ID sequence. |
| `item` | `int` | [in] Node ID элемента. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_append_sequence_item ( yaml_document_t * document , int sequence , int item )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_append_sequence_item`](../document.lm2#L22921):**

```lm2
document.config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
```

**Реализация C:** [api.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1335)

Источник: [yaml.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [LMX adapter: document.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913) · [yaml.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-937) · [LMX adapter: document.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913) · [yaml.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-939) · [LMX adapter: document.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913) · [yaml.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-938) · [LMX adapter: document.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22913)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_2d3a77310999549b"></a>
## `yaml_document_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |

```c
YAML_DECLARE ( void ) yaml_document_delete ( yaml_document_t * document )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_document_delete`](../document.lm2#L23361):**

```lm2
document.config\libyaml\yaml_document_delete(input_document)
```

**Реализация C:** [api.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1123)

Источник: [yaml.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [LMX adapter: document.lm2:23357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23357) · [yaml.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-843) · [LMX adapter: document.lm2:23357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23357)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_e4b0bb01db806874"></a>
## `yaml_document_end_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `implicit` | `int` | [in] Является ли document end indicator неявным. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_end_event_initialize ( yaml_event_t * event , int implicit )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_end_event_initialize`](../document.lm2#L23136):**

```lm2
document.config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
```

**Реализация C:** [api.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-781)

Источник: [yaml.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [LMX adapter: document.lm2:23129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23129) · [yaml.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-536) · [LMX adapter: document.lm2:23129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23129) · [yaml.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-537) · [LMX adapter: document.lm2:23129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23129)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_374859ede9aab319"></a>
## `yaml_document_get_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in] Document object. |
| `index` | `int` | [in] Node ID. |

**Тип результата LMX:** `@yaml_node_t`.

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_node ( yaml_document_t * document , int index )
```

**Нативный результат:** `yaml_node_t *`.

**Форма вызова [`yaml_document_get_node`](../document.lm2#L22908):**

```lm2
document.config\libyaml\yaml_document_get_node(input_document input_index)
```

**Реализация C:** [api.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1165)

Источник: [yaml.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [LMX adapter: document.lm2:22901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22901) · [yaml.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-855) · [LMX adapter: document.lm2:22901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22901) · [yaml.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-856) · [LMX adapter: document.lm2:22901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22901)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_407a4af8de805eae"></a>
## `yaml_document_get_root_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in] Document object. |

**Тип результата LMX:** `@yaml_node_t`.

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_root_node ( yaml_document_t * document )
```

**Нативный результат:** `yaml_node_t *`.

**Форма вызова [`yaml_document_get_root_node`](../document.lm2#L23353):**

```lm2
document.config\libyaml\yaml_document_get_root_node(input_document)
```

**Реализация C:** [api.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1180)

Источник: [yaml.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [LMX adapter: document.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23348) · [yaml.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-875) · [LMX adapter: document.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23348)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_2bdee284069d4a92"></a>
## `yaml_document_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [out] Пустой document object. |
| `version_directive` | `@yaml_version_directive_t` | [in] Значение directive %YAML либо `NULL.` |
| `tag_directives_start` | `@yaml_tag_directive_t` | [in] Начало списка директив %TAG. |
| `tag_directives_end` | `@yaml_tag_directive_t` | [in] Конец списка директив %TAG. |
| `start_implicit` | `int` | [in] Является ли document start indicator неявным. |
| `end_implicit` | `int` | [in] Является ли document end indicator неявным. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_initialize ( yaml_document_t * document , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int start_implicit , int end_implicit )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_initialize`](../document.lm2#L22998):**

```lm2
document.config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
```

**Реализация C:** [api.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1036)

Источник: [yaml.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-818) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-827) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-825) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-823) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-821) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985) · [yaml.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-819) · [LMX adapter: document.lm2:22985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22985)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_34a292517f1964a0"></a>
## `yaml_document_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `version_directive` | `@yaml_version_directive_t` | [in] Значение directive %YAML либо `NULL.` |
| `tag_directives_start` | `@yaml_tag_directive_t` | [in] Начало списка директив %TAG. |
| `tag_directives_end` | `@yaml_tag_directive_t` | [in] Конец списка директив %TAG. |
| `implicit` | `int` | [in] Является ли document start indicator неявным. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_start_event_initialize ( yaml_event_t * event , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int implicit )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_start_event_initialize`](../document.lm2#L23219):**

```lm2
document.config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
```

**Реализация C:** [api.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-702)

Источник: [yaml.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-510) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-517) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-515) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-513) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207) · [yaml.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-511) · [LMX adapter: document.lm2:23207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23207)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_1470938906b3d461"></a>
## `yaml_emitter_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_close ( yaml_emitter_t * emitter )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_emitter_close`](../document.lm2#L23371):**

```lm2
document.config\libyaml\yaml_emitter_close(input_emitter)
```

**Реализация C:** [dumper.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-86)

Источник: [yaml.h:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1976) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_026502298859ccb8"></a>
## `yaml_emitter_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |

```c
YAML_DECLARE ( void ) yaml_emitter_delete ( yaml_emitter_t * emitter )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_delete`](../document.lm2#L23394):**

```lm2
document.config\libyaml\yaml_emitter_delete(input_emitter)
```

**Реализация C:** [api.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-392)

Источник: [yaml.h:1833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [LMX adapter: document.lm2:23390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23390) · [example-reformatter.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-107) · [yaml.h:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1829) · [LMX adapter: document.lm2:23390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23390)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_519ad1ebd882cc1f"></a>
## `yaml_emitter_dump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `document` | `@yaml_document_t` | [in,out] Document object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_dump ( yaml_emitter_t * emitter , yaml_document_t * document )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_emitter_dump`](../document.lm2#L23077):**

```lm2
document.config\libyaml\yaml_emitter_dump(input_emitter input_document)
```

**Реализация C:** [dumper.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-112)

Источник: [yaml.h:1999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [LMX adapter: document.lm2:23070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23070) · [yaml.h:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1993) · [LMX adapter: document.lm2:23070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23070) · [yaml.h:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1992) · [LMX adapter: document.lm2:23070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23070)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_db07db0376b5f832"></a>
## `yaml_emitter_emit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `event` | `@yaml_event_t` | [in,out] Event object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_emit ( yaml_emitter_t * emitter , yaml_event_t * event )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_emit`](../document.lm2#L23089):**

```lm2
document.config\libyaml\yaml_emitter_emit(input_emitter input_event)
```

**Реализация C:** [emitter.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=ru#line-281)

Источник: [yaml.h:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [LMX adapter: document.lm2:23082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23082) · [example-reformatter.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-102) · [yaml.h:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1949) · [LMX adapter: document.lm2:23082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23082) · [yaml.h:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1950) · [LMX adapter: document.lm2:23082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23082)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_b31cc29627ac10a0"></a>
## `yaml_emitter_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_flush ( yaml_emitter_t * emitter )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_emitter_flush`](../document.lm2#L23376):**

```lm2
document.config\libyaml\yaml_emitter_flush(input_emitter)
```

**Реализация C:** [writer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=ru#line-32)

Источник: [yaml.h:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:2004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2004) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_146a6e56f19d81ea"></a>
## `yaml_emitter_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [out] Пустой parser object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_initialize ( yaml_emitter_t * emitter )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_initialize`](../document.lm2#L23381):**

```lm2
document.config\libyaml\yaml_emitter_initialize(input_emitter)
```

**Реализация C:** [api.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-355)

Источник: [yaml.h:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [example-reformatter.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-71) · [yaml.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1818) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_dfee24bf8ae67038"></a>
## `yaml_emitter_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_emitter_open ( yaml_emitter_t * emitter )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_emitter_open`](../document.lm2#L23386):**

```lm2
document.config\libyaml\yaml_emitter_open(input_emitter)
```

**Реализация C:** [dumper.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-62)

Источник: [yaml.h:1969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366) · [yaml.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1963) · [LMX adapter: document.lm2:23366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23366)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_47cd6092b191ed54"></a>
## `yaml_emitter_set_break`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `line_break` | `yaml_break_t` | [in] Предпочитаемый line break. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_break ( yaml_emitter_t * emitter , yaml_break_t line_break )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_break`](../document.lm2#L23113):**

```lm2
document.config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
```

**Реализация C:** [api.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-572)

Источник: [yaml.h:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [LMX adapter: document.lm2:23107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23107) · [yaml.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1934) · [LMX adapter: document.lm2:23107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23107) · [yaml.h:1935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1935) · [LMX adapter: document.lm2:23107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23107)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_0daf0d54090aca0e"></a>
## `yaml_emitter_set_canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `canonical` | `int` | [in] Нужен ли canonical output. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_canonical ( yaml_emitter_t * emitter , int canonical )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_set_canonical`](../document.lm2#L23009):**

```lm2
document.config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
```

**Реализация C:** [api.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-524)

Источник: [yaml.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [LMX adapter: document.lm2:23003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23003) · [example-reformatter.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-82) · [yaml.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1895) · [LMX adapter: document.lm2:23003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23003) · [yaml.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1894) · [LMX adapter: document.lm2:23003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23003)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_2f7502fa4e4616bc"></a>
## `yaml_emitter_set_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `encoding` | `yaml_encoding_t` | [in] Output encoding. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_encoding ( yaml_emitter_t * emitter , yaml_encoding_t encoding )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_encoding`](../document.lm2#L23124):**

```lm2
document.config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
```

**Реализация C:** [api.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-511)

Источник: [yaml.h:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [LMX adapter: document.lm2:23118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23118) · [yaml.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1883) · [LMX adapter: document.lm2:23118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23118) · [yaml.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1884) · [LMX adapter: document.lm2:23118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23118)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_3ef51ff19062bd6d"></a>
## `yaml_emitter_set_indent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `indent` | `int` | [in] Шаг indentation: больше 1 и меньше 10. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_indent ( yaml_emitter_t * emitter , int indent )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_indent`](../document.lm2#L23019):**

```lm2
document.config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
```

**Реализация C:** [api.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-536)

Источник: [yaml.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [LMX adapter: document.lm2:23013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23013) · [yaml.h:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1904) · [LMX adapter: document.lm2:23013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23013) · [yaml.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1905) · [LMX adapter: document.lm2:23013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23013)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_a3553ff50ea31b1a"></a>
## `yaml_emitter_set_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `handler` | `@yaml_write_handler_t` | [in] Write handler. |
| `data` | `@` | [in] Application data, передаваемые write handler. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output ( yaml_emitter_t * emitter , yaml_write_handler_t * handler , void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_output`](../document.lm2#L23102):**

```lm2
document.config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
```

**Реализация C:** [api.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-495)

Источник: [yaml.h:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [LMX adapter: document.lm2:23094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094) · [yaml.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1872) · [LMX adapter: document.lm2:23094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094) · [yaml.h:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1870) · [LMX adapter: document.lm2:23094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094) · [yaml.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1871) · [LMX adapter: document.lm2:23094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23094)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_298c088b0780f441"></a>
## `yaml_emitter_set_output_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `file` | `@FILE` | [in] Открытый file. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_file ( yaml_emitter_t * emitter , FILE * file )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

yaml_parser_set_input_file(&parser, stdin);

/* Set the emitter parameters. */

yaml_emitter_set_output_file(&emitter, stdout);

yaml_emitter_set_canonical(&emitter, canonical);
yaml_emitter_set_unicode(&emitter, unicode);

/* The main loop. */

while (!done)
```

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_set_output_file`](../document.lm2#L23050):**

```lm2
document.config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
```

**Реализация C:** [api.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-478)

Источник: [yaml.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [LMX adapter: document.lm2:23044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23044) · [example-reformatter.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-80) · [yaml.h:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1860) · [LMX adapter: document.lm2:23044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23044) · [yaml.h:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1861) · [LMX adapter: document.lm2:23044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23044)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_b87d3db75bc675f6"></a>
## `yaml_emitter_set_output_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `output` | `@uchar` | [in] Output buffer. |
| `size` | `size_t` | [in] Размер buffer. |
| `size_written` | `@size_t` | [in] Место записи числа записанных байтов. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_string ( yaml_emitter_t * emitter , unsigned char * output , size_t size , size_t * size_written )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_output_string`](../document.lm2#L23065):**

```lm2
document.config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
```

**Реализация C:** [api.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-457)

Источник: [yaml.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [LMX adapter: document.lm2:23055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055) · [yaml.h:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1843) · [LMX adapter: document.lm2:23055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055) · [yaml.h:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1844) · [LMX adapter: document.lm2:23055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055) · [yaml.h:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1845) · [LMX adapter: document.lm2:23055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055) · [yaml.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1846) · [LMX adapter: document.lm2:23055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23055)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_d7e71f1a79311bca"></a>
## `yaml_emitter_set_unicode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `unicode` | `int` | [in] Допускаются ли Unicode characters без escaping. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_unicode ( yaml_emitter_t * emitter , int unicode )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_emitter_set_unicode`](../document.lm2#L23029):**

```lm2
document.config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
```

**Реализация C:** [api.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-560)

Источник: [yaml.h:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [LMX adapter: document.lm2:23023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23023) · [example-reformatter.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-83) · [yaml.h:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1924) · [LMX adapter: document.lm2:23023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23023) · [yaml.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1925) · [LMX adapter: document.lm2:23023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23023)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_f3e7d40768469049"></a>
## `yaml_emitter_set_width`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `emitter` | `@yaml_emitter_t` | [in,out] Emitter object. |
| `width` | `int` | [in] Предпочитаемая ширина строки. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_width ( yaml_emitter_t * emitter , int width )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_emitter_set_width`](../document.lm2#L23039):**

```lm2
document.config\libyaml\yaml_emitter_set_width(input_emitter input_width)
```

<a id="worked-capi_f3e7d40768469049"></a>
**Пример на LMX · `yaml_emitter_set_width`**

Вызовем `yaml_emitter_set_width` только при изменении настроек.

```lm2
if: settingsChanged
    document.config\libyaml\yaml_emitter_set_width(emitter width)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [api.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-548)

Источник: [yaml.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [LMX adapter: document.lm2:23033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23033) · [yaml.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1914) · [LMX adapter: document.lm2:23033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23033) · [yaml.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1915) · [LMX adapter: document.lm2:23033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23033)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_5adb1a7fb7cbbba3"></a>
## `yaml_event_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [in,out] Event object. |

```c
YAML_DECLARE ( void ) yaml_event_delete ( yaml_event_t * event )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_event_delete`](../document.lm2#L23422):**

```lm2
document.config\libyaml\yaml_event_delete(input_event)
```

**Реализация C:** [api.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-985)

Источник: [yaml.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [LMX adapter: document.lm2:23418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23418) · [yaml.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-653) · [LMX adapter: document.lm2:23418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23418)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_get_max_nest_level`](../document.lm2#L23332):**

```lm2
document.config\libyaml\yaml_get_max_nest_level()
```

**Реализация C:** [parser.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-172)

Источник: [yaml.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [LMX adapter: document.lm2:23327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23327)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_c51473f694120975"></a>
## `yaml_get_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `major` | `@int` | [out] Major version number. |
| `minor` | `@int` | [out] Minor version number. |
| `patch` | `@int` | [out] Patch version number. |

```c
YAML_DECLARE ( void ) yaml_get_version ( int * major , int * minor , int * patch )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_get_version`](../document.lm2#L23343):**

```lm2
document.config\libyaml\yaml_get_version(input_major input_minor input_patch)
```

**Реализация C:** [api.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-19)

Источник: [yaml.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [LMX adapter: document.lm2:23337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337) · [yaml.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-64) · [LMX adapter: document.lm2:23337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337) · [yaml.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-65) · [LMX adapter: document.lm2:23337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337) · [yaml.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-66) · [LMX adapter: document.lm2:23337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23337)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`yaml_get_version_string`](../document.lm2#L23324):**

```lm2
document.config\libyaml\yaml_get_version_string()
```

<a id="worked-capi_fe32af449fdb6bfb"></a>
**Пример на LMX · `yaml_get_version_string`**

Сохраним адрес, возвращённый `yaml_get_version_string`, и проверим его перед обращением к данным.

```lm2
const: address :@char document.config\libyaml\yaml_get_version_string()
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [api.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-9)

Источник: [yaml.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [LMX adapter: document.lm2:23319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23319)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_bafafde262dd29cf"></a>
## `yaml_mapping_end_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_end_event_initialize ( yaml_event_t * event )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_mapping_end_event_initialize`](../document.lm2#L23404):**

```lm2
document.config\libyaml\yaml_mapping_end_event_initialize(input_event)
```

**Реализация C:** [api.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-969)

Источник: [yaml.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-642) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_eab280842ec8bc29"></a>
## `yaml_mapping_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `const: @yaml_char_t` | [in] Mapping anchor либо NULL. |
| `tag` | `const: @yaml_char_t` | [in] Mapping tag либо NULL. |
| `implicit` | `int` | [in] Можно ли опустить tag. |
| `style` | `yaml_mapping_style_t` | [in] Mapping style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_mapping_start_event_initialize`](../document.lm2#L23182):**

```lm2
document.config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**Реализация C:** [api.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-930)

Источник: [yaml.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-626) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-625) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-628) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-629) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170) · [yaml.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-627) · [LMX adapter: document.lm2:23170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23170)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_ff77ab45a161a1e3"></a>
## `yaml_parser_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |

```c
YAML_DECLARE ( void ) yaml_parser_delete ( yaml_parser_t * parser )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_parser_delete`](../document.lm2#L23440):**

```lm2
document.config\libyaml\yaml_parser_delete(input_parser)
```

**Реализация C:** [api.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-220)

Источник: [yaml.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [LMX adapter: document.lm2:23436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23436) · [example-reformatter.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-106) · [yaml.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1328) · [LMX adapter: document.lm2:23436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23436)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_0b9aafe4da5a38ce"></a>
## `yaml_parser_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [out] Пустой parser object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_initialize ( yaml_parser_t * parser )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_parser_initialize`](../document.lm2#L23432):**

```lm2
document.config\libyaml\yaml_parser_initialize(input_parser)
```

**Реализация C:** [api.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-177)

Источник: [yaml.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [LMX adapter: document.lm2:23427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23427) · [example-reformatter.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-68) · [yaml.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1317) · [LMX adapter: document.lm2:23427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23427)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_123d0afba056685c"></a>
## `yaml_parser_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `document` | `@yaml_document_t` | [out] Пустой document object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_load ( yaml_parser_t * parser , yaml_document_t * document )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_parser_load`](../document.lm2#L23267):**

```lm2
document.config\libyaml\yaml_parser_load(input_parser input_document)
```

**Реализация C:** [loader.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=ru#line-87)

Источник: [yaml.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [LMX adapter: document.lm2:23260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23260) · [yaml.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1451) · [LMX adapter: document.lm2:23260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23260) · [yaml.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1450) · [LMX adapter: document.lm2:23260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23260)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="scenario-more_data_yaml_sequence"></a>
**Прочитать последовательность YAML**

Загрузим YAML-последовательность из двух скалярных значений. Элементы последовательности хранят номера узлов; сам узел получим через yaml_document_get_node.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_libyaml.lm2"

YamlSequence:
    return: int
    run:
        input :[]char "- red\n- blue\n\0"
        parser :document.config\libyaml\yaml_parser_t
        yamlDocument :document.config\libyaml\yaml_document_t
        standard.assert(document.config\yaml_parser_initialize(@parser))
        document.config\yaml_parser_set_input_string(@parser, (cast: (const: @uchar) @input[0]), 13)
        standard.assert(document.config\yaml_parser_load(@parser, @yamlDocument))
        root :@document.config\libyaml\yaml_node_t document.config\yaml_document_get_root_node(@yamlDocument)
        standard.assert(root != 0 && root\type = documents_libyaml.YAML_SEQUENCE_NODE())
        standard.assert(documents_libyaml.sequenceLength(root) = 2)
        @document.config\libyaml\yaml_node_t:
            first := document.config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
            second := document.config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
        standard.assert(first\type = documents_libyaml.YAML_SCALAR_NODE() && second\type = documents_libyaml.YAML_SCALAR_NODE())
        standard.assert(standard.strcmp((cast: (const: @char) first\data\scalar\value), "red") = 0)
        standard.assert(standard.strcmp((cast: (const: @char) second\data\scalar\value), "blue") = 0)
        document.config\yaml_document_delete(@yamlDocument)
        document.config\yaml_parser_delete(@parser)
        standard.puts("YAML colors: red, blue")
        return: 0
```

Проверим два элемента и строки red и blue. Сначала удалим документ, владеющий узлами, затем состояние парсера.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_3c71e56ca4bb5cc4"></a>
## `yaml_parser_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `event` | `@yaml_event_t` | [out] Пустой event object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_parse ( yaml_parser_t * parser , yaml_event_t * event )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_parser_parse`](../document.lm2#L23279):**

```lm2
document.config\libyaml\yaml_parser_parse(input_parser input_event)
```

**Реализация C:** [parser.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-189)

Источник: [yaml.h:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [LMX adapter: document.lm2:23272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23272) · [example-reformatter.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-91) · [yaml.h:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1426) · [LMX adapter: document.lm2:23272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23272) · [yaml.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1425) · [LMX adapter: document.lm2:23272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23272)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_1d61867547553cc2"></a>
## `yaml_parser_scan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `token` | `@yaml_token_t` | [out] Пустой token object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_parser_scan ( yaml_parser_t * parser , yaml_token_t * token )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_parser_scan`](../document.lm2#L23304):**

```lm2
document.config\libyaml\yaml_parser_scan(input_parser input_token)
```

**Реализация C:** [scanner.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=ru#line-749)

Источник: [yaml.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [LMX adapter: document.lm2:23297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23297) · [yaml.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1401) · [LMX adapter: document.lm2:23297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23297) · [yaml.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1402) · [LMX adapter: document.lm2:23297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23297)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_4fd6a018efd7f0d5"></a>
## `yaml_parser_set_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `encoding` | `yaml_encoding_t` | [in] Source encoding. |

```c
YAML_DECLARE ( void ) yaml_parser_set_encoding ( yaml_parser_t * parser , yaml_encoding_t encoding )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_parser_set_encoding`](../document.lm2#L23315):**

```lm2
document.config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
```

**Реализация C:** [api.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-342)

Источник: [yaml.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [LMX adapter: document.lm2:23309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23309) · [yaml.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1380) · [LMX adapter: document.lm2:23309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23309) · [yaml.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1379) · [LMX adapter: document.lm2:23309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23309)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_1c3463a2b87c72db"></a>
## `yaml_parser_set_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `handler` | `@yaml_read_handler_t` | [in] Read handler. |
| `data` | `@` | [in] Application data, передаваемые read handler. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input ( yaml_parser_t * parser , yaml_read_handler_t * handler , void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_parser_set_input`](../document.lm2#L23292):**

```lm2
document.config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
```

**Реализация C:** [api.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-326)

Источник: [yaml.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [LMX adapter: document.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284) · [yaml.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1368) · [LMX adapter: document.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284) · [yaml.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1367) · [LMX adapter: document.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284) · [yaml.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1366) · [LMX adapter: document.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23284)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_4cb66fe9f4078aed"></a>
## `yaml_parser_set_input_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `file` | `@FILE` | [in] Открытый file. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_file ( yaml_parser_t * parser , FILE * file )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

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

Передайте YAML через стандартный ввод. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`yaml_parser_set_input_file`](../document.lm2#L23255):**

```lm2
document.config\libyaml\yaml_parser_set_input_file(input_parser input_file)
```

**Реализация C:** [api.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-309)

Источник: [yaml.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [LMX adapter: document.lm2:23249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23249) · [example-reformatter.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-76) · [yaml.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1357) · [LMX adapter: document.lm2:23249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23249) · [yaml.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1356) · [LMX adapter: document.lm2:23249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23249)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_a8565292d2ff7967"></a>
## `yaml_parser_set_input_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `input` | `const: @uchar` | [in] Исходные данные. |
| `size` | `size_t` | [in] Длина source data, в байтах. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_parser_set_input_string`](../document.lm2#L23244):**

```lm2
document.config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
```

**Реализация C:** [api.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-289)

Источник: [yaml.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [LMX adapter: document.lm2:23236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236) · [yaml.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1342) · [LMX adapter: document.lm2:23236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236) · [yaml.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1341) · [LMX adapter: document.lm2:23236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236) · [yaml.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1343) · [LMX adapter: document.lm2:23236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23236)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_9349c36760223bc5"></a>
## `yaml_scalar_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `const: @yaml_char_t` | [in] Scalar anchor либо NULL. |
| `tag` | `const: @yaml_char_t` | [in] Scalar tag либо NULL. |
| `value` | `const: @yaml_char_t` | [in] Scalar value. |
| `length` | `int` | [in] Длина scalar value. |
| `plain_implicit` | `int` | [in] Можно ли опустить tag для plain style. |
| `quoted_implicit` | `int` | [in] Можно ли опустить tag для любого non-plain style. |
| `style` | `yaml_scalar_style_t` | [in] Scalar style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_scalar_event_initialize`](../document.lm2#L23202):**

```lm2
document.config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
```

**Реализация C:** [api.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-821)

Источник: [yaml.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-566) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-565) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-569) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-570) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-572) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-574) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-567) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-568) · [LMX adapter: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_88cb000880398ea7"></a>
## `yaml_sequence_end_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_end_event_initialize ( yaml_event_t * event )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_sequence_end_event_initialize`](../document.lm2#L23409):**

```lm2
document.config\libyaml\yaml_sequence_end_event_initialize(input_event)
```

**Реализация C:** [api.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-914)

Источник: [yaml.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-610) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_d7175f78dfe9b20f"></a>
## `yaml_sequence_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `const: @yaml_char_t` | [in] Sequence anchor либо NULL. |
| `tag` | `const: @yaml_char_t` | [in] Sequence tag либо NULL. |
| `implicit` | `int` | [in] Можно ли опустить tag. |
| `style` | `yaml_sequence_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_sequence_start_event_initialize`](../document.lm2#L23165):**

```lm2
document.config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**Реализация C:** [api.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-875)

Источник: [yaml.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-594) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-593) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-596) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-597) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153) · [yaml.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-595) · [LMX adapter: document.lm2:23153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23153)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_b61e8c0853d4a3dc"></a>
## `yaml_set_max_nest_level`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `max` | `int` | [in] Максимальное допустимое число nested events. |

```c
YAML_DECLARE ( void ) yaml_set_max_nest_level ( int max )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_set_max_nest_level`](../document.lm2#L22896):**

```lm2
document.config\libyaml\yaml_set_max_nest_level(input_max)
```

**Реализация C:** [parser.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-179)

Источник: [yaml.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [LMX adapter: document.lm2:22892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22892) · [yaml.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1487) · [LMX adapter: document.lm2:22892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22892)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_f94ec5d9acb59493"></a>
## `yaml_stream_end_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_stream_end_event_initialize ( yaml_event_t * event )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_stream_end_event_initialize`](../document.lm2#L23414):**

```lm2
document.config\libyaml\yaml_stream_end_event_initialize(input_event)
```

**Реализация C:** [api.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-686)

Источник: [yaml.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399) · [yaml.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-496) · [LMX adapter: document.lm2:23399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23399)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_388ac85491bb65b4"></a>
## `yaml_stream_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `encoding` | `yaml_encoding_t` | [in] Stream encoding. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_stream_start_event_initialize ( yaml_event_t * event , yaml_encoding_t encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_stream_start_event_initialize`](../document.lm2#L23231):**

```lm2
document.config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
```

**Реализация C:** [api.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-669)

Источник: [yaml.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [LMX adapter: document.lm2:23224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23224) · [yaml.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-484) · [LMX adapter: document.lm2:23224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23224) · [yaml.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-483) · [LMX adapter: document.lm2:23224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23224)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_41d5ade9f8a89567"></a>
## `yaml_token_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `token` | `@yaml_token_t` | [in,out] Token object. |

```c
YAML_DECLARE ( void ) yaml_token_delete ( yaml_token_t * token )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_token_delete`](../document.lm2#L23449):**

```lm2
document.config\libyaml\yaml_token_delete(input_token)
```

**Реализация C:** [api.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-584)

Источник: [yaml.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [LMX adapter: document.lm2:23445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23445) · [yaml.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-341) · [LMX adapter: document.lm2:23445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23445)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)
