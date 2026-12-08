# documents:libyaml — справка по методам

Закреплённая версия исходников: `0.2.7`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_aa8772a89603b566"></a>
## `yaml_alias_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `@const_yaml_char_t` | [in] Значение anchor. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_alias_event_initialize`](../document.lm2#L23084):**

```lm2
document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-797)

Источник: [yaml.h:555](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555) · [yaml.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L549) · [yaml.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L548)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_alias_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555)


<a id="method-capi_d208e0a9f6c2cf40"></a>
## `yaml_document_add_mapping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `@const_yaml_char_t` | [in] Sequence tag. |
| `style` | `yaml_mapping_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_mapping`](../document.lm2#L22900):**

```lm2
document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1290)

Источник: [yaml.h:931](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931) · [yaml.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L923) · [yaml.h:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L925) · [yaml.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L924)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_add_mapping](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931)


<a id="method-capi_75203c21606f8642"></a>
## `yaml_document_add_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `@const_yaml_char_t` | [in] Scalar tag. |
| `value` | `@const_yaml_char_t` | [in] Scalar value. |
| `length` | `int` | [in] Длина scalar value. |
| `style` | `yaml_scalar_style_t` | [in] Scalar style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_scalar`](../document.lm2#L22886):**

```lm2
document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1195)

Источник: [yaml.h:898](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898) · [yaml.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L888) · [yaml.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L891) · [yaml.h:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L892) · [yaml.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L889) · [yaml.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L890)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_add_scalar](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898)


<a id="method-capi_616ae835c8c7f099"></a>
## `yaml_document_add_sequence`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `document` | `@yaml_document_t` | [in,out] Document object. |
| `tag` | `@const_yaml_char_t` | [in] Sequence tag. |
| `style` | `yaml_sequence_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_document_add_sequence`](../document.lm2#L22914):**

```lm2
document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1245)

Источник: [yaml.h:915](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915) · [yaml.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L907) · [yaml.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L909) · [yaml.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L908)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_add_sequence](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915)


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

**Форма вызова [`yaml_document_append_mapping_pair`](../document.lm2#L22868):**

```lm2
document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1363)

Источник: [yaml.h:960](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960) · [yaml.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L951) · [yaml.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L953) · [yaml.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L952) · [yaml.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L954)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_append_mapping_pair](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960)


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

**Форма вызова [`yaml_document_append_sequence_item`](../document.lm2#L22852):**

```lm2
document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1335)

Источник: [yaml.h:945](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945) · [yaml.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L937) · [yaml.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L939) · [yaml.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L938)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_append_sequence_item](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945)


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

**Форма вызова [`yaml_document_delete`](../document.lm2#L23306):**

```lm2
document\config\libyaml\yaml_document_delete(input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1123)

Источник: [yaml.h:847](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847) · [yaml.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L843)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847)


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

**Форма вызова [`yaml_document_end_event_initialize`](../document.lm2#L23072):**

```lm2
document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-781)

Источник: [yaml.h:543](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543) · [yaml.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L536) · [yaml.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L537)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543)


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

**Форма вызова [`yaml_document_get_node`](../document.lm2#L22838):**

```lm2
document\config\libyaml\yaml_document_get_node(input_document input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1165)

Источник: [yaml.h:862](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862) · [yaml.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L855) · [yaml.h:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_get_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862)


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

**Форма вызова [`yaml_document_get_root_node`](../document.lm2#L23298):**

```lm2
document\config\libyaml\yaml_document_get_root_node(input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1180)

Источник: [yaml.h:881](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881) · [yaml.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L875)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_get_root_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881)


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

**Форма вызова [`yaml_document_initialize`](../document.lm2#L22934):**

```lm2
document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-1036)

Источник: [yaml.h:834](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834) · [yaml.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L818) · [yaml.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L827) · [yaml.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L825) · [yaml.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L823) · [yaml.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L821) · [yaml.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L819)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834)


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

**Форма вызова [`yaml_document_start_event_initialize`](../document.lm2#L23162):**

```lm2
document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-702)

Источник: [yaml.h:524](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524) · [yaml.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L510) · [yaml.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L517) · [yaml.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L515) · [yaml.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L513) · [yaml.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L511)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_document_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524)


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

**Форма вызова [`yaml_emitter_close`](../document.lm2#L23316):**

```lm2
document\config\libyaml\yaml_emitter_close(input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dumper.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-86)

Источник: [yaml.h:1982](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982) · [yaml.h:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1976)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_close](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_delete`](../document.lm2#L23339):**

```lm2
document\config\libyaml\yaml_emitter_delete(input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-392)

Источник: [yaml.h:1833](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833) · [example-reformatter.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L107) · [yaml.h:1829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1829)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833)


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

**Форма вызова [`yaml_emitter_dump`](../document.lm2#L23013):**

```lm2
document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dumper.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-112)

Источник: [yaml.h:1999](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999) · [yaml.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1993) · [yaml.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1992)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_dump](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_emit`](../document.lm2#L23025):**

```lm2
document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [emitter.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=ru#line-281)

Источник: [yaml.h:1956](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956) · [example-reformatter.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L102) · [yaml.h:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1949) · [yaml.h:1950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1950)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_emit](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956)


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

**Форма вызова [`yaml_emitter_flush`](../document.lm2#L23321):**

```lm2
document\config\libyaml\yaml_emitter_flush(input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [writer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=ru#line-32)

Источник: [yaml.h:2010](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010) · [yaml.h:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L2004)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_flush](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_initialize`](../document.lm2#L23326):**

```lm2
document\config\libyaml\yaml_emitter_initialize(input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-355)

Источник: [yaml.h:1824](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824) · [example-reformatter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L71) · [yaml.h:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1818)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824)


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

**Форма вызова [`yaml_emitter_open`](../document.lm2#L23331):**

```lm2
document\config\libyaml\yaml_emitter_open(input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [dumper.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=ru#line-62)

Источник: [yaml.h:1969](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969) · [yaml.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1963)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_open](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969)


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

**Форма вызова [`yaml_emitter_set_break`](../document.lm2#L23049):**

```lm2
document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-572)

Источник: [yaml.h:1939](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939) · [yaml.h:1934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1934) · [yaml.h:1935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1935)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_break](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_set_canonical`](../document.lm2#L22945):**

```lm2
document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-524)

Источник: [yaml.h:1899](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899) · [example-reformatter.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L82) · [yaml.h:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1895) · [yaml.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1894)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_canonical](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899)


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

**Форма вызова [`yaml_emitter_set_encoding`](../document.lm2#L23060):**

```lm2
document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-511)

Источник: [yaml.h:1888](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888) · [yaml.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1883) · [yaml.h:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1884)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888)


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

**Форма вызова [`yaml_emitter_set_indent`](../document.lm2#L22955):**

```lm2
document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-536)

Источник: [yaml.h:1909](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909) · [yaml.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1904) · [yaml.h:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1905)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_indent](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909)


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

**Форма вызова [`yaml_emitter_set_output`](../document.lm2#L23038):**

```lm2
document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-495)

Источник: [yaml.h:1877](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877) · [yaml.h:1872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1872) · [yaml.h:1870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1870) · [yaml.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1871)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_output](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_set_output_file`](../document.lm2#L22986):**

```lm2
document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-478)

Источник: [yaml.h:1865](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865) · [example-reformatter.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L80) · [yaml.h:1860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1860) · [yaml.h:1861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1861)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_output_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865)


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

**Форма вызова [`yaml_emitter_set_output_string`](../document.lm2#L23001):**

```lm2
document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-457)

Источник: [yaml.h:1851](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851) · [yaml.h:1843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1843) · [yaml.h:1844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1844) · [yaml.h:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1845) · [yaml.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1846)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_output_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_emitter_set_unicode`](../document.lm2#L22965):**

```lm2
document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-560)

Источник: [yaml.h:1929](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929) · [example-reformatter.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L83) · [yaml.h:1924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1924) · [yaml.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1925)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_unicode](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929)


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

**Форма вызова [`yaml_emitter_set_width`](../document.lm2#L22975):**

```lm2
document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-548)

Источник: [yaml.h:1919](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919) · [yaml.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1914) · [yaml.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1915)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_emitter_set_width](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919)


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

**Форма вызова [`yaml_event_delete`](../document.lm2#L23367):**

```lm2
document\config\libyaml\yaml_event_delete(input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-985)

Источник: [yaml.h:657](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657) · [yaml.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L653)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_event_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657)


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_get_max_nest_level`](../document.lm2#L23275):**

```lm2
document\config\libyaml\yaml_get_max_nest_level()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [parser.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-172)

Источник: [yaml.h:1477](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_get_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)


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

**Форма вызова [`yaml_get_version`](../document.lm2#L23288):**

```lm2
document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-19)

Источник: [yaml.h:70](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70) · [yaml.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L64) · [yaml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L65) · [yaml.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L66)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_get_version](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70)


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`yaml_get_version_string`](../document.lm2#L23267):**

```lm2
document\config\libyaml\yaml_get_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [api.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-9)

Источник: [yaml.h:59](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_get_version_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)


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

**Форма вызова [`yaml_mapping_end_event_initialize`](../document.lm2#L23349):**

```lm2
document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-969)

Источник: [yaml.h:648](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648) · [yaml.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L642)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_mapping_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648)


<a id="method-capi_eab280842ec8bc29"></a>
## `yaml_mapping_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `@const_yaml_char_t` | [in] Mapping anchor либо NULL. |
| `tag` | `@const_yaml_char_t` | [in] Mapping tag либо NULL. |
| `implicit` | `int` | [in] Можно ли опустить tag. |
| `style` | `yaml_mapping_style_t` | [in] Mapping style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_mapping_start_event_initialize`](../document.lm2#L23120):**

```lm2
document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-930)

Источник: [yaml.h:635](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635) · [yaml.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L626) · [yaml.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L625) · [yaml.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L628) · [yaml.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L629) · [yaml.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L627)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_mapping_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_parser_delete`](../document.lm2#L23385):**

```lm2
document\config\libyaml\yaml_parser_delete(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-220)

Источник: [yaml.h:1332](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332) · [example-reformatter.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L106) · [yaml.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1328)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_parser_initialize`](../document.lm2#L23377):**

```lm2
document\config\libyaml\yaml_parser_initialize(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-177)

Источник: [yaml.h:1323](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323) · [example-reformatter.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L68) · [yaml.h:1317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1317)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323)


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

**Форма вызова [`yaml_parser_load`](../document.lm2#L23210):**

```lm2
document\config\libyaml\yaml_parser_load(input_parser input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [loader.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=ru#line-87)

Источник: [yaml.h:1457](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457) · [yaml.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1451) · [yaml.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1450)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_load](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_parser_parse`](../document.lm2#L23222):**

```lm2
document\config\libyaml\yaml_parser_parse(input_parser input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-189)

Источник: [yaml.h:1432](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432) · [example-reformatter.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L91) · [yaml.h:1426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1426) · [yaml.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1425)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_parse](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432)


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

**Форма вызова [`yaml_parser_scan`](../document.lm2#L23247):**

```lm2
document\config\libyaml\yaml_parser_scan(input_parser input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scanner.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=ru#line-749)

Источник: [yaml.h:1408](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408) · [yaml.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1401) · [yaml.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1402)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_scan](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408)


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

**Форма вызова [`yaml_parser_set_encoding`](../document.lm2#L23258):**

```lm2
document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-342)

Источник: [yaml.h:1384](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384) · [yaml.h:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1380) · [yaml.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1379)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384)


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

**Форма вызова [`yaml_parser_set_input`](../document.lm2#L23235):**

```lm2
document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-326)

Источник: [yaml.h:1373](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373) · [yaml.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1368) · [yaml.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1367) · [yaml.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1366)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_set_input](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: YAML в stdin, результат в stdout.

**Форма вызова [`yaml_parser_set_input_file`](../document.lm2#L23198):**

```lm2
document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-309)

Источник: [yaml.h:1361](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361) · [example-reformatter.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L76) · [yaml.h:1357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1357) · [yaml.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1356)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_set_input_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361)


<a id="method-capi_a8565292d2ff7967"></a>
## `yaml_parser_set_input_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@yaml_parser_t` | [in,out] Parser object. |
| `input` | `const_uchar_ptr` | [in] Исходные данные. |
| `size` | `size_t` | [in] Длина source data, в байтах. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`yaml_parser_set_input_string`](../document.lm2#L23187):**

```lm2
document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-289)

Источник: [yaml.h:1347](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347) · [yaml.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1342) · [yaml.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1341) · [yaml.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1343)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_parser_set_input_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347)


<a id="method-capi_9349c36760223bc5"></a>
## `yaml_scalar_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `@const_yaml_char_t` | [in] Scalar anchor либо NULL. |
| `tag` | `@const_yaml_char_t` | [in] Scalar tag либо NULL. |
| `value` | `@const_yaml_char_t` | [in] Scalar value. |
| `length` | `int` | [in] Длина scalar value. |
| `plain_implicit` | `int` | [in] Можно ли опустить tag для plain style. |
| `quoted_implicit` | `int` | [in] Можно ли опустить tag для любого non-plain style. |
| `style` | `yaml_scalar_style_t` | [in] Scalar style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_scalar_event_initialize`](../document.lm2#L23144):**

```lm2
document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-821)

Источник: [yaml.h:580](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580) · [yaml.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L566) · [yaml.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L565) · [yaml.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L569) · [yaml.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L570) · [yaml.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L572) · [yaml.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L574) · [yaml.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L567) · [yaml.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L568)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_scalar_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580)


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

**Форма вызова [`yaml_sequence_end_event_initialize`](../document.lm2#L23354):**

```lm2
document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-914)

Источник: [yaml.h:616](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616) · [yaml.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L610)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_sequence_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616)


<a id="method-capi_d7175f78dfe9b20f"></a>
## `yaml_sequence_start_event_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@yaml_event_t` | [out] Пустой event object. |
| `anchor` | `@const_yaml_char_t` | [in] Sequence anchor либо NULL. |
| `tag` | `@const_yaml_char_t` | [in] Sequence tag либо NULL. |
| `implicit` | `int` | [in] Можно ли опустить tag. |
| `style` | `yaml_sequence_style_t` | [in] Sequence style. |

**Тип результата LMX:** `int`.

```c
YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )
```

**Нативный результат:** `int`.

**Форма вызова [`yaml_sequence_start_event_initialize`](../document.lm2#L23102):**

```lm2
document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-875)

Источник: [yaml.h:603](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603) · [yaml.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L594) · [yaml.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L593) · [yaml.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L596) · [yaml.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L597) · [yaml.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L595)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_sequence_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603)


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

**Форма вызова [`yaml_set_max_nest_level`](../document.lm2#L22826):**

```lm2
document\config\libyaml\yaml_set_max_nest_level(input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [parser.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=ru#line-179)

Источник: [yaml.h:1491](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491) · [yaml.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1487)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_set_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491)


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

**Форма вызова [`yaml_stream_end_event_initialize`](../document.lm2#L23359):**

```lm2
document\config\libyaml\yaml_stream_end_event_initialize(input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-686)

Источник: [yaml.h:502](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502) · [yaml.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L496)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_stream_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502)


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

**Форма вызова [`yaml_stream_start_event_initialize`](../document.lm2#L23174):**

```lm2
document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-669)

Источник: [yaml.h:490](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490) · [yaml.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L484) · [yaml.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L483)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_stream_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490)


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

**Форма вызова [`yaml_token_delete`](../document.lm2#L23394):**

```lm2
document\config\libyaml\yaml_token_delete(input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [api.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=ru#line-584)

Источник: [yaml.h:345](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345) · [yaml.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L341)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: YAML](https://ru.wikipedia.org/wiki/YAML) · [Репозиторий: libyaml: yaml_token_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345)
