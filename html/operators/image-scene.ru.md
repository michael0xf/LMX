# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image\scene`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70661) | Разбор и проверка glTF 2, операции доступа к данным. |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71566) | Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые обработчики. |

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

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L70724)

  **Форма вызова [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L70724):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  **Реализация в заголовке:** [cgltf.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2355) · [LMX adapter: image.lm2:70712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70712)

  Источник: [cgltf.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-875) · [LMX adapter: image.lm2:70712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70712)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1a7cf4ba615bf17a).

  <a id="reading-method-capi_1a7cf4ba615bf17a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L70707)

  **Форма вызова [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L70707):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  **Реализация в заголовке:** [cgltf.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2519) · [LMX adapter: image.lm2:70699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70699)

  Источник: [cgltf.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-877) · [LMX adapter: image.lm2:70699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70699)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_bfbd00176ce64d81).

  <a id="reading-method-capi_bfbd00176ce64d81"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L70741)

  **Форма вызова [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L70741):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  **Реализация в заголовке:** [cgltf.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2499) · [LMX adapter: image.lm2:70729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70729)

  Источник: [cgltf.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-876) · [LMX adapter: image.lm2:70729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70729)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_b0d34facfba52ca6).

  <a id="reading-method-capi_b0d34facfba52ca6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L71049)

  **Форма вызова [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L71049):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1320) · [LMX adapter: image.lm2:71037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71037)

  Источник: [cgltf.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-859) · [LMX adapter: image.lm2:71037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71037)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3ecfdbde1ed5c3ff).

  <a id="reading-method-capi_3ecfdbde1ed5c3ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L71113)

  **Форма вызова [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L71113):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  **Реализация в заголовке:** [cgltf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1478) · [LMX adapter: image.lm2:71102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71102)

  Источник: [cgltf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-854) · [LMX adapter: image.lm2:71102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71102)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d5ade72101be0f63).

  <a id="reading-method-capi_d5ade72101be0f63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L71097)

  **Форма вызова [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L71097):**

  ```lm2
  image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1111) · [LMX adapter: image.lm2:71085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71085)

  Источник: [cgltf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-843) · [LMX adapter: image.lm2:71085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71085)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_638011558c3e39a9).

  <a id="reading-method-capi_638011558c3e39a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-more_data_cgltf_transform"></a>
  **Прочитать преобразование узла glTF**

  Разберём сцену glTF с одним узлом, смещённым на 2, 3 и 4 по трём осям. Мировая матрица объединяет собственное преобразование узла с преобразованиями родителей.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_cgltf.lm2"

  CgltfTransform:
      return: int
      run:
          json :[]char "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}\0"
          CgltfNative\Options: options
          Standard\memset(@options, 0, sizeof(options))
          data :@image\scene\cgltf\cgltf_data 0
          matrix :[16]float
          Standard\assert(image\scene\cgltf_parse(@options, @json[0], Standard\strlen(@json[0]), @data) = CgltfNative\cgltf_result_success())
          Standard\assert(image\scene\cgltf_validate(data) = CgltfNative\cgltf_result_success() && data\nodes_count = 1)
          image\scene\cgltf_node_transform_world(@(data\nodes[0]), @matrix[0])
          Standard\assert(matrix[0] = 1 && matrix[5] = 1 && matrix[10] = 1 && matrix[15] = 1)
          Standard\assert(matrix[12] = 2 && matrix[13] = 3 && matrix[14] = 4)
          image\scene\cgltf_free(data)
          Standard\puts("world translation: 2, 3, 4")
          return: 0
  ```

  Проверим сцену и элементы матрицы: диагональ равна единице, смещение равно (2, 3, 4). Весь разобранный документ освобождается одним cgltf_free.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=ru&ref=main#line-1)

- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L71080)

  **Форма вызова [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L71080):**

  ```lm2
  image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1243) · [LMX adapter: image.lm2:71070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71070)

  Источник: [cgltf.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-849) · [LMX adapter: image.lm2:71070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71070)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e31ea90af83e755).

  <a id="reading-method-capi_0e31ea90af83e755"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L71575)

  **Форма вызова [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L71575):**

  ```lm2
  image\scene\fast_obj\fast_obj_read(input_path)
  ```

  <a id="worked-capi_41fe1c6e5be4d9fe"></a>
  **Пример на LMX · `fast_obj_read`**

  Сохраним адрес, возвращённый `fast_obj_read`, и проверим его перед обращением к данным.

  ```lm2
  address :@image\scene\fast_obj\fastObjMesh image\scene\fast_obj\fast_obj_read(path)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [fast_obj.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1411) · [LMX adapter: image.lm2:71570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71570)

  Источник: [fast_obj.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-175) · [LMX adapter: image.lm2:71570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71570)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_41fe1c6e5be4d9fe).

  <a id="reading-method-capi_41fe1c6e5be4d9fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-more_data_fast_obj_triangle"></a>
  **Прочитать треугольник Wavefront OBJ**

  Запишем маленький OBJ с тремя вершинами и одной гранью и прочитаем его fast_obj. Индексы вершин в этой модели начинаются с единицы; нулевой элемент зарезервирован.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  FastObjTriangle:
      return: int
      run:
          obj :[]char "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
          file :@Standard\File Standard\fopen("triangle.obj", "wb")
          Standard\assert(file != 0)
          Standard\assert(Standard\fwrite(@obj[0], 1, Standard\strlen(@obj[0]), file) = Standard\strlen(@obj[0]))
          Standard\assert(Standard\fclose(file) = 0)
          mesh :@image\scene\fast_obj\fastObjMesh image\scene\fast_obj_read("triangle.obj")
          Standard\assert(mesh != 0 && mesh\face_count = 1 && mesh\face_vertices[0] = 3)
          Standard\assert(mesh\indices[0]\p = 1 && mesh\indices[1]\p = 2 && mesh\indices[2]\p = 3)
          Standard\assert(mesh\positions[6] = 2 && mesh\positions[10] = 3)
          image\scene\fast_obj_destroy(mesh)
          Standard\assert(Standard\remove("triangle.obj") = 0)
          Standard\puts("triangle: 3 vertices, 1 face")
          return: 0
  ```

  Проверим число углов грани, индексы 1, 2, 3 и координаты вершин. После проверки удалим модель и временный файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.lm3&lang=ru&ref=main#line-1)

- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L71590)

  **Форма вызова [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L71590):**

  ```lm2
  image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  **Реализация в заголовке:** [fast_obj.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1423) · [LMX adapter: image.lm2:71580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71580)

  Источник: [fast_obj.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-176) · [LMX adapter: image.lm2:71580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71580)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_5849ffce6b154bdf).

  <a id="reading-method-capi_5849ffce6b154bdf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="example-capi_5849ffce6b154bdf"></a>
### Пример на LMX · `fast_obj_read_with_callbacks`

Передадим путь `unused.obj` и пустые указатели на таблицу функций чтения и их контекст. Такой вызов позволяет проверить поведение загрузчика без доступа к файлу.

```lm2
MissingFileHandlers:
    const: filename :@char
    const: handlers :@image\scene\fast_obj\fastObjCallbacks
    context :@
    return: @image\scene\fast_obj\fastObjMesh
    run:
        return: image\scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
```

Загрузчик возвращает пустой указатель ещё до открытия файла. Для чтения модели нужна таблица функций.

[`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_5849ffce6b154bdf) · [Исходные данные](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L72)

**Практические примеры**

- [Прочитать треугольник Wavefront OBJ](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#scenario-more_data_fast_obj_triangle)

<a id="purpose-nodes"></a>
## Узлы, геометрия и материалы

Узлы задают иерархию и преобразования, mesh — геометрию, material — её оформление. Индексы помогают найти положение объекта в документе, а accessor описывает способ чтения элементов буфера.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `data` | Документ glTF, содержащий искомый объект. |
| `node`, `object`, `animation` | Узел либо объект документа, положение которого запрашивается. |
| `out_matrix` | Массив из 16 чисел для локальной или мировой матрицы узла. |

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L70785)

  **Форма вызова [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L70785):**

  ```lm2
  image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2628) · [LMX adapter: image.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)

  Источник: [cgltf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-904) · [LMX adapter: image.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70777)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_9ca5b42c229447fc).

  <a id="reading-method-capi_9ca5b42c229447fc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L70826)

  **Форма вызова [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L70826):**

  ```lm2
  image\scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2616) · [LMX adapter: image.lm2:70817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70817)

  Источник: [cgltf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-902) · [LMX adapter: image.lm2:70817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70817)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f6fdee61f769c570).

  <a id="reading-method-capi_f6fdee61f769c570"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70798)

  **Форма вызова [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70798):**

  ```lm2
  image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2622) · [LMX adapter: image.lm2:70790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)

  Источник: [cgltf.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-903) · [LMX adapter: image.lm2:70790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70790)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_eb2e8ffe4929340e).

  <a id="reading-method-capi_eb2e8ffe4929340e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L70928)

  **Форма вызова [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L70928):**

  ```lm2
  image\scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2544) · [LMX adapter: image.lm2:70919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70919)

  Источник: [cgltf.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-890) · [LMX adapter: image.lm2:70919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70919)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7279770fd6922458).

  <a id="reading-method-capi_7279770fd6922458"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L70942)

  **Форма вызова [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L70942):**

  ```lm2
  image\scene\cgltf\cgltf_mesh_index(input_data input_object)
  ```

  <a id="worked-capi_6fd247c65a86bf2c"></a>
  **Пример на LMX · `cgltf_mesh_index`**

  Соберём входные данные для `cgltf_mesh_index` в одном описании метода.

  ```lm2
  ReadCgltfMeshIndex:
      const: data :@image\scene\cgltf\cgltf_data
      const: object :@image\scene\cgltf\cgltf_mesh
      return: image\scene\cgltf\cgltf_size
      run:
          return: image\scene\cgltf\cgltf_mesh_index(data object)
  ```

  При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cgltf.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2538) · [LMX adapter: image.lm2:70933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70933)

  Источник: [cgltf.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-889) · [LMX adapter: image.lm2:70933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70933)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6fd247c65a86bf2c).

  <a id="reading-method-capi_6fd247c65a86bf2c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L70956)

  **Форма вызова [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L70956):**

  ```lm2
  image\scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2604) · [LMX adapter: image.lm2:70947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70947)

  Источник: [cgltf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-900) · [LMX adapter: image.lm2:70947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70947)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6765d7f87c6fcb47).

  <a id="reading-method-capi_6765d7f87c6fcb47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L71024)

  **Форма вызова [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L71024):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  **Реализация в заголовке:** [cgltf.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2132) · [LMX adapter: image.lm2:71017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

  Источник: [cgltf.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-868) · [LMX adapter: image.lm2:71017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_943678db7a8db365).

  <a id="reading-method-capi_943678db7a8db365"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L71032)

  **Форма вызова [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L71032):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  **Реализация в заголовке:** [cgltf.h:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2177) · [LMX adapter: image.lm2:71017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

  Источник: [cgltf.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-869) · [LMX adapter: image.lm2:71017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71017)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc4a7701e044c46e).

  <a id="reading-method-capi_fc4a7701e044c46e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L70998)

  **Форма вызова [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L70998):**

  ```lm2
  image\scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2586) · [LMX adapter: image.lm2:70989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70989)

  Источник: [cgltf.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-897) · [LMX adapter: image.lm2:70989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70989)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_05c1d324e7c8a5c5).

  <a id="reading-method-capi_05c1d324e7c8a5c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L71012)

  **Форма вызова [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L71012):**

  ```lm2
  image\scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2574) · [LMX adapter: image.lm2:71003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71003)

  Источник: [cgltf.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-895) · [LMX adapter: image.lm2:71003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71003)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_5cabe6041b41d7de).

  <a id="reading-method-capi_5cabe6041b41d7de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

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

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L70812)

  **Форма вызова [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L70812):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2550) · [LMX adapter: image.lm2:70803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)

  Источник: [cgltf.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-891) · [LMX adapter: image.lm2:70803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70803)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_26bdbde06744c159).

  <a id="reading-method-capi_26bdbde06744c159"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L70772)

  **Форма вызова [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L70772):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  **Реализация в заголовке:** [cgltf.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2375) · [LMX adapter: image.lm2:70762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70762)

  Источник: [cgltf.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-883) · [LMX adapter: image.lm2:70762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70762)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d8b78ada0ce5b661).

  <a id="reading-method-capi_d8b78ada0ce5b661"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L70757)

  **Форма вызова [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L70757):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  **Реализация в заголовке:** [cgltf.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2634) · [LMX adapter: image.lm2:70746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70746)

  Источник: [cgltf.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-884) · [LMX adapter: image.lm2:70746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70746)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1b650f772050df3e).

  <a id="reading-method-capi_1b650f772050df3e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L70840)

  **Форма вызова [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L70840):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2562) · [LMX adapter: image.lm2:70831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70831)

  Источник: [cgltf.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-893) · [LMX adapter: image.lm2:70831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70831)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_db2f8b5a4264cf92).

  <a id="reading-method-capi_db2f8b5a4264cf92"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L71196)

  **Форма вызова [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L71196):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  **Реализация в заголовке:** [cgltf.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2330) · [LMX adapter: image.lm2:71190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71190)

  Источник: [cgltf.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-871) · [LMX adapter: image.lm2:71190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71190)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7334e23afc76799c).

  <a id="reading-method-capi_7334e23afc76799c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L70854)

  **Форма вызова [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L70854):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2556) · [LMX adapter: image.lm2:70845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70845)

  Источник: [cgltf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-892) · [LMX adapter: image.lm2:70845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70845)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fe3ca672e21d7856).

  <a id="reading-method-capi_fe3ca672e21d7856"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L70694)

  **Форма вызова [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L70694):**

  ```lm2
  image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  **Реализация в заголовке:** [cgltf.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6336) · [LMX adapter: image.lm2:70686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70686)

  Источник: [cgltf.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-881) · [LMX adapter: image.lm2:70686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70686)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_528a5e1b0c4c5d28).

  <a id="reading-method-capi_528a5e1b0c4c5d28"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L70868)

  **Форма вызова [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L70868):**

  ```lm2
  image\scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2592) · [LMX adapter: image.lm2:70859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70859)

  Источник: [cgltf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-898) · [LMX adapter: image.lm2:70859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70859)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0876fd4ae0781d18).

  <a id="reading-method-capi_0876fd4ae0781d18"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L70671)

  **Форма вызова [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L70671):**

  ```lm2
  image\scene\cgltf\cgltf_component_size(input_component_type)
  ```

  <a id="worked-capi_02de531a783504ac"></a>
  **Пример на LMX · `cgltf_component_size`**

  Соберём входные данные для `cgltf_component_size` в одном описании метода.

  ```lm2
  ReadCgltfComponentSize:
      component_type :image\scene\cgltf\cgltf_component_type
      return: image\scene\cgltf\cgltf_size
      run:
          return: image\scene\cgltf\cgltf_component_size(component_type)
  ```

  При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cgltf.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6318) · [LMX adapter: image.lm2:70665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70665)

  Источник: [cgltf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-880) · [LMX adapter: image.lm2:70665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70665)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_02de531a783504ac).

  <a id="reading-method-capi_02de531a783504ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L70886)

  эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

  **Форма вызова [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L70886):**

  ```lm2
  image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  **Реализация в заголовке:** [cgltf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1803) · [LMX adapter: image.lm2:70873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873)

  Источник: [cgltf.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-886) · [LMX adapter: image.lm2:70873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873) · [cgltf.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-887) · [LMX adapter: image.lm2:70873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70873)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_ec5d557425e57217).

  <a id="reading-method-capi_ec5d557425e57217"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L71176)

  **Форма вызова [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L71176):**

  ```lm2
  image\scene\cgltf\cgltf_decode_string(input_string)
  ```

  **Реализация в заголовке:** [cgltf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1376) · [LMX adapter: image.lm2:71171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71171)

  Источник: [cgltf.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-861) · [LMX adapter: image.lm2:71171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71171)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_4b7ac177013ac904).

  <a id="reading-method-capi_4b7ac177013ac904"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L71185)

  **Форма вызова [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L71185):**

  ```lm2
  image\scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  **Реализация в заголовке:** [cgltf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1447) · [LMX adapter: image.lm2:71180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71180)

  Источник: [cgltf.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-862) · [LMX adapter: image.lm2:71180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71180)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_50c98a9ff743973d).

  <a id="reading-method-capi_50c98a9ff743973d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L71146)

  **Форма вызова [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L71146):**

  ```lm2
  image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  **Реализация в заголовке:** [cgltf.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2343) · [LMX adapter: image.lm2:71136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71136)

  Источник: [cgltf.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-873) · [LMX adapter: image.lm2:71136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71136)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_171cc78049b42f77).

  <a id="reading-method-capi_171cc78049b42f77"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L71166)

  **Форма вызова [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L71166):**

  ```lm2
  image\scene\cgltf\cgltf_free(input_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1846) · [LMX adapter: image.lm2:71161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71161)

  Источник: [cgltf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-866) · [LMX adapter: image.lm2:71161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71161)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3584c5cfd7558263).

  <a id="reading-method-capi_3584c5cfd7558263"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L70900)

  **Форма вызова [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L70900):**

  ```lm2
  image\scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2568) · [LMX adapter: image.lm2:70891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70891)

  Источник: [cgltf.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-894) · [LMX adapter: image.lm2:70891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70891)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1e9d0f5097a81139).

  <a id="reading-method-capi_1e9d0f5097a81139"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L70914)

  **Форма вызова [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L70914):**

  ```lm2
  image\scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2598) · [LMX adapter: image.lm2:70905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70905)

  Источник: [cgltf.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-899) · [LMX adapter: image.lm2:70905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70905)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc6b95275a286c3b).

  <a id="reading-method-capi_fc6b95275a286c3b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L70681)

  **Форма вызова [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L70681):**

  ```lm2
  image\scene\cgltf\cgltf_num_components(input_type)
  ```

  **Реализация в заголовке:** [cgltf.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6296) · [LMX adapter: image.lm2:70676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70676)

  Источник: [cgltf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-879) · [LMX adapter: image.lm2:70676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70676)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e4d6da9bdb099c2).

  <a id="reading-method-capi_0e4d6da9bdb099c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70970)

  **Форма вызова [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L70970):**

  ```lm2
  image\scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2580) · [LMX adapter: image.lm2:70961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70961)

  Источник: [cgltf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-896) · [LMX adapter: image.lm2:70961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70961)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_11b85207d942ff09).

  <a id="reading-method-capi_11b85207d942ff09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L70984)

  **Форма вызова [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L70984):**

  ```lm2
  image\scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2610) · [LMX adapter: image.lm2:70975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)

  Источник: [cgltf.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-901) · [LMX adapter: image.lm2:70975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70975)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6aae2e916ef147b3).

  <a id="reading-method-capi_6aae2e916ef147b3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L71157)

  **Форма вызова [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L71157):**

  ```lm2
  image\scene\cgltf\cgltf_validate(input_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1592) · [LMX adapter: image.lm2:71151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71151)

  Источник: [cgltf.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-864) · [LMX adapter: image.lm2:71151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71151)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fba943c21f20a301).

  <a id="reading-method-capi_fba943c21f20a301"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L71131)

  **Форма вызова [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L71131):**

  ```lm2
  image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  **Реализация в заголовке:** [cgltf_write.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1334) · [LMX adapter: image.lm2:71118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71118)

  Источник: [cgltf_write.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-43) · [LMX adapter: image.lm2:71118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71118)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f19bd2a52afdf8d9).

  <a id="reading-method-capi_f19bd2a52afdf8d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L71065)

  **Форма вызова [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L71065):**

  ```lm2
  image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  **Реализация в заголовке:** [cgltf_write.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1245) · [LMX adapter: image.lm2:71054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71054)

  Источник: [cgltf_write.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-42) · [LMX adapter: image.lm2:71054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71054)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f9bda05ccc3cd4b0).

  <a id="reading-method-capi_f9bda05ccc3cd4b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L71599)

  **Форма вызова [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L71599):**

  ```lm2
  image\scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  **Реализация в заголовке:** [fast_obj.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1378) · [LMX adapter: image.lm2:71595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71595)

  Источник: [fast_obj.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-177) · [LMX adapter: image.lm2:71595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71595)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_9b483bfca972ec7c).

  <a id="reading-method-capi_9b483bfca972ec7c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Пример на LMX · `cgltf_num_components`

Треугольник задан тремя вершинами. Для каждой вершины в модели glTF выбран тип `cgltf_type_vec3`.

```lm2
TriangleCoordinates:
    vectorType :image\scene\cgltf\cgltf_type
    return: image\scene\cgltf\cgltf_size
    run:
        components :image\scene\cgltf\cgltf_size image\scene\cgltf\cgltf_num_components(vectorType)
        return: components * 3
```

Функция даёт 3 координаты на вершину. Для треугольника потребуется 9 чисел.

[`cgltf_num_components`](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e4d6da9bdb099c2) · [Исходные данные](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L59)

**Практические примеры**

- [Прочитать преобразование узла glTF](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#scenario-more_data_cgltf_transform)
