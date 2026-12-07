# documents:libyaml — справка по методам

Закреплённая версия исходников: `0.2.7`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_aa8772a89603b566"></a>
## `yaml_alias_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `anchor` | `const yaml_char_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_alias_event_initialize(event := input_event; anchor := input_anchor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:555](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d208e0a9f6c2cf40"></a>
## `yaml_document_add_mapping`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `style` | `yaml_mapping_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_add_mapping(document := input_document; tag := input_tag; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:931](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75203c21606f8642"></a>
## `yaml_document_add_scalar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `value` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `length` | `int` | Параметр исходного C-объявления. |
| `style` | `yaml_scalar_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_add_scalar(document := input_document; tag := input_tag; value := input_value; length := input_length; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:898](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_616ae835c8c7f099"></a>
## `yaml_document_add_sequence`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `style` | `yaml_sequence_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_add_sequence(document := input_document; tag := input_tag; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:915](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8549628be11afe1"></a>
## `yaml_document_append_mapping_pair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `mapping` | `int` | Параметр исходного C-объявления. |
| `key` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_append_mapping_pair ( yaml_document_t * document , int mapping , int key , int value )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_append_mapping_pair(document := input_document; mapping := input_mapping; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:960](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f828f9735d289732"></a>
## `yaml_document_append_sequence_item`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `sequence` | `int` | Параметр исходного C-объявления. |
| `item` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_append_sequence_item ( yaml_document_t * document , int sequence , int item )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_append_sequence_item(document := input_document; sequence := input_sequence; item := input_item)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:945](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d3a77310999549b"></a>
## `yaml_document_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_document_delete ( yaml_document_t * document )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_delete(document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:847](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4b0bb01db806874"></a>
## `yaml_document_end_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `implicit` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_end_event_initialize ( yaml_event_t * event , int implicit )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_end_event_initialize(event := input_event; implicit := input_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:543](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_374859ede9aab319"></a>
## `yaml_document_get_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_node ( yaml_document_t * document , int index )
```

**Native result:** `yaml_node_t *`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_get_node(document := input_document; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:862](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_407a4af8de805eae"></a>
## `yaml_document_get_root_node`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( yaml_node_t * ) yaml_document_get_root_node ( yaml_document_t * document )
```

**Native result:** `yaml_node_t *`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_get_root_node(document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:881](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bdee284069d4a92"></a>
## `yaml_document_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |
| `version_directive` | `yaml_version_directive_t *` | Параметр исходного C-объявления. |
| `tag_directives_start` | `yaml_tag_directive_t *` | Параметр исходного C-объявления. |
| `tag_directives_end` | `yaml_tag_directive_t *` | Параметр исходного C-объявления. |
| `start_implicit` | `int` | Параметр исходного C-объявления. |
| `end_implicit` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_initialize ( yaml_document_t * document , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int start_implicit , int end_implicit )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_initialize(document := input_document; version_directive := input_version_directive; tag_directives_start := input_tag_directives_start; tag_directives_end := input_tag_directives_end; start_implicit := input_start_implicit; end_implicit := input_end_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:834](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34a292517f1964a0"></a>
## `yaml_document_start_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `version_directive` | `yaml_version_directive_t *` | Параметр исходного C-объявления. |
| `tag_directives_start` | `yaml_tag_directive_t *` | Параметр исходного C-объявления. |
| `tag_directives_end` | `yaml_tag_directive_t *` | Параметр исходного C-объявления. |
| `implicit` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_document_start_event_initialize ( yaml_event_t * event , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int implicit )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_document_start_event_initialize(event := input_event; version_directive := input_version_directive; tag_directives_start := input_tag_directives_start; tag_directives_end := input_tag_directives_end; implicit := input_implicit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:524](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1470938906b3d461"></a>
## `yaml_emitter_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_close ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_close(emitter := input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1982](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_026502298859ccb8"></a>
## `yaml_emitter_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_delete ( yaml_emitter_t * emitter )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_delete(emitter := input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1833](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833) · [example-reformatter.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_519ad1ebd882cc1f"></a>
## `yaml_emitter_dump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_dump ( yaml_emitter_t * emitter , yaml_document_t * document )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_dump(emitter := input_emitter; document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1999](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db07db0376b5f832"></a>
## `yaml_emitter_emit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_emit ( yaml_emitter_t * emitter , yaml_event_t * event )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_emit(emitter := input_emitter; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1956](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956) · [example-reformatter.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b31cc29627ac10a0"></a>
## `yaml_emitter_flush`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_flush ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_flush(emitter := input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:2010](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_146a6e56f19d81ea"></a>
## `yaml_emitter_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_initialize ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_initialize(emitter := input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1824](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824) · [example-reformatter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfee24bf8ae67038"></a>
## `yaml_emitter_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_emitter_open ( yaml_emitter_t * emitter )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_open(emitter := input_emitter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1969](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47cd6092b191ed54"></a>
## `yaml_emitter_set_break`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `line_break` | `yaml_break_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_break ( yaml_emitter_t * emitter , yaml_break_t line_break )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_break(emitter := input_emitter; line_break := input_line_break)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1939](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0daf0d54090aca0e"></a>
## `yaml_emitter_set_canonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `canonical` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_canonical ( yaml_emitter_t * emitter , int canonical )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_canonical(emitter := input_emitter; canonical := input_canonical)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1899](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899) · [example-reformatter.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f7502fa4e4616bc"></a>
## `yaml_emitter_set_encoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `encoding` | `yaml_encoding_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_encoding ( yaml_emitter_t * emitter , yaml_encoding_t encoding )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_encoding(emitter := input_emitter; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1888](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ef51ff19062bd6d"></a>
## `yaml_emitter_set_indent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `indent` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_indent ( yaml_emitter_t * emitter , int indent )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_indent(emitter := input_emitter; indent := input_indent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1909](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3553ff50ea31b1a"></a>
## `yaml_emitter_set_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `handler` | `yaml_write_handler_t *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output ( yaml_emitter_t * emitter , yaml_write_handler_t * handler , void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_output(emitter := input_emitter; handler := input_handler; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1877](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_298c088b0780f441"></a>
## `yaml_emitter_set_output_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `file` | `FILE *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_file ( yaml_emitter_t * emitter , FILE * file )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_output_file(emitter := input_emitter; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1865](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865) · [example-reformatter.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b87d3db75bc675f6"></a>
## `yaml_emitter_set_output_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `output` | `unsigned char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `size_written` | `size_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_output_string ( yaml_emitter_t * emitter , unsigned char * output , size_t size , size_t * size_written )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_output_string(emitter := input_emitter; output := input_output; size := input_size; size_written := input_size_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1851](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7e71f1a79311bca"></a>
## `yaml_emitter_set_unicode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `unicode` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_unicode ( yaml_emitter_t * emitter , int unicode )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_unicode(emitter := input_emitter; unicode := input_unicode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1929](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929) · [example-reformatter.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3e7d40768469049"></a>
## `yaml_emitter_set_width`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `emitter` | `yaml_emitter_t *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_emitter_set_width ( yaml_emitter_t * emitter , int width )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_emitter_set_width(emitter := input_emitter; width := input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1919](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5adb1a7fb7cbbba3"></a>
## `yaml_event_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_event_delete ( yaml_event_t * event )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_event_delete(event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:657](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a91736824a0826b"></a>
## `yaml_get_max_nest_level`

### Аргументы

Без аргументов.

```c
YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_get_max_nest_level()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [yaml.h:1477](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c51473f694120975"></a>
## `yaml_get_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `major` | `int *` | Параметр исходного C-объявления. |
| `minor` | `int *` | Параметр исходного C-объявления. |
| `patch` | `int *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_get_version ( int * major , int * minor , int * patch )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_get_version(major := input_major; minor := input_minor; patch := input_patch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:70](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe32af449fdb6bfb"></a>
## `yaml_get_version_string`

### Аргументы

Без аргументов.

```c
YAML_DECLARE ( const char * ) yaml_get_version_string ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_get_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [yaml.h:59](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bafafde262dd29cf"></a>
## `yaml_mapping_end_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_mapping_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_mapping_end_event_initialize(event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:648](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eab280842ec8bc29"></a>
## `yaml_mapping_start_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `anchor` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `implicit` | `int` | Параметр исходного C-объявления. |
| `style` | `yaml_mapping_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_mapping_start_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; implicit := input_implicit; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:635](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff77ab45a161a1e3"></a>
## `yaml_parser_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_parser_delete ( yaml_parser_t * parser )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_delete(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1332](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332) · [example-reformatter.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b9aafe4da5a38ce"></a>
## `yaml_parser_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_parser_initialize ( yaml_parser_t * parser )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_initialize(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1323](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323) · [example-reformatter.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_123d0afba056685c"></a>
## `yaml_parser_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `document` | `yaml_document_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_parser_load ( yaml_parser_t * parser , yaml_document_t * document )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_load(parser := input_parser; document := input_document)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1457](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c71e56ca4bb5cc4"></a>
## `yaml_parser_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_parser_parse ( yaml_parser_t * parser , yaml_event_t * event )
```

**Native result:** `int`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_parse(parser := input_parser; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1432](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432) · [example-reformatter.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d61867547553cc2"></a>
## `yaml_parser_scan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `token` | `yaml_token_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_parser_scan ( yaml_parser_t * parser , yaml_token_t * token )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_scan(parser := input_parser; token := input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1408](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fd6a018efd7f0d5"></a>
## `yaml_parser_set_encoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `encoding` | `yaml_encoding_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_parser_set_encoding ( yaml_parser_t * parser , yaml_encoding_t encoding )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_set_encoding(parser := input_parser; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1384](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c3463a2b87c72db"></a>
## `yaml_parser_set_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `handler` | `yaml_read_handler_t *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input ( yaml_parser_t * parser , yaml_read_handler_t * handler , void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_set_input(parser := input_parser; handler := input_handler; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1373](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4cb66fe9f4078aed"></a>
## `yaml_parser_set_input_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `file` | `FILE *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_file ( yaml_parser_t * parser , FILE * file )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_set_input_file(parser := input_parser; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1361](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361) · [example-reformatter.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8565292d2ff7967"></a>
## `yaml_parser_set_input_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `yaml_parser_t *` | Параметр исходного C-объявления. |
| `input` | `const unsigned char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_parser_set_input_string(parser := input_parser; input := input_input; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1347](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9349c36760223bc5"></a>
## `yaml_scalar_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `anchor` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `value` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `length` | `int` | Параметр исходного C-объявления. |
| `plain_implicit` | `int` | Параметр исходного C-объявления. |
| `quoted_implicit` | `int` | Параметр исходного C-объявления. |
| `style` | `yaml_scalar_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_scalar_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; value := input_value; length := input_length; plain_implicit := input_plain_implicit; quoted_implicit := input_quoted_implicit; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:580](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88cb000880398ea7"></a>
## `yaml_sequence_end_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_sequence_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_sequence_end_event_initialize(event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:616](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7175f78dfe9b20f"></a>
## `yaml_sequence_start_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `anchor` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `tag` | `const yaml_char_t *` | Параметр исходного C-объявления. |
| `implicit` | `int` | Параметр исходного C-объявления. |
| `style` | `yaml_sequence_style_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_sequence_start_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; implicit := input_implicit; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:603](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b61e8c0853d4a3dc"></a>
## `yaml_set_max_nest_level`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `max` | `int` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_set_max_nest_level ( int max )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_set_max_nest_level(max := input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:1491](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f94ec5d9acb59493"></a>
## `yaml_stream_end_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_stream_end_event_initialize ( yaml_event_t * event )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_stream_end_event_initialize(event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:502](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_388ac85491bb65b4"></a>
## `yaml_stream_start_event_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `event` | `yaml_event_t *` | Параметр исходного C-объявления. |
| `encoding` | `yaml_encoding_t` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( int ) yaml_stream_start_event_initialize ( yaml_event_t * event , yaml_encoding_t encoding )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_stream_start_event_initialize(event := input_event; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:490](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41d5ade9f8a89567"></a>
## `yaml_token_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `token` | `yaml_token_t *` | Параметр исходного C-объявления. |

```c
YAML_DECLARE ( void ) yaml_token_delete ( yaml_token_t * token )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\config\libyaml\yaml_token_delete(token := input_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [yaml.h:345](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
