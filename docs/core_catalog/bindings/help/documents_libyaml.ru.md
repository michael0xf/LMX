# documents:libyaml — справка по методам

Закреплённая версия исходников: `0.2.7`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `yaml_get_max_nest_level`

Оценим, укладывается ли вложенность YAML из 20 уровней в предел, установленный разборщиком.

```lm2
DepthWithinLimit:
    return: int
    run:
        int: limit := document\config\libyaml\yaml_get_max_nest_level()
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

**Форма вызова [`yaml_alias_event_initialize`](../document.lm2#L23228):**

```lm2
document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
```

**Реализация C:** [api.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-797)

Источник: [yaml.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221) · [yaml.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221) · [yaml.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:555 (libyaml: yaml_alias_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:23221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23221)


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

**Форма вызова [`yaml_document_add_mapping`](../document.lm2#L23044):**

```lm2
document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
```

**Реализация C:** [api.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1290)

Источник: [yaml.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035) · [yaml.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-923) · [Адаптер LMX: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035) · [yaml.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035) · [yaml.h:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-924) · [Адаптер LMX: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:931 (libyaml: yaml_document_add_mapping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:23035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23035)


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

**Форма вызова [`yaml_document_add_scalar`](../document.lm2#L23030):**

```lm2
document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
```

**Реализация C:** [api.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1195)

Источник: [yaml.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-888) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-891) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-889) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017) · [yaml.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-890) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:898 (libyaml: yaml_document_add_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:23017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23017)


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

**Форма вызова [`yaml_document_add_sequence`](../document.lm2#L23058):**

```lm2
document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
```

**Реализация C:** [api.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1245)

Источник: [yaml.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049) · [yaml.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-907) · [Адаптер LMX: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049) · [yaml.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-909) · [Адаптер LMX: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049) · [yaml.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:915 (libyaml: yaml_document_add_sequence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:23049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23049)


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

**Форма вызова [`yaml_document_append_mapping_pair`](../document.lm2#L23012):**

```lm2
document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
```

**Реализация C:** [api.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1363)

Источник: [yaml.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001) · [yaml.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-951) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001) · [yaml.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-953) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001) · [yaml.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-952) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001) · [yaml.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-954) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:960 (libyaml: yaml_document_append_mapping_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-960) · [Адаптер LMX: document.lm2:23001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23001)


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

**Форма вызова [`yaml_document_append_sequence_item`](../document.lm2#L22996):**

```lm2
document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
```

**Реализация C:** [api.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1335)

Источник: [yaml.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987) · [yaml.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-937) · [Адаптер LMX: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987) · [yaml.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987) · [yaml.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:945 (libyaml: yaml_document_append_sequence_item)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:22987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22987)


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

**Форма вызова [`yaml_document_delete`](../document.lm2#L23450):**

```lm2
document\config\libyaml\yaml_document_delete(input_document)
```

**Реализация C:** [api.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1123)

Источник: [yaml.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446) · [yaml.h:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-843) · [Адаптер LMX: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:847 (libyaml: yaml_document_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:23446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23446)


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

**Форма вызова [`yaml_document_end_event_initialize`](../document.lm2#L23216):**

```lm2
document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
```

**Реализация C:** [api.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-781)

Источник: [yaml.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209) · [yaml.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209) · [yaml.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:543 (libyaml: yaml_document_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23209)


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

**Форма вызова [`yaml_document_get_node`](../document.lm2#L22982):**

```lm2
document\config\libyaml\yaml_document_get_node(input_document input_index)
```

**Реализация C:** [api.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1165)

Источник: [yaml.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975) · [yaml.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-855) · [Адаптер LMX: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975) · [yaml.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-856) · [Адаптер LMX: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:862 (libyaml: yaml_document_get_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:22975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22975)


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

**Форма вызова [`yaml_document_get_root_node`](../document.lm2#L23442):**

```lm2
document\config\libyaml\yaml_document_get_root_node(input_document)
```

**Реализация C:** [api.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1180)

Источник: [yaml.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437) · [yaml.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:881 (libyaml: yaml_document_get_root_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:23437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23437)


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

**Форма вызова [`yaml_document_initialize`](../document.lm2#L23078):**

```lm2
document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
```

**Реализация C:** [api.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1036)

Источник: [yaml.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-818) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-825) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-823) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063) · [yaml.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-819) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:834 (libyaml: yaml_document_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-834) · [Адаптер LMX: document.lm2:23063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23063)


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

**Форма вызова [`yaml_document_start_event_initialize`](../document.lm2#L23306):**

```lm2
document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
```

**Реализация C:** [api.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-702)

Источник: [yaml.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-510) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293) · [yaml.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:524 (libyaml: yaml_document_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:23293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23293)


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

**Форма вызова [`yaml_emitter_close`](../document.lm2#L23460):**

```lm2
document\config\libyaml\yaml_emitter_close(input_emitter)
```

**Реализация C:** [dumper.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-86)

Источник: [yaml.h:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1976) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1982 (libyaml: yaml_emitter_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1982) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)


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

**Форма вызова [`yaml_emitter_delete`](../document.lm2#L23483):**

```lm2
document\config\libyaml\yaml_emitter_delete(input_emitter)
```

**Реализация C:** [api.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-392)

Источник: [yaml.h:1833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [Адаптер LMX: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23479) · [example-reformatter.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-107) · [yaml.h:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1829) · [Адаптер LMX: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23479)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1833 (libyaml: yaml_emitter_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1833) · [Адаптер LMX: document.lm2:23479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23479)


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

**Форма вызова [`yaml_emitter_dump`](../document.lm2#L23157):**

```lm2
document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
```

**Реализация C:** [dumper.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-112)

Источник: [yaml.h:1999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [Адаптер LMX: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150) · [yaml.h:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1993) · [Адаптер LMX: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150) · [yaml.h:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1992) · [Адаптер LMX: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1999 (libyaml: yaml_emitter_dump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1999) · [Адаптер LMX: document.lm2:23150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23150)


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

**Форма вызова [`yaml_emitter_emit`](../document.lm2#L23169):**

```lm2
document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
```

**Реализация C:** [emitter.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=ru#line-281)

Источник: [yaml.h:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [Адаптер LMX: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162) · [example-reformatter.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-102) · [yaml.h:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1949) · [Адаптер LMX: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162) · [yaml.h:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1950) · [Адаптер LMX: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1956 (libyaml: yaml_emitter_emit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1956) · [Адаптер LMX: document.lm2:23162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23162)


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

**Форма вызова [`yaml_emitter_flush`](../document.lm2#L23465):**

```lm2
document\config\libyaml\yaml_emitter_flush(input_emitter)
```

**Реализация C:** [writer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=ru#line-32)

Источник: [yaml.h:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:2004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2004) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:2010 (libyaml: yaml_emitter_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-2010) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)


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

**Форма вызова [`yaml_emitter_initialize`](../document.lm2#L23470):**

```lm2
document\config\libyaml\yaml_emitter_initialize(input_emitter)
```

**Реализация C:** [api.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-355)

Источник: [yaml.h:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [example-reformatter.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-71) · [yaml.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1818) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1824 (libyaml: yaml_emitter_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1824) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)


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

**Форма вызова [`yaml_emitter_open`](../document.lm2#L23475):**

```lm2
document\config\libyaml\yaml_emitter_open(input_emitter)
```

**Реализация C:** [dumper.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-62)

Источник: [yaml.h:1969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455) · [yaml.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1963) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1969 (libyaml: yaml_emitter_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1969) · [Адаптер LMX: document.lm2:23455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23455)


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

**Форма вызова [`yaml_emitter_set_break`](../document.lm2#L23193):**

```lm2
document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
```

**Реализация C:** [api.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-572)

Источник: [yaml.h:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [Адаптер LMX: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1934) · [Адаптер LMX: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187) · [yaml.h:1935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1935) · [Адаптер LMX: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1939 (libyaml: yaml_emitter_set_break)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1939) · [Адаптер LMX: document.lm2:23187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23187)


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

**Форма вызова [`yaml_emitter_set_canonical`](../document.lm2#L23089):**

```lm2
document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
```

**Реализация C:** [api.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-524)

Источник: [yaml.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083) · [example-reformatter.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-82) · [yaml.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1895) · [Адаптер LMX: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083) · [yaml.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1894) · [Адаптер LMX: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1899 (libyaml: yaml_emitter_set_canonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:23083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23083)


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

**Форма вызова [`yaml_emitter_set_encoding`](../document.lm2#L23204):**

```lm2
document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
```

**Реализация C:** [api.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-511)

Источник: [yaml.h:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [Адаптер LMX: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198) · [yaml.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1883) · [Адаптер LMX: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198) · [yaml.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1884) · [Адаптер LMX: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1888 (libyaml: yaml_emitter_set_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1888) · [Адаптер LMX: document.lm2:23198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23198)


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

**Форма вызова [`yaml_emitter_set_indent`](../document.lm2#L23099):**

```lm2
document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
```

**Реализация C:** [api.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-536)

Источник: [yaml.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [Адаптер LMX: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093) · [yaml.h:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1904) · [Адаптер LMX: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093) · [yaml.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1905) · [Адаптер LMX: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1909 (libyaml: yaml_emitter_set_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1909) · [Адаптер LMX: document.lm2:23093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23093)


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

**Форма вызова [`yaml_emitter_set_output`](../document.lm2#L23182):**

```lm2
document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
```

**Реализация C:** [api.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-495)

Источник: [yaml.h:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174) · [yaml.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1872) · [Адаптер LMX: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174) · [yaml.h:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1870) · [Адаптер LMX: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174) · [yaml.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1871) · [Адаптер LMX: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1877 (libyaml: yaml_emitter_set_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:23174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23174)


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

**Форма вызова [`yaml_emitter_set_output_file`](../document.lm2#L23130):**

```lm2
document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
```

**Реализация C:** [api.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-478)

Источник: [yaml.h:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [Адаптер LMX: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124) · [example-reformatter.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-80) · [yaml.h:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1860) · [Адаптер LMX: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124) · [yaml.h:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1861) · [Адаптер LMX: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1865 (libyaml: yaml_emitter_set_output_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1865) · [Адаптер LMX: document.lm2:23124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23124)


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

**Форма вызова [`yaml_emitter_set_output_string`](../document.lm2#L23145):**

```lm2
document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
```

**Реализация C:** [api.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-457)

Источник: [yaml.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135) · [yaml.h:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1843) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135) · [yaml.h:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1844) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135) · [yaml.h:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1845) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135) · [yaml.h:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1846) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1851 (libyaml: yaml_emitter_set_output_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:23135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23135)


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

**Форма вызова [`yaml_emitter_set_unicode`](../document.lm2#L23109):**

```lm2
document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
```

**Реализация C:** [api.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-560)

Источник: [yaml.h:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [Адаптер LMX: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103) · [example-reformatter.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-83) · [yaml.h:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1924) · [Адаптер LMX: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103) · [yaml.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1925) · [Адаптер LMX: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1929 (libyaml: yaml_emitter_set_unicode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1929) · [Адаптер LMX: document.lm2:23103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23103)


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

**Форма вызова [`yaml_emitter_set_width`](../document.lm2#L23119):**

```lm2
document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
```

<a id="worked-capi_f3e7d40768469049"></a>
**Пример на LMX · `yaml_emitter_set_width`**

Вызовем `yaml_emitter_set_width` только при изменении настроек.

```lm2
if: settingsChanged
    document\config\libyaml\yaml_emitter_set_width(emitter width)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация C:** [api.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-548)

Источник: [yaml.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [Адаптер LMX: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113) · [yaml.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1914) · [Адаптер LMX: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113) · [yaml.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1915) · [Адаптер LMX: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1919 (libyaml: yaml_emitter_set_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1919) · [Адаптер LMX: document.lm2:23113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23113)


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

**Форма вызова [`yaml_event_delete`](../document.lm2#L23511):**

```lm2
document\config\libyaml\yaml_event_delete(input_event)
```

**Реализация C:** [api.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-985)

Источник: [yaml.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507) · [yaml.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:657 (libyaml: yaml_event_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:23507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23507)


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_get_max_nest_level`](../document.lm2#L23419):**

```lm2
document\config\libyaml\yaml_get_max_nest_level()
```

**Реализация C:** [parser.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-172)

Источник: [yaml.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [Адаптер LMX: document.lm2:23414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23414)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1477 (libyaml: yaml_get_max_nest_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1477) · [Адаптер LMX: document.lm2:23414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23414)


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

**Форма вызова [`yaml_get_version`](../document.lm2#L23432):**

```lm2
document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
```

**Реализация C:** [api.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-19)

Источник: [yaml.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424) · [yaml.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-64) · [Адаптер LMX: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424) · [yaml.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424) · [yaml.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:70 (libyaml: yaml_get_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:23424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23424)


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`yaml_get_version_string`](../document.lm2#L23411):**

```lm2
document\config\libyaml\yaml_get_version_string()
```

<a id="worked-capi_fe32af449fdb6bfb"></a>
**Пример на LMX · `yaml_get_version_string`**

Сохраним адрес, возвращённый `yaml_get_version_string`, и проверим его перед обращением к данным.

```lm2
const: @char: address := document\config\libyaml\yaml_get_version_string()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [api.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-9)

Источник: [yaml.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:23406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23406)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:59 (libyaml: yaml_get_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:23406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23406)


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

**Форма вызова [`yaml_mapping_end_event_initialize`](../document.lm2#L23493):**

```lm2
document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
```

**Реализация C:** [api.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-969)

Источник: [yaml.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:648 (libyaml: yaml_mapping_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)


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

**Форма вызова [`yaml_mapping_start_event_initialize`](../document.lm2#L23264):**

```lm2
document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**Реализация C:** [api.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-930)

Источник: [yaml.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-625) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-628) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-629) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251) · [yaml.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:635 (libyaml: yaml_mapping_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:23251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23251)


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

**Форма вызова [`yaml_parser_delete`](../document.lm2#L23529):**

```lm2
document\config\libyaml\yaml_parser_delete(input_parser)
```

**Реализация C:** [api.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-220)

Источник: [yaml.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [Адаптер LMX: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23525) · [example-reformatter.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-106) · [yaml.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1328) · [Адаптер LMX: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23525)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1332 (libyaml: yaml_parser_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1332) · [Адаптер LMX: document.lm2:23525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23525)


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

**Форма вызова [`yaml_parser_initialize`](../document.lm2#L23521):**

```lm2
document\config\libyaml\yaml_parser_initialize(input_parser)
```

**Реализация C:** [api.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-177)

Источник: [yaml.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [Адаптер LMX: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23516) · [example-reformatter.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-68) · [yaml.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1317) · [Адаптер LMX: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23516)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1323 (libyaml: yaml_parser_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1323) · [Адаптер LMX: document.lm2:23516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23516)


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

**Форма вызова [`yaml_parser_load`](../document.lm2#L23354):**

```lm2
document\config\libyaml\yaml_parser_load(input_parser input_document)
```

**Реализация C:** [loader.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=ru#line-87)

Источник: [yaml.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347) · [yaml.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1451) · [Адаптер LMX: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347) · [yaml.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1450) · [Адаптер LMX: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1457 (libyaml: yaml_parser_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:23347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23347)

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

**Форма вызова [`yaml_parser_parse`](../document.lm2#L23366):**

```lm2
document\config\libyaml\yaml_parser_parse(input_parser input_event)
```

**Реализация C:** [parser.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-189)

Источник: [yaml.h:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359) · [example-reformatter.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-91) · [yaml.h:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1426) · [Адаптер LMX: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359) · [yaml.h:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1425) · [Адаптер LMX: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1432 (libyaml: yaml_parser_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:23359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23359)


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

**Форма вызова [`yaml_parser_scan`](../document.lm2#L23391):**

```lm2
document\config\libyaml\yaml_parser_scan(input_parser input_token)
```

**Реализация C:** [scanner.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=ru#line-749)

Источник: [yaml.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384) · [yaml.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1401) · [Адаптер LMX: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384) · [yaml.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1402) · [Адаптер LMX: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1408 (libyaml: yaml_parser_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:23384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23384)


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

**Форма вызова [`yaml_parser_set_encoding`](../document.lm2#L23402):**

```lm2
document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
```

**Реализация C:** [api.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-342)

Источник: [yaml.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [Адаптер LMX: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396) · [yaml.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1380) · [Адаптер LMX: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396) · [yaml.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1379) · [Адаптер LMX: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1384 (libyaml: yaml_parser_set_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1384) · [Адаптер LMX: document.lm2:23396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23396)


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

**Форма вызова [`yaml_parser_set_input`](../document.lm2#L23379):**

```lm2
document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
```

**Реализация C:** [api.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-326)

Источник: [yaml.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [Адаптер LMX: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371) · [yaml.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1368) · [Адаптер LMX: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371) · [yaml.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1367) · [Адаптер LMX: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371) · [yaml.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1366) · [Адаптер LMX: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1373 (libyaml: yaml_parser_set_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1373) · [Адаптер LMX: document.lm2:23371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23371)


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

**Форма вызова [`yaml_parser_set_input_file`](../document.lm2#L23342):**

```lm2
document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
```

**Реализация C:** [api.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-309)

Источник: [yaml.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336) · [example-reformatter.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=ru#line-76) · [yaml.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1357) · [Адаптер LMX: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336) · [yaml.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1356) · [Адаптер LMX: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1361 (libyaml: yaml_parser_set_input_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:23336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23336)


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

**Форма вызова [`yaml_parser_set_input_string`](../document.lm2#L23331):**

```lm2
document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
```

**Реализация C:** [api.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-289)

Источник: [yaml.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323) · [yaml.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1342) · [Адаптер LMX: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323) · [yaml.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1341) · [Адаптер LMX: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323) · [yaml.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1343) · [Адаптер LMX: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1347 (libyaml: yaml_parser_set_input_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:23323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23323)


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

**Форма вызова [`yaml_scalar_event_initialize`](../document.lm2#L23288):**

```lm2
document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
```

**Реализация C:** [api.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-821)

Источник: [yaml.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-574) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269) · [yaml.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-568) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:580 (libyaml: yaml_scalar_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:23269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23269)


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

**Форма вызова [`yaml_sequence_end_event_initialize`](../document.lm2#L23498):**

```lm2
document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
```

**Реализация C:** [api.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-914)

Источник: [yaml.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-610) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:616 (libyaml: yaml_sequence_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)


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

**Форма вызова [`yaml_sequence_start_event_initialize`](../document.lm2#L23246):**

```lm2
document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

**Реализация C:** [api.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-875)

Источник: [yaml.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-597) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233) · [yaml.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:603 (libyaml: yaml_sequence_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23233)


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

**Форма вызова [`yaml_set_max_nest_level`](../document.lm2#L22970):**

```lm2
document\config\libyaml\yaml_set_max_nest_level(input_max)
```

**Реализация C:** [parser.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-179)

Источник: [yaml.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966) · [yaml.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1487) · [Адаптер LMX: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:1491 (libyaml: yaml_set_max_nest_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:22966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-22966)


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

**Форма вызова [`yaml_stream_end_event_initialize`](../document.lm2#L23503):**

```lm2
document\config\libyaml\yaml_stream_end_event_initialize(input_event)
```

**Реализация C:** [api.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-686)

Источник: [yaml.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488) · [yaml.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:502 (libyaml: yaml_stream_end_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:23488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23488)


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

**Форма вызова [`yaml_stream_start_event_initialize`](../document.lm2#L23318):**

```lm2
document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
```

**Реализация C:** [api.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-669)

Источник: [yaml.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311) · [yaml.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311) · [yaml.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:490 (libyaml: yaml_stream_start_event_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23311)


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

**Форма вызова [`yaml_token_delete`](../document.lm2#L23538):**

```lm2
document\config\libyaml\yaml_token_delete(input_token)
```

**Реализация C:** [api.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-584)

Источник: [yaml.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534) · [yaml.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Исходник C: yaml.h:345 (libyaml: yaml_token_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:23534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23534)
