# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\scene`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L80689) | Разбор и проверка glTF 2, операции доступа к данным. |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L81375) | Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые обработчики. |

## Содержание

- [Загрузка и импорт сцен](#purpose-loading)
- [Узлы, геометрия и материалы](#purpose-nodes)
- [Доступ к данным и ресурсы](#purpose-resources)

<a id="purpose-loading"></a>
## Загрузка и импорт сцен

Разбор создаёт описание сцены; внешние буферы и данные геометрии загружаются по договору выбранного формата. После загрузки проверьте документ и сохраняйте его до конца работы с объектами сцены.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `element_size`, `index` | В accessor_read_float/uint element_size — ёмкость out в компонентах соответствующего типа; index выбирает элемент accessor. |
| `out`, `out_data` | Место для загруженной сцены, массива байтов или компонентов выбранного элемента accessor. |
| `size` | В cgltf_parse — длина входного документа в байтах; в cgltf_load_buffer_base64 — требуемая длина декодированного массива байтов. |
| `options`, `callbacks`, `user_data` | Настройки чтения, обработчики файла/памяти и их пользовательские данные. |
| `path`, `gltf_path`, `data`, `base64` | Путь документа или входные байты и длина. gltf_path задаёт базу для поиска внешних ресурсов glTF. |
| `accessor` | Описание доступа, номер элемента и размер элемента при чтении структурированных данных. |

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L80791)
- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L80763)
- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L80796)
- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L80777)
- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L80977)
- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L80737)
- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L81001)
- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L81391)
- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L81403)

<a id="example-capi_5849ffce6b154bdf"></a>
### Пример: `image\scene\fast_obj_read_with_callbacks`

Проверка отказа при отсутствии таблицы файловых callbacks до начала I/O.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\scene\fast_obj\prepared\fast_obj_read_with_callbacks(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | `"unused.obj"` — Корректный путь-заглушка с завершающим нулём; на этом пути ошибки файл не открывается. |
| `callbacks` | `0` — Нативный `null` вместо таблицы callback. |
| `user_data` | `0` — Нативный `null` вместо пользовательских данных callback. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx#L80)

<a id="purpose-nodes"></a>
## Узлы, геометрия и материалы

Узлы задают иерархию и преобразования, mesh — геометрию, material — её оформление. Индексы помогают найти положение объекта в документе, а accessor описывает способ чтения элементов буфера.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `data` | Документ glTF, содержащий искомый объект. |
| `node`, `object`, `animation` | Узел либо объект документа, положение которого запрашивается. |
| `out_matrix` | Массив из 16 чисел для локальной или мировой матрицы узла. |

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L80840)
- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L80889)
- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L80845)
- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L80919)
- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L80924)
- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L80929)
- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L80960)
- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L80965)
- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L80944)
- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L80949)

<a id="purpose-resources"></a>
## Доступ к данным и ресурсы

Accessor определяет тип элемента, число компонентов и расположение данных. Помощники чтения учитывают это представление; освобождайте документ после последнего обращения к его буферам и объектам.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `size` | В cgltf_write — выходной буфер JSON и его ёмкость; результат сообщает требуемое число байтов вместе с завершающим NUL. |
| `data`, `options` | Документ сцены и настройки работы с его памятью. |
| `accessor`, `view`, `mesh`, `prim`, `object`, `extras` | Описание элементов, диапазон буфера или объект сцены, из которого извлекаются данные. |
| `index`, `float_count`, `index_count`, `dest_size`, `out_component_size`, `component_type`, `type` | Номер элемента, ёмкость назначения и описание типа/числа компонентов. |
| `out`, `dest` | Выходной массив или место для прочитанного значения. |
| `path`, `uri`, `string` | Путь, URI или строка и доступный размер её буфера. |

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L80884)
- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L80710)
- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L80751)
- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L80894)
- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L81031)
- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L80899)
- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L80828)
- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L80904)
- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L80807)
- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L80873)
- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L81011)
- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L81021)
- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L80697)
- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L80855)
- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L80909)
- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L80914)
- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L80817)
- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L80934)
- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L80939)
- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L80860)
- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L80724)
- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L80989)
- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L81381)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Пример: `image\scene\cgltf_num_components`

Чтение числа скалярных компонентов типа accessor vec3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\scene\cgltf\prepared\cgltf_num_components(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `type` | Значение `cgltf_type_vec3` перечисления `cgltf_type` с сохранением точного C ABI перечисления. |

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
