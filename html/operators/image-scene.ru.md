# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

Группа: `image\scene`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_cgltf.lm3) | [Каталог](../../docs/core_catalog/catalog/documents_cgltf.lmx) |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_fast_obj.lm3) | [Каталог](../../docs/core_catalog/catalog/documents_fast_obj.lmx) |

## Содержание

- [Загрузка и импорт сцен](#purpose-loading)
- [Узлы, геометрия и материалы](#purpose-nodes)
- [Доступ к данным и ресурсы](#purpose-resources)

<a id="purpose-loading"></a>
## Загрузка и импорт сцен

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L83)
- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L84)
- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L85)
- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L132)
- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L134)
- [`image\scene\cgltf_parse`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L141)
- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L143)
- [`image\scene\fast_obj_read`](../../docs/core_catalog/catalog/documents_fast_obj.lmx#L57)
- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/catalog/documents_fast_obj.lmx#L58)

<a id="example-capi_5849ffce6b154bdf"></a>
### Пример: `image\scene\fast_obj_read_with_callbacks`

Проверка отказа при отсутствии таблицы файловых callbacks до начала I/O.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_fast_obj\capi_5849ffce6b154bdf(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | `"unused.obj"` — Корректный путь-заглушка с завершающим нулём; на этом пути ошибки файл не открывается. |
| `callbacks` | `0` — Нативный `null` вместо таблицы callback. |
| `user_data` | `0` — Нативный `null` вместо пользовательских данных callback. |

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx)

<a id="purpose-nodes"></a>
## Узлы, геометрия и материалы

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L88)
- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L89)
- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L90)
- [`image\scene\cgltf_material_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L135)
- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L136)
- [`image\scene\cgltf_node_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L137)
- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L138)
- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L139)
- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L211)
- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L217)

<a id="purpose-resources"></a>
## Доступ к данным и ресурсы

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L82)
- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L86)
- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L87)
- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L91)
- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L92)
- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L93)
- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L95)
- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L97)
- [`image\scene\cgltf_component_size`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L104)
- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L105)
- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L106)
- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L107)
- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L116)
- [`image\scene\cgltf_free`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L118)
- [`image\scene\cgltf_image_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L121)
- [`image\scene\cgltf_light_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L131)
- [`image\scene\cgltf_num_components`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L140)
- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L209)
- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L210)
- [`image\scene\cgltf_validate`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L219)
- [`image\scene\cgltf_write`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L220)
- [`image\scene\cgltf_write_file`](../../docs/core_catalog/catalog/documents_cgltf.lmx#L232)
- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/catalog/documents_fast_obj.lmx#L56)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Пример: `image\scene\cgltf_num_components`

Чтение числа скалярных компонентов типа accessor vec3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_cgltf\capi_0e4d6da9bdb099c2(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `type` | Значение `cgltf_type_vec3` перечисления `cgltf_type` с сохранением точного C ABI перечисления. |

В проверке примера ожидается: `3`.

[Пример и проверка результата](../../docs/core_catalog/bindings/documents_cgltf.help.lmx)

[Все группы операторов](../operators.ru.md)
