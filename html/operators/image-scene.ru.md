# Графические сцены

[Все группы операторов](../operators.ru.md)

Группа: `image\scene`.

## Библиотеки

- [cgltf](#library-documents-cgltf)
- [fast_obj](#library-documents-fast-obj)

<a id="library-documents-cgltf"></a>
## cgltf

Разбор и проверка glTF 2, операции accessors. Владение документами и внешними буферами определяется настроенными аллокатором и файловыми callbacks.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_cgltf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_cgltf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_cgltf.lmx)

### Пример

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
| `type` | The admitted cgltf\_type enum value cgltf\_type\_vec3, preserving its exact C enum ABI. |

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_cgltf.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `cgltf/cgltf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\scene\cgltf_accessor_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L891) | `cgltf_size cgltf_accessor_index ( const cgltf_data * data , const cgltf_accessor * object )` |
| [`image\scene\cgltf_accessor_read_float`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L875) | `cgltf_bool cgltf_accessor_read_float ( const cgltf_accessor * accessor , cgltf_size index , cgltf_float * out , cgltf_size element_size )` |
| [`image\scene\cgltf_accessor_read_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L877) | `cgltf_size cgltf_accessor_read_index ( const cgltf_accessor * accessor , cgltf_size index )` |
| [`image\scene\cgltf_accessor_read_uint`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L876) | `cgltf_bool cgltf_accessor_read_uint ( const cgltf_accessor * accessor , cgltf_size index , cgltf_uint * out , cgltf_size element_size )` |
| [`image\scene\cgltf_accessor_unpack_floats`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L883) | `cgltf_size cgltf_accessor_unpack_floats ( const cgltf_accessor * accessor , cgltf_float * out , cgltf_size float_count )` |
| [`image\scene\cgltf_accessor_unpack_indices`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L884) | `cgltf_size cgltf_accessor_unpack_indices ( const cgltf_accessor * accessor , void * out , cgltf_size out_component_size , cgltf_size index_count )` |
| [`image\scene\cgltf_animation_channel_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L904) | `cgltf_size cgltf_animation_channel_index ( const cgltf_animation * animation , const cgltf_animation_channel * object )` |
| [`image\scene\cgltf_animation_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L902) | `cgltf_size cgltf_animation_index ( const cgltf_data * data , const cgltf_animation * object )` |
| [`image\scene\cgltf_animation_sampler_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L903) | `cgltf_size cgltf_animation_sampler_index ( const cgltf_animation * animation , const cgltf_animation_sampler * object )` |
| [`image\scene\cgltf_buffer_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L893) | `cgltf_size cgltf_buffer_index ( const cgltf_data * data , const cgltf_buffer * object )` |
| [`image\scene\cgltf_buffer_view_data`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L871) | `const uint8_t * cgltf_buffer_view_data ( const cgltf_buffer_view * view )` |
| [`image\scene\cgltf_buffer_view_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L892) | `cgltf_size cgltf_buffer_view_index ( const cgltf_data * data , const cgltf_buffer_view * object )` |
| [`image\scene\cgltf_calc_size`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L881) | `cgltf_size cgltf_calc_size ( cgltf_type type , cgltf_component_type component_type )` |
| [`image\scene\cgltf_camera_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L898) | `cgltf_size cgltf_camera_index ( const cgltf_data * data , const cgltf_camera * object )` |
| [`image\scene\cgltf_component_size`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L880) | `cgltf_size cgltf_component_size ( cgltf_component_type component_type )` |
| [`image\scene\cgltf_copy_extras_json`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L887) | `cgltf_result cgltf_copy_extras_json ( const cgltf_data * data , const cgltf_extras * extras , char * dest , cgltf_size * dest_size )` |
| [`image\scene\cgltf_decode_string`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L861) | `cgltf_size cgltf_decode_string ( char * string )` |
| [`image\scene\cgltf_decode_uri`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L862) | `cgltf_size cgltf_decode_uri ( char * uri )` |
| [`image\scene\cgltf_find_accessor`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L873) | `const cgltf_accessor * cgltf_find_accessor ( const cgltf_primitive * prim , cgltf_attribute_type type , cgltf_int index )` |
| [`image\scene\cgltf_free`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L866) | `void cgltf_free ( cgltf_data * data )` |
| [`image\scene\cgltf_image_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L894) | `cgltf_size cgltf_image_index ( const cgltf_data * data , const cgltf_image * object )` |
| [`image\scene\cgltf_light_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L899) | `cgltf_size cgltf_light_index ( const cgltf_data * data , const cgltf_light * object )` |
| [`image\scene\cgltf_load_buffer_base64`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L859) | `cgltf_result cgltf_load_buffer_base64 ( const cgltf_options * options , cgltf_size size , const char * base64 , void * * out_data )` |
| [`image\scene\cgltf_load_buffers`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L854) | `cgltf_result cgltf_load_buffers ( const cgltf_options * options , cgltf_data * data , const char * gltf_path )` |
| [`image\scene\cgltf_material_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L890) | `cgltf_size cgltf_material_index ( const cgltf_data * data , const cgltf_material * object )` |
| [`image\scene\cgltf_mesh_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L889) | `cgltf_size cgltf_mesh_index ( const cgltf_data * data , const cgltf_mesh * object )` |
| [`image\scene\cgltf_node_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L900) | `cgltf_size cgltf_node_index ( const cgltf_data * data , const cgltf_node * object )` |
| [`image\scene\cgltf_node_transform_local`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L868) | `void cgltf_node_transform_local ( const cgltf_node * node , cgltf_float * out_matrix )` |
| [`image\scene\cgltf_node_transform_world`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L869) | `void cgltf_node_transform_world ( const cgltf_node * node , cgltf_float * out_matrix )` |
| [`image\scene\cgltf_num_components`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L879) | `cgltf_size cgltf_num_components ( cgltf_type type )` |
| [`image\scene\cgltf_parse`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L843) | `cgltf_result cgltf_parse ( const cgltf_options * options , const void * data , cgltf_size size , cgltf_data * * out_data )` |
| [`image\scene\cgltf_parse_file`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L849) | `cgltf_result cgltf_parse_file ( const cgltf_options * options , const char * path , cgltf_data * * out_data )` |
| [`image\scene\cgltf_sampler_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L896) | `cgltf_size cgltf_sampler_index ( const cgltf_data * data , const cgltf_sampler * object )` |
| [`image\scene\cgltf_scene_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L901) | `cgltf_size cgltf_scene_index ( const cgltf_data * data , const cgltf_scene * object )` |
| [`image\scene\cgltf_skin_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L897) | `cgltf_size cgltf_skin_index ( const cgltf_data * data , const cgltf_skin * object )` |
| [`image\scene\cgltf_texture_index`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L895) | `cgltf_size cgltf_texture_index ( const cgltf_data * data , const cgltf_texture * object )` |
| [`image\scene\cgltf_validate`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf.h#L864) | `cgltf_result cgltf_validate ( cgltf_data * data )` |

#### `cgltf/cgltf_write.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\scene\cgltf_write`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf_write.h#L43) | `cgltf_size cgltf_write ( const cgltf_options * options , char * buffer , cgltf_size size , const cgltf_data * data )` |
| [`image\scene\cgltf_write_file`](../../third_party/lmx_c99_compact/vendor/cgltf/cgltf_write.h#L42) | `cgltf_result cgltf_write_file ( const cgltf_options * options , const char * path , const cgltf_data * data )` |

<a id="library-documents-fast-obj"></a>
## fast_obj

Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые callbacks. Загруженная сетка владеет массивами и освобождается через fast_obj_destroy.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_fast_obj.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_fast_obj.lmx)

### Пример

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
| `path` | `"unused.obj"` — A valid zero-terminated placeholder path; never opened on this error path. |
| `callbacks` | `0` — Native null callback table. |
| `user_data` | `0` — Native null callback user data. |

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_fast_obj.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\scene\fast_obj_destroy`](../../third_party/lmx_c99_compact/vendor/fast_obj/fast_obj.h#L177) | `void fast_obj_destroy ( fastObjMesh * mesh )` |
| [`image\scene\fast_obj_read`](../../third_party/lmx_c99_compact/vendor/fast_obj/fast_obj.h#L175) | `fastObjMesh * fast_obj_read ( const char * path )` |
| [`image\scene\fast_obj_read_with_callbacks`](../../third_party/lmx_c99_compact/vendor/fast_obj/fast_obj.h#L176) | `fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )` |

[Все группы операторов](../operators.ru.md)
