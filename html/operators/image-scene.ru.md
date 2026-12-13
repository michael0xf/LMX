# Графические сцены

Графические сцены — библиотеки cgltf и fast_obj.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\scene`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cgltf | [Справка](../../docs/core_catalog/bindings/documents_cgltf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L72533) | Разбор и проверка glTF 2, операции доступа к данным. |
| fast_obj | [Справка](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73496) | Загрузка сеток и материалов Wavefront OBJ через стандартные или пользовательские файловые обработчики. |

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

- [`image\scene\cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L72943)

  **Форма вызова [`cgltf_accessor_read_float`](../../docs/core_catalog/bindings/image.lm2#L72943):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_float(input_accessor input_index input_out input_element_size)
  ```

  **Реализация в заголовке:** [cgltf.h:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2355) · [Адаптер LMX: image.lm2:72931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72931)

  Источник: [cgltf.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:72931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72931)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1a7cf4ba615bf17a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:875 (cgltf: cgltf_accessor_read_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-875) · [Адаптер LMX: image.lm2:72931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72931)

- [`image\scene\cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L72926)

  **Форма вызова [`cgltf_accessor_read_index`](../../docs/core_catalog/bindings/image.lm2#L72926):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_index(input_accessor input_index)
  ```

  **Реализация в заголовке:** [cgltf.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2519) · [Адаптер LMX: image.lm2:72918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72918)

  Источник: [cgltf.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-877) · [Адаптер LMX: image.lm2:72918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72918)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_bfbd00176ce64d81).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:877 (cgltf: cgltf_accessor_read_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-877) · [Адаптер LMX: image.lm2:72918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72918)

- [`image\scene\cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L72960)

  **Форма вызова [`cgltf_accessor_read_uint`](../../docs/core_catalog/bindings/image.lm2#L72960):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_read_uint(input_accessor input_index input_out input_element_size)
  ```

  **Реализация в заголовке:** [cgltf.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2499) · [Адаптер LMX: image.lm2:72948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72948)

  Источник: [cgltf.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:72948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72948)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_b0d34facfba52ca6).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:876 (cgltf: cgltf_accessor_read_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-876) · [Адаптер LMX: image.lm2:72948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72948)

- [`image\scene\cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L73268)

  **Форма вызова [`cgltf_load_buffer_base64`](../../docs/core_catalog/bindings/image.lm2#L73268):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffer_base64(input_options input_size input_base64 input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1320) · [Адаптер LMX: image.lm2:73256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73256)

  Источник: [cgltf.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:73256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73256)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3ecfdbde1ed5c3ff).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:859 (cgltf: cgltf_load_buffer_base64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-859) · [Адаптер LMX: image.lm2:73256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73256)

- [`image\scene\cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L73332)

  **Форма вызова [`cgltf_load_buffers`](../../docs/core_catalog/bindings/image.lm2#L73332):**

  ```lm2
  image\scene\cgltf\cgltf_load_buffers(input_options input_data input_gltf_path)
  ```

  **Реализация в заголовке:** [cgltf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1478) · [Адаптер LMX: image.lm2:73321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73321)

  Источник: [cgltf.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:73321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73321)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d5ade72101be0f63).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:854 (cgltf: cgltf_load_buffers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-854) · [Адаптер LMX: image.lm2:73321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73321)

- [`image\scene\cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L73316)

  **Форма вызова [`cgltf_parse`](../../docs/core_catalog/bindings/image.lm2#L73316):**

  ```lm2
  image\scene\cgltf\cgltf_parse(input_options input_data input_size input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:73304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73304)

  Источник: [cgltf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:73304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73304)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_638011558c3e39a9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:843 (cgltf: cgltf_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-843) · [Адаптер LMX: image.lm2:73304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73304)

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
          []char: json := "{\"asset\":{\"version\":\"2.0\"},\"nodes\":[{\"translation\":[2,3,4]}],\"scenes\":[{\"nodes\":[0]}],\"scene\":0}\0"
          CgltfNative\Options: options
          Standard\memset(@options, 0, sizeof(options))
          @image\scene\cgltf\cgltf_data: data := 0
          [16]float: matrix
          Standard\assert(image\scene\cgltf_parse(@options, @json[0], Standard\strlen(@json[0]), @data) = CgltfNative\cgltf_result_success())
          Standard\assert(image\scene\cgltf_validate(data) = CgltfNative\cgltf_result_success() && data\nodes_count = 1)
          image\scene\cgltf_node_transform_world(@data\nodes[0], @matrix[0])
          Standard\assert(matrix[0] = 1 && matrix[5] = 1 && matrix[10] = 1 && matrix[15] = 1)
          Standard\assert(matrix[12] = 2 && matrix[13] = 3 && matrix[14] = 4)
          image\scene\cgltf_free(data)
          Standard\puts("world translation: 2, 3, 4")
          return: 0
  ```

  Проверим сцену и элементы матрицы: диагональ равна единице, смещение равно (2, 3, 4). Весь разобранный документ освобождается одним cgltf_free.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cgltf_transform.lm3&lang=ru&ref=main#line-1)

- [`image\scene\cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L73299)

  **Форма вызова [`cgltf_parse_file`](../../docs/core_catalog/bindings/image.lm2#L73299):**

  ```lm2
  image\scene\cgltf\cgltf_parse_file(input_options input_path input_out_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1243) · [Адаптер LMX: image.lm2:73289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73289)

  Источник: [cgltf.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-849) · [Адаптер LMX: image.lm2:73289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73289)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e31ea90af83e755).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:849 (cgltf: cgltf_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-849) · [Адаптер LMX: image.lm2:73289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73289)

- [`image\scene\fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L73504)

  **Форма вызова [`fast_obj_read`](../../docs/core_catalog/bindings/image.lm2#L73504):**

  ```lm2
  image\scene\fast_obj\fast_obj_read(input_path)
  ```

  <a id="worked-capi_41fe1c6e5be4d9fe"></a>
  **Пример на LMX · `fast_obj_read`**

  Сохраним адрес, возвращённый `fast_obj_read`, и проверим его перед обращением к данным.

  ```lm2
  @image\scene\fast_obj\fastObjMesh: address := image\scene\fast_obj\fast_obj_read(path)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [fast_obj.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1411) · [Адаптер LMX: image.lm2:73499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73499)

  Источник: [fast_obj.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:73499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73499)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_41fe1c6e5be4d9fe).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:175 (fast_obj: fast_obj_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:73499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73499)

  <a id="scenario-more_data_fast_obj_triangle"></a>
  **Прочитать треугольник Wavefront OBJ**

  Запишем маленький OBJ с тремя вершинами и одной гранью и прочитаем его fast_obj. Индексы вершин в этой модели начинаются с единицы; нулевой элемент зарезервирован.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  FastObjTriangle:
      return: int
      run:
          []char: obj := "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
          @Standard\File: file := Standard\fopen("triangle.obj", "wb")
          Standard\assert(file != 0)
          Standard\assert(Standard\fwrite(@obj[0], 1, Standard\strlen(@obj[0]), file) = Standard\strlen(@obj[0]))
          Standard\assert(Standard\fclose(file) = 0)
          @image\scene\fast_obj\fastObjMesh: mesh := image\scene\fast_obj_read("triangle.obj")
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

- [`image\scene\fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L73543)

  **Форма вызова [`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/image.lm2#L73543):**

  ```lm2
  image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
  ```

  **Реализация в заголовке:** [fast_obj.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1423) · [Адаптер LMX: image.lm2:73533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73533)

  Источник: [fast_obj.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:73533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73533)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_5849ffce6b154bdf).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:176 (fast_obj: fast_obj_read_with_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:73533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73533)

<a id="example-capi_5849ffce6b154bdf"></a>
### Пример на LMX · `fast_obj_read_with_callbacks`

Передадим путь `unused.obj` и пустые указатели на таблицу функций чтения и их контекст. Такой вызов позволяет проверить поведение загрузчика без доступа к файлу.

```lm2
MissingFileHandlers:
    const: @char: filename
    const: @image\scene\fast_obj\fastObjCallbacks: handlers
    @: context
    return: @image\scene\fast_obj\fastObjMesh
    run:
        return: image\scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
```

Загрузчик возвращает пустой указатель ещё до открытия файла. Для чтения модели нужна таблица функций.

[`fast_obj_read_with_callbacks`](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_5849ffce6b154bdf) · [Исходные данные](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/documents_fast_obj.help.lm2#L81)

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

- [`image\scene\cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L73004)

  **Форма вызова [`cgltf_animation_channel_index`](../../docs/core_catalog/bindings/image.lm2#L73004):**

  ```lm2
  image\scene\cgltf\cgltf_animation_channel_index(input_animation input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2628) · [Адаптер LMX: image.lm2:72996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72996)

  Источник: [cgltf.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:72996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72996)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_9ca5b42c229447fc).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:904 (cgltf: cgltf_animation_channel_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-904) · [Адаптер LMX: image.lm2:72996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72996)

- [`image\scene\cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L73045)

  **Форма вызова [`cgltf_animation_index`](../../docs/core_catalog/bindings/image.lm2#L73045):**

  ```lm2
  image\scene\cgltf\cgltf_animation_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2616) · [Адаптер LMX: image.lm2:73036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73036)

  Источник: [cgltf.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:73036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73036)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f6fdee61f769c570).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:902 (cgltf: cgltf_animation_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-902) · [Адаптер LMX: image.lm2:73036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73036)

- [`image\scene\cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73017)

  **Форма вызова [`cgltf_animation_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73017):**

  ```lm2
  image\scene\cgltf\cgltf_animation_sampler_index(input_animation input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2622) · [Адаптер LMX: image.lm2:73009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73009)

  Источник: [cgltf.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:73009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73009)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_eb2e8ffe4929340e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:903 (cgltf: cgltf_animation_sampler_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-903) · [Адаптер LMX: image.lm2:73009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73009)

- [`image\scene\cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L73147)

  **Форма вызова [`cgltf_material_index`](../../docs/core_catalog/bindings/image.lm2#L73147):**

  ```lm2
  image\scene\cgltf\cgltf_material_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2544) · [Адаптер LMX: image.lm2:73138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73138)

  Источник: [cgltf.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:73138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73138)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7279770fd6922458).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:890 (cgltf: cgltf_material_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-890) · [Адаптер LMX: image.lm2:73138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73138)

- [`image\scene\cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L73161)

  **Форма вызова [`cgltf_mesh_index`](../../docs/core_catalog/bindings/image.lm2#L73161):**

  ```lm2
  image\scene\cgltf\cgltf_mesh_index(input_data input_object)
  ```

  <a id="worked-capi_6fd247c65a86bf2c"></a>
  **Пример на LMX · `cgltf_mesh_index`**

  Соберём входные данные для `cgltf_mesh_index` в одном описании метода.

  ```lm2
  ReadCgltfMeshIndex:
      const: @image\scene\cgltf\cgltf_data: data
      const: @image\scene\cgltf\cgltf_mesh: object
      return: image\scene\cgltf\cgltf_size
      run:
          return: image\scene\cgltf\cgltf_mesh_index(data object)
  ```

  При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cgltf.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2538) · [Адаптер LMX: image.lm2:73152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73152)

  Источник: [cgltf.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:73152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73152)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6fd247c65a86bf2c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:889 (cgltf: cgltf_mesh_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-889) · [Адаптер LMX: image.lm2:73152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73152)

- [`image\scene\cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L73175)

  **Форма вызова [`cgltf_node_index`](../../docs/core_catalog/bindings/image.lm2#L73175):**

  ```lm2
  image\scene\cgltf\cgltf_node_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2604) · [Адаптер LMX: image.lm2:73166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73166)

  Источник: [cgltf.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:73166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73166)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6765d7f87c6fcb47).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:900 (cgltf: cgltf_node_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-900) · [Адаптер LMX: image.lm2:73166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73166)

- [`image\scene\cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L73243)

  **Форма вызова [`cgltf_node_transform_local`](../../docs/core_catalog/bindings/image.lm2#L73243):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_local(input_node input_out_matrix)
  ```

  **Реализация в заголовке:** [cgltf.h:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2132) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

  Источник: [cgltf.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_943678db7a8db365).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:868 (cgltf: cgltf_node_transform_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-868) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

- [`image\scene\cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L73251)

  **Форма вызова [`cgltf_node_transform_world`](../../docs/core_catalog/bindings/image.lm2#L73251):**

  ```lm2
  image\scene\cgltf\cgltf_node_transform_world(input_node input_out_matrix)
  ```

  **Реализация в заголовке:** [cgltf.h:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2177) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

  Источник: [cgltf.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc4a7701e044c46e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:869 (cgltf: cgltf_node_transform_world)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-869) · [Адаптер LMX: image.lm2:73236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73236)

- [`image\scene\cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L73217)

  **Форма вызова [`cgltf_skin_index`](../../docs/core_catalog/bindings/image.lm2#L73217):**

  ```lm2
  image\scene\cgltf\cgltf_skin_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2586) · [Адаптер LMX: image.lm2:73208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73208)

  Источник: [cgltf.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:73208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73208)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_05c1d324e7c8a5c5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:897 (cgltf: cgltf_skin_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-897) · [Адаптер LMX: image.lm2:73208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73208)

- [`image\scene\cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L73231)

  **Форма вызова [`cgltf_texture_index`](../../docs/core_catalog/bindings/image.lm2#L73231):**

  ```lm2
  image\scene\cgltf\cgltf_texture_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2574) · [Адаптер LMX: image.lm2:73222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73222)

  Источник: [cgltf.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:73222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73222)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_5cabe6041b41d7de).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:895 (cgltf: cgltf_texture_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:73222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73222)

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

- [`image\scene\cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L73031)

  **Форма вызова [`cgltf_accessor_index`](../../docs/core_catalog/bindings/image.lm2#L73031):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2550) · [Адаптер LMX: image.lm2:73022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73022)

  Источник: [cgltf.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:73022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73022)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_26bdbde06744c159).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:891 (cgltf: cgltf_accessor_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-891) · [Адаптер LMX: image.lm2:73022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73022)

- [`image\scene\cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L72991)

  **Форма вызова [`cgltf_accessor_unpack_floats`](../../docs/core_catalog/bindings/image.lm2#L72991):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_floats(input_accessor input_out input_float_count)
  ```

  **Реализация в заголовке:** [cgltf.h:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2375) · [Адаптер LMX: image.lm2:72981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72981)

  Источник: [cgltf.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:72981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72981)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_d8b78ada0ce5b661).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:883 (cgltf: cgltf_accessor_unpack_floats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-883) · [Адаптер LMX: image.lm2:72981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72981)

- [`image\scene\cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L72976)

  **Форма вызова [`cgltf_accessor_unpack_indices`](../../docs/core_catalog/bindings/image.lm2#L72976):**

  ```lm2
  image\scene\cgltf\cgltf_accessor_unpack_indices(input_accessor input_out input_out_component_size input_index_count)
  ```

  **Реализация в заголовке:** [cgltf.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2634) · [Адаптер LMX: image.lm2:72965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72965)

  Источник: [cgltf.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:72965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72965)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1b650f772050df3e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:884 (cgltf: cgltf_accessor_unpack_indices)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-884) · [Адаптер LMX: image.lm2:72965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72965)

- [`image\scene\cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L73059)

  **Форма вызова [`cgltf_buffer_index`](../../docs/core_catalog/bindings/image.lm2#L73059):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2562) · [Адаптер LMX: image.lm2:73050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73050)

  Источник: [cgltf.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:73050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73050)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_db2f8b5a4264cf92).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:893 (cgltf: cgltf_buffer_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-893) · [Адаптер LMX: image.lm2:73050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73050)

- [`image\scene\cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L73415)

  **Форма вызова [`cgltf_buffer_view_data`](../../docs/core_catalog/bindings/image.lm2#L73415):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_data(input_view)
  ```

  **Реализация в заголовке:** [cgltf.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2330) · [Адаптер LMX: image.lm2:73409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73409)

  Источник: [cgltf.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-871) · [Адаптер LMX: image.lm2:73409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73409)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_7334e23afc76799c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:871 (cgltf: cgltf_buffer_view_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-871) · [Адаптер LMX: image.lm2:73409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73409)

- [`image\scene\cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L73073)

  **Форма вызова [`cgltf_buffer_view_index`](../../docs/core_catalog/bindings/image.lm2#L73073):**

  ```lm2
  image\scene\cgltf\cgltf_buffer_view_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2556) · [Адаптер LMX: image.lm2:73064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73064)

  Источник: [cgltf.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:73064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73064)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fe3ca672e21d7856).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:892 (cgltf: cgltf_buffer_view_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-892) · [Адаптер LMX: image.lm2:73064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73064)

- [`image\scene\cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L72913)

  **Форма вызова [`cgltf_calc_size`](../../docs/core_catalog/bindings/image.lm2#L72913):**

  ```lm2
  image\scene\cgltf\cgltf_calc_size(input_type input_component_type)
  ```

  **Реализация в заголовке:** [cgltf.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6336) · [Адаптер LMX: image.lm2:72905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72905)

  Источник: [cgltf.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:72905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72905)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_528a5e1b0c4c5d28).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:881 (cgltf: cgltf_calc_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-881) · [Адаптер LMX: image.lm2:72905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72905)

- [`image\scene\cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L73087)

  **Форма вызова [`cgltf_camera_index`](../../docs/core_catalog/bindings/image.lm2#L73087):**

  ```lm2
  image\scene\cgltf\cgltf_camera_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2592) · [Адаптер LMX: image.lm2:73078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73078)

  Источник: [cgltf.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:73078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73078)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0876fd4ae0781d18).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:898 (cgltf: cgltf_camera_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-898) · [Адаптер LMX: image.lm2:73078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73078)

- [`image\scene\cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L72662)

  **Форма вызова [`cgltf_component_size`](../../docs/core_catalog/bindings/image.lm2#L72662):**

  ```lm2
  image\scene\cgltf\cgltf_component_size(input_component_type)
  ```

  <a id="worked-capi_02de531a783504ac"></a>
  **Пример на LMX · `cgltf_component_size`**

  Соберём входные данные для `cgltf_component_size` в одном описании метода.

  ```lm2
  ReadCgltfComponentSize:
      image\scene\cgltf\cgltf_component_type: component_type
      return: image\scene\cgltf\cgltf_size
      run:
          return: image\scene\cgltf\cgltf_component_size(component_type)
  ```

  При вызове `run` получим значение типа `cgltf_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cgltf.h:6318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6318) · [Адаптер LMX: image.lm2:72656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72656)

  Источник: [cgltf.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:72656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72656)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_02de531a783504ac).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:880 (cgltf: cgltf_component_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-880) · [Адаптер LMX: image.lm2:72656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72656)

- [`image\scene\cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L73105)

  эта function устарела и будет удалена в будущем; вместо этого используйте cgltf_extras::data

  **Форма вызова [`cgltf_copy_extras_json`](../../docs/core_catalog/bindings/image.lm2#L73105):**

  ```lm2
  image\scene\cgltf\cgltf_copy_extras_json(input_data input_extras input_dest input_dest_size)
  ```

  **Реализация в заголовке:** [cgltf.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1803) · [Адаптер LMX: image.lm2:73092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73092)

  Источник: [cgltf.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-886) · [Адаптер LMX: image.lm2:73092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73092) · [cgltf.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:73092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73092)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_ec5d557425e57217).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:887 (cgltf: cgltf_copy_extras_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-887) · [Адаптер LMX: image.lm2:73092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73092)

- [`image\scene\cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L73395)

  **Форма вызова [`cgltf_decode_string`](../../docs/core_catalog/bindings/image.lm2#L73395):**

  ```lm2
  image\scene\cgltf\cgltf_decode_string(input_string)
  ```

  **Реализация в заголовке:** [cgltf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1376) · [Адаптер LMX: image.lm2:73390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73390)

  Источник: [cgltf.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:73390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73390)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_4b7ac177013ac904).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:861 (cgltf: cgltf_decode_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-861) · [Адаптер LMX: image.lm2:73390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73390)

- [`image\scene\cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L73404)

  **Форма вызова [`cgltf_decode_uri`](../../docs/core_catalog/bindings/image.lm2#L73404):**

  ```lm2
  image\scene\cgltf\cgltf_decode_uri(input_uri)
  ```

  **Реализация в заголовке:** [cgltf.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1447) · [Адаптер LMX: image.lm2:73399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73399)

  Источник: [cgltf.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:73399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73399)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_50c98a9ff743973d).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:862 (cgltf: cgltf_decode_uri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-862) · [Адаптер LMX: image.lm2:73399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73399)

- [`image\scene\cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L73365)

  **Форма вызова [`cgltf_find_accessor`](../../docs/core_catalog/bindings/image.lm2#L73365):**

  ```lm2
  image\scene\cgltf\cgltf_find_accessor(input_prim input_type input_index)
  ```

  **Реализация в заголовке:** [cgltf.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2343) · [Адаптер LMX: image.lm2:73355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73355)

  Источник: [cgltf.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:73355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73355)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_171cc78049b42f77).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:873 (cgltf: cgltf_find_accessor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-873) · [Адаптер LMX: image.lm2:73355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73355)

- [`image\scene\cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L73385)

  **Форма вызова [`cgltf_free`](../../docs/core_catalog/bindings/image.lm2#L73385):**

  ```lm2
  image\scene\cgltf\cgltf_free(input_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1846) · [Адаптер LMX: image.lm2:73380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73380)

  Источник: [cgltf.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:73380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73380)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_3584c5cfd7558263).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:866 (cgltf: cgltf_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:73380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73380)

- [`image\scene\cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L73119)

  **Форма вызова [`cgltf_image_index`](../../docs/core_catalog/bindings/image.lm2#L73119):**

  ```lm2
  image\scene\cgltf\cgltf_image_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2568) · [Адаптер LMX: image.lm2:73110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73110)

  Источник: [cgltf.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:73110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73110)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_1e9d0f5097a81139).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:894 (cgltf: cgltf_image_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-894) · [Адаптер LMX: image.lm2:73110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73110)

- [`image\scene\cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L73133)

  **Форма вызова [`cgltf_light_index`](../../docs/core_catalog/bindings/image.lm2#L73133):**

  ```lm2
  image\scene\cgltf\cgltf_light_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2598) · [Адаптер LMX: image.lm2:73124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73124)

  Источник: [cgltf.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:73124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73124)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fc6b95275a286c3b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:899 (cgltf: cgltf_light_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-899) · [Адаптер LMX: image.lm2:73124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73124)

- [`image\scene\cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L72888)

  **Форма вызова [`cgltf_num_components`](../../docs/core_catalog/bindings/image.lm2#L72888):**

  ```lm2
  image\scene\cgltf\cgltf_num_components(input_type)
  ```

  **Реализация в заголовке:** [cgltf.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-6296) · [Адаптер LMX: image.lm2:72883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72883)

  Источник: [cgltf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:72883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72883)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e4d6da9bdb099c2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:879 (cgltf: cgltf_num_components)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-879) · [Адаптер LMX: image.lm2:72883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72883)

- [`image\scene\cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73189)

  **Форма вызова [`cgltf_sampler_index`](../../docs/core_catalog/bindings/image.lm2#L73189):**

  ```lm2
  image\scene\cgltf\cgltf_sampler_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2580) · [Адаптер LMX: image.lm2:73180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73180)

  Источник: [cgltf.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:73180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73180)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_11b85207d942ff09).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:896 (cgltf: cgltf_sampler_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:73180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73180)

- [`image\scene\cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L73203)

  **Форма вызова [`cgltf_scene_index`](../../docs/core_catalog/bindings/image.lm2#L73203):**

  ```lm2
  image\scene\cgltf\cgltf_scene_index(input_data input_object)
  ```

  **Реализация в заголовке:** [cgltf.h:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-2610) · [Адаптер LMX: image.lm2:73194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73194)

  Источник: [cgltf.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:73194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73194)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_6aae2e916ef147b3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:901 (cgltf: cgltf_scene_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-901) · [Адаптер LMX: image.lm2:73194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73194)

- [`image\scene\cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L73376)

  **Форма вызова [`cgltf_validate`](../../docs/core_catalog/bindings/image.lm2#L73376):**

  ```lm2
  image\scene\cgltf\cgltf_validate(input_data)
  ```

  **Реализация в заголовке:** [cgltf.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-1592) · [Адаптер LMX: image.lm2:73370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73370)

  Источник: [cgltf.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:73370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73370)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_fba943c21f20a301).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf.h:864 (cgltf: cgltf_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf.h&lang=ru#line-864) · [Адаптер LMX: image.lm2:73370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73370)

- [`image\scene\cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L73350)

  **Форма вызова [`cgltf_write`](../../docs/core_catalog/bindings/image.lm2#L73350):**

  ```lm2
  image\scene\cgltf\cgltf_write(input_options input_buffer input_size input_data)
  ```

  **Реализация в заголовке:** [cgltf_write.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1334) · [Адаптер LMX: image.lm2:73337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73337)

  Источник: [cgltf_write.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:73337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73337)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f19bd2a52afdf8d9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf_write.h:43 (cgltf: cgltf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:73337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73337)

- [`image\scene\cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L73284)

  **Форма вызова [`cgltf_write_file`](../../docs/core_catalog/bindings/image.lm2#L73284):**

  ```lm2
  image\scene\cgltf\cgltf_write_file(input_options input_path input_data)
  ```

  **Реализация в заголовке:** [cgltf_write.h:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-1245) · [Адаптер LMX: image.lm2:73273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73273)

  Источник: [cgltf_write.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:73273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73273)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_f9bda05ccc3cd4b0).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: GlTF (англ.)](https://en.wikipedia.org/wiki/GlTF) · [Википедия: Трёхмерная графика](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D1%91%D1%85%D0%BC%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: cgltf_write.h:42 (cgltf: cgltf_write_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcgltf%2Fcgltf_write.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:73273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73273)

- [`image\scene\fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L73552)

  **Форма вызова [`fast_obj_destroy`](../../docs/core_catalog/bindings/image.lm2#L73552):**

  ```lm2
  image\scene\fast_obj\fast_obj_destroy(input_mesh)
  ```

  **Реализация в заголовке:** [fast_obj.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-1378) · [Адаптер LMX: image.lm2:73548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73548)

  Источник: [fast_obj.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:73548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73548)

  [Полная справка](../../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#method-capi_9b483bfca972ec7c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Obj](https://ru.wikipedia.org/wiki/Obj) · [Исходник C: fast_obj.h:177 (fast_obj: fast_obj_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:73548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73548)

<a id="example-capi_0e4d6da9bdb099c2"></a>
### Пример на LMX · `cgltf_num_components`

Треугольник задан тремя вершинами. Для каждой вершины в модели glTF выбран тип `cgltf_type_vec3`.

```lm2
TriangleCoordinates:
    image\scene\cgltf\cgltf_type: vectorType
    return: image\scene\cgltf\cgltf_size
    run:
        image\scene\cgltf\cgltf_size: components := image\scene\cgltf\cgltf_num_components(vectorType)
        return: components * 3
```

Функция даёт 3 координаты на вершину. Для треугольника потребуется 9 чисел.

[`cgltf_num_components`](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#method-capi_0e4d6da9bdb099c2) · [Исходные данные](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/documents_cgltf.help.lm2#L66)

**Практические примеры**

- [Прочитать преобразование узла glTF](../../docs/core_catalog/bindings/help/documents_cgltf.ru.md#scenario-more_data_cgltf_transform)
