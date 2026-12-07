# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\scene`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65420) | Разбор и проверка glTF 2, операции доступа к данным. |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65981) | Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые обработчики. |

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

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L65492)

  **Форма вызова [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L65492):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:875](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1a7cf4ba615bf17a).

- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L65504)

  **Форма вызова [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L65504):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:877](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_bfbd00176ce64d81).

- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L65476)

  **Форма вызова [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L65476):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:876](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L876)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_b0d34facfba52ca6).

- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L65776)

  **Форма вызова [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L65776):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:859](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3ecfdbde1ed5c3ff).

- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L65834)

  **Форма вызова [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L65834):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:854](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d5ade72101be0f63).

- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L65792)

  **Форма вызова [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L65792):**

  ```lm2
  image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:843](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L843)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_638011558c3e39a9).

- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L65806)

  **Форма вызова [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L65806):**

  ```lm2
  image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:849](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L849)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e31ea90af83e755).

- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L65989)

  **Форма вызова [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L65989):**

  ```lm2
  image\scene\fast_obj\fast_obj_read(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fast_obj.h:175](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_41fe1c6e5be4d9fe).

- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L66003)

  **Форма вызова [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L66003):**

  ```lm2
  image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fast_obj.h:176](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_5849ffce6b154bdf).

<a id="example-capi_5849ffce6b154bdf"></a>
### Шаблон вызова: `image\scene\fast_obj_read_with_callbacks`

Проверка отказа при отсутствии таблицы файловых обработчиков до начала ввода-вывода.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_documents_fast_obj_readonly_char_e97410b82a: path
        c.lmx_documents_fast_obj_readonly_fastObjCallbacks_8af222888f: callbacks
        @: user_data
        return: @c.fastObjMesh
        run:
            return: image\scene\fast_obj_read_with_callbacks(path callbacks user_data)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | `"unused.obj"` — A valid zero-terminated placeholder path; never opened on this error path. |
| `callbacks` | `0` — Native null callback table. |
| `user_data` | `0` — Native null callback user data. |

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-nodes"></a>
## Узлы, геометрия и материалы

Узлы задают иерархию и преобразования, mesh — геометрию, material — её оформление. Индексы помогают найти положение объекта в документе, а accessor описывает способ чтения элементов буфера.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `data` | Документ glTF, содержащий искомый объект. |
| `node`, `object`, `animation` | Узел либо объект документа, положение которого запрашивается. |
| `out_matrix` | Массив из 16 чисел для локальной или мировой матрицы узла. |

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L65546)

  **Форма вызова [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L65546):**

  ```lm2
  image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:904](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_9ca5b42c229447fc).

- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L65719)

  **Форма вызова [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L65719):**

  ```lm2
  image\scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:902](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L902)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f6fdee61f769c570).

- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L65558)

  **Форма вызова [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L65558):**

  ```lm2
  image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:903](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_eb2e8ffe4929340e).

- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L65671)

  **Форма вызова [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L65671):**

  ```lm2
  image\scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:890](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7279770fd6922458).

- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L65582)

  **Форма вызова [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L65582):**

  ```lm2
  image\scene\cgltf\cgltf_mesh_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:889](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6fd247c65a86bf2c).

- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L65623)

  **Форма вызова [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L65623):**

  ```lm2
  image\scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:900](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6765d7f87c6fcb47).

- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L65754)

  **Форма вызова [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L65754):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:868](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L868)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_943678db7a8db365).

- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L65760)

  **Форма вызова [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L65760):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:869](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L869)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc4a7701e044c46e).

- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L65647)

  **Форма вызова [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L65647):**

  ```lm2
  image\scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:897](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_05c1d324e7c8a5c5).

- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L65611)

  **Форма вызова [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L65611):**

  ```lm2
  image\scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:895](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_5cabe6041b41d7de).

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

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L65731)

  **Форма вызова [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L65731):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:891](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_26bdbde06744c159).

- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L65534)

  **Форма вызова [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L65534):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:883](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L883)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d8b78ada0ce5b661).

- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L65520)

  **Форма вызова [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L65520):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:884](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1b650f772050df3e).

- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L65683)

  **Форма вызова [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L65683):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:893](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_db2f8b5a4264cf92).

- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L65448)

  **Форма вызова [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L65448):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:871](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L871)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7334e23afc76799c).

- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L65659)

  **Форма вызова [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L65659):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:892](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fe3ca672e21d7856).

- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L65460)

  **Форма вызова [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L65460):**

  ```lm2
  image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:881](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_528a5e1b0c4c5d28).

- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L65695)

  **Форма вызова [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L65695):**

  ```lm2
  image\scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:898](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L898)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0876fd4ae0781d18).

- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L65428)

  **Форма вызова [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L65428):**

  ```lm2
  image\scene\cgltf\cgltf_component_size(input_component_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:880](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_02de531a783504ac).

- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L65599)

  эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

  **Форма вызова [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L65599):**

  ```lm2
  image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:886](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L886) · [cgltf.h:887](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_ec5d557425e57217).

- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L65892)

  **Форма вызова [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L65892):**

  ```lm2
  image\scene\cgltf\cgltf_decode_string(input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:861](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L861)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_4b7ac177013ac904).

- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L65901)

  **Форма вызова [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L65901):**

  ```lm2
  image\scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:862](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_50c98a9ff743973d).

- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L65864)

  **Форма вызова [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L65864):**

  ```lm2
  image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:873](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_171cc78049b42f77).

- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L65882)

  **Форма вызова [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L65882):**

  ```lm2
  image\scene\cgltf\cgltf_free(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:866](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L866)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3584c5cfd7558263).

- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L65635)

  **Форма вызова [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L65635):**

  ```lm2
  image\scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:894](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1e9d0f5097a81139).

- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L65707)

  **Форма вызова [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L65707):**

  ```lm2
  image\scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:899](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc6b95275a286c3b).

- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L65438)

  **Форма вызова [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L65438):**

  ```lm2
  image\scene\cgltf\cgltf_num_components(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:879](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e4d6da9bdb099c2).

- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L65570)

  **Форма вызова [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L65570):**

  ```lm2
  image\scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:896](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L896)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_11b85207d942ff09).

- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L65743)

  **Форма вызова [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L65743):**

  ```lm2
  image\scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:901](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6aae2e916ef147b3).

- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L65874)

  **Форма вызова [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L65874):**

  ```lm2
  image\scene\cgltf\cgltf_validate(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf.h:864](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fba943c21f20a301).

- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L65850)

  **Форма вызова [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L65850):**

  ```lm2
  image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf_write.h:43](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f19bd2a52afdf8d9).

- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L65820)

  **Форма вызова [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L65820):**

  ```lm2
  image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cgltf_write.h:42](https://github.com/jkuhlmann/cgltf/blob/360db1a95480fe102ae9c69b27c5d101167ff5ba/cgltf_write.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f9bda05ccc3cd4b0).

- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L66012)

  **Форма вызова [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L66012):**

  ```lm2
  image\scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fast_obj.h:177](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_9b483bfca972ec7c).

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Шаблон вызова: `image\scene\cgltf_num_components`

Чтение числа скалярных компонентов типа accessor vec3.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.cgltf_type: type
        return: c.cgltf_size
        run:
            return: image\scene\cgltf_num_components(type)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `type` | The admitted cgltf_type enum value cgltf_type_vec3, preserving its exact C enum ABI. |

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.
