# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

Группа: `image\scene`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_cgltf.lm3) | Разбор и проверка glTF 2, операции доступа к данным. |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_fast_obj.lm3) | Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые обработчики. |

## Содержание

- [Загрузка и импорт сцен](#purpose-loading)
- [Узлы, геометрия и материалы](#purpose-nodes)
- [Доступ к данным и ресурсы](#purpose-resources)

<a id="purpose-loading"></a>
## Загрузка и импорт сцен

Разбор создаёт описание сцены; внешние буферы и данные геометрии загружаются по договору выбранного формата. После загрузки проверьте документ и сохраняйте его до конца работы с объектами сцены.

- `image\scene\cgltf_accessor_read_float`
- `image\scene\cgltf_accessor_read_index`
- `image\scene\cgltf_accessor_read_uint`
- `image\scene\cgltf_load_buffer_base64`
- `image\scene\cgltf_load_buffers`
- `image\scene\cgltf_parse`
- `image\scene\cgltf_parse_file`
- `image\scene\fast_obj_read`
- `image\scene\fast_obj_read_with_callbacks`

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

[Пример на LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L79)

<a id="purpose-nodes"></a>
## Узлы, геометрия и материалы

Узлы задают иерархию и преобразования, mesh — геометрию, material — её оформление. Индексы помогают найти положение объекта в документе, а accessor описывает способ чтения элементов буфера.

- `image\scene\cgltf_animation_channel_index`
- `image\scene\cgltf_animation_index`
- `image\scene\cgltf_animation_sampler_index`
- `image\scene\cgltf_material_index`
- `image\scene\cgltf_mesh_index`
- `image\scene\cgltf_node_index`
- `image\scene\cgltf_node_transform_local`
- `image\scene\cgltf_node_transform_world`
- `image\scene\cgltf_skin_index`
- `image\scene\cgltf_texture_index`

<a id="purpose-resources"></a>
## Доступ к данным и ресурсы

Accessor определяет тип элемента, число компонентов и расположение данных. Помощники чтения учитывают это представление; освобождайте документ после последнего обращения к его буферам и объектам.

- `image\scene\cgltf_accessor_index`
- `image\scene\cgltf_accessor_unpack_floats`
- `image\scene\cgltf_accessor_unpack_indices`
- `image\scene\cgltf_buffer_index`
- `image\scene\cgltf_buffer_view_data`
- `image\scene\cgltf_buffer_view_index`
- `image\scene\cgltf_calc_size`
- `image\scene\cgltf_camera_index`
- `image\scene\cgltf_component_size`
- `image\scene\cgltf_copy_extras_json`
- `image\scene\cgltf_decode_string`
- `image\scene\cgltf_decode_uri`
- `image\scene\cgltf_find_accessor`
- `image\scene\cgltf_free`
- `image\scene\cgltf_image_index`
- `image\scene\cgltf_light_index`
- `image\scene\cgltf_num_components`
- `image\scene\cgltf_sampler_index`
- `image\scene\cgltf_scene_index`
- `image\scene\cgltf_validate`
- `image\scene\cgltf_write`
- `image\scene\cgltf_write_file`
- `image\scene\fast_obj_destroy`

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

[Пример на LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L60)

[Все группы операторов](../operators.ru.md)
