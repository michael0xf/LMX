# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67077) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71151) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L72601) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

<a id="purpose-metadata"></a>
## Метаданные и части файла

Метаданные описывают изображение и его представление: текст, цветовой профиль, прозрачность и служебные части PNG. Операции с chunk читают или создают отдельную часть файла; декодирование пикселей выполняется отдельно.

Например, подпись PNG хранится в текстовой части, отдельно от пикселей. Найдите или создайте нужную текстовую запись, затем сохраните изображение с обновлёнными метаданными.

<a id="family-metadata-chunks"></a>
### Части PNG и контроль целостности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `chunk`, `chunks`, `n_chunks`, `type`, `length`, `chunk_size`, `data`, `cache_size`, `out`, `outsize`, `in`, `insize`, `pos`, `end` | Тип и содержимое PNG-частей, их количество, размер и границы в буфере. CRC вычисляется по данным выбранной части. |

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71270)

  0: это один из критических type блоков, 1: это вспомогательный блок (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71270):**

  ```lm2
  image\lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2755)

  Источник: [lodepng.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1057) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264) · [lodepng.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_20d0bd0545563b5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1058 (lodepng: lodepng_chunk_ancillary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L71625)

  Добавляет фрагмент к данным на выходе. Данный чанк уже должен иметь заголовок чанка. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L71625):**

  ```lm2
  image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2842)

  Источник: [lodepng.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:71614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71614) · [lodepng.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:71614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71614)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_95c30cd6def3ade7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1099 (lodepng: lodepng_chunk_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [Адаптер LMX: image.lm2:71614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71614)

- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71292)

  возвращает 0, если crc правильный, 1, если он неправильный (0 для OK, как обычно!)

  **Форма вызова [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71292):**

  ```lm2
  image\lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2781)

  Источник: [lodepng.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1070) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286) · [lodepng.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_857fc7f65c859625).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1071 (lodepng: lodepng_chunk_check_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286)

- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L71786)

  Добавляет новый фрагмент в out. Добавляемый фрагмент задается путем отдельного указания его длины, type и данных. type представляет собой буквенную string 4. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L71786):**

  ```lm2
  image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2905)

  Источник: [lodepng.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1101) · [Адаптер LMX: image.lm2:71770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71770) · [lodepng.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:71770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71770)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4e58c8b740030ae3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1107 (lodepng: lodepng_chunk_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [Адаптер LMX: image.lm2:71770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71770)

- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72188)

  получить pointer на данные фрагмента, где входные данные указывают на заголовок фрагмента

  **Форма вызова [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72188):**

  ```lm2
  image\lodepng\lodepng_chunk_data(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2773)

  Источник: [lodepng.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1066) · [Адаптер LMX: image.lm2:72182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72182) · [lodepng.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:72182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72182)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_19309b1e0b661c57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1067 (lodepng: lodepng_chunk_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:72182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72182)

- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71249)

  **Форма вызова [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71249):**

  ```lm2
  image\lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2777)

  Источник: [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:71244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71244) · [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:71244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71244)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3a4f49f323c571e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1068 (lodepng: lodepng_chunk_data_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [Адаптер LMX: image.lm2:71244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71244)

- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L71951)

  Находит первый чанк заданного type в диапазоне [chunk, end) или возвращает NULL, если не найден.

  **Форма вызова [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L71951):**

  ```lm2
  image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2826)

  Источник: [lodepng.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1090) · [Адаптер LMX: image.lm2:71941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71941) · [lodepng.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:71941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71941)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_856195355132512f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1091 (lodepng: lodepng_chunk_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [Адаптер LMX: image.lm2:71941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71941)

- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L71399)

  **Форма вызова [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L71399):**

  ```lm2
  image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2834)

  Источник: [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:71390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71390) · [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:71390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71390)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_837546cb5e998ca2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1092 (lodepng: lodepng_chunk_find_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [Адаптер LMX: image.lm2:71390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71390)

- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72212)

  генерирует правильный CRC из данных и помещает его в последние byte 4 чанка

  **Форма вызова [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72212):**

  ```lm2
  image\lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2790)

  Источник: [lodepng.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1073) · [Адаптер LMX: image.lm2:72207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72207) · [lodepng.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [Адаптер LMX: image.lm2:72207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72207)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_b62d3d83e03e107f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1074 (lodepng: lodepng_chunk_generate_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [Адаптер LMX: image.lm2:72207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72207)

- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71299)

  Получает длину данных фрагмента. Общая длина чанка на 12 byte больше. Для чтения должно быть не менее 4 byte. Если значение результата слишком велико, возможно, это поврежденные данные.

  **Форма вызова [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71299):**

  ```lm2
  image\lodepng\lodepng_chunk_length(input_chunk)
  ```

  <a id="worked-capi_e2c04f972e478c6c"></a>
  **Пример на LMX · `lodepng_chunk_length`**

  Сравним результат `lodepng_chunk_length` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := image\lodepng\lodepng_chunk_length(chunk)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2728)

  Источник: [lodepng.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1044) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286) · [lodepng.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e2c04f972e478c6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1049 (lodepng: lodepng_chunk_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [Адаптер LMX: image.lm2:71286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71286)

- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72203)

  Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG.

  **Форма вызова [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72203):**

  ```lm2
  image\lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG. Ввод должен находиться в начале фрагмента (результат предыдущего вызова lodepng_chunk_next или 8-го byte файла PNG, в котором всегда есть первый фрагмент) или, альтернативно, может указывать на первый byte файла PNG (который является не фрагментом, а магическим заголовком, function затем пропустит его и вернет первый реальный фрагмент). Выводит pointer на начало следующего фрагмента или на конец файла или за его пределами, если после этого фрагмента больше нет или, возможно, если фрагмент поврежден. Запустите этот процесс с 8-го byte файла PNG. В неповрежденном файле PNG последний фрагмент должен иметь имя "IEND".

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2796)

  Источник: [lodepng.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1076) · [Адаптер LMX: image.lm2:72192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72192) · [lodepng.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:72192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72192)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_96866e22aa5c2733).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1087 (lodepng: lodepng_chunk_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [Адаптер LMX: image.lm2:72192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72192)

- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71260)

  **Форма вызова [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71260):**

  ```lm2
  image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2811)

  Источник: [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:71253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71253) · [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:71253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71253)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e0aa9647e31e651e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1088 (lodepng: lodepng_chunk_next_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:71253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71253)

- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71276)

  0: общедоступный, 1: частный (см. стандарт PNG)

  **Форма вызова [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71276):**

  ```lm2
  image\lodepng\lodepng_chunk_private(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2759)

  Источник: [lodepng.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1060) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264) · [lodepng.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_76cbdbdd9beda4de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1061 (lodepng: lodepng_chunk_private)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71282)

  0: копировать чанк небезопасно, 1: копировать чанк безопасно (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71282):**

  ```lm2
  image\lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2769)

  Источник: [lodepng.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1063) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264) · [lodepng.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_2ea9e4e2560964af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1064 (lodepng: lodepng_chunk_safetocopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [Адаптер LMX: image.lm2:71264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71264)

- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L71324)

  помещает type byte 4 в string, завершающуюся нулем

  **Форма вызова [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L71324):**

  ```lm2
  image\lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2732)

  Источник: [lodepng.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1051) · [Адаптер LMX: image.lm2:71317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71317) · [lodepng.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:71317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71317)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_c2c4ffb24c61c247).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1052 (lodepng: lodepng_chunk_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [Адаптер LMX: image.lm2:71317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71317)

- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L71385)

  проверьте, является ли type заданным type

  **Форма вызова [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L71385):**

  ```lm2
  image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2738)

  Источник: [lodepng.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1054) · [Адаптер LMX: image.lm2:71377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71377) · [lodepng.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:71377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71377)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ebfc725fa75d230c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1055 (lodepng: lodepng_chunk_type_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [Адаптер LMX: image.lm2:71377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71377)

- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L71592)

  Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

  **Форма вызова [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L71592):**

  ```lm2
  image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

  Поддерживает большинство фрагментов метаданных из стандарта PNG (gAMA, bKGD, tEXt, ...).  игнорирует неподдерживаемые, неизвестные, неметаданные или фрагменты IHDR (без ошибок). Требования: &in[pos] должен указывать на начало фрагмента, сначала необходимо использовать обычный lodepng_inspect, поскольку format большинства других фрагментов зависит от IHDR, и если есть чанк PLTE, его необходимо проверить перед tRNS или bKGD.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5252)

  Источник: [lodepng.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-998) · [Адаптер LMX: image.lm2:71578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71578) · [lodepng.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:71578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_948828f91e37bfec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1010 (lodepng: lodepng_inspect_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [Адаптер LMX: image.lm2:71578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71578)

- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67325)

  **Форма вызова [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67325):**

  ```lm2
  image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **Реализация C:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5171)

  Источник: [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316) · [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_320bdd9d66326134).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:456 (libspng: spng_get_chunk_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:67316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316)

- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L67660)

  **Форма вызова [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L67660):**

  ```lm2
  image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **Реализация C:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5565)

  Источник: [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651) · [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d605b95fb618cd95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:500 (libspng: spng_get_unknown_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:67651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67651)

- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67727)

  **Фрагмент исходного примера:**

  ```c
  spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

  /* Set memory usage limits for storing standard and unknown chunks,
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67727):**

  ```lm2
  image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **Реализация C:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5160)

  Источник: [spng.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:67718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67718) · [example.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c5cdda4b1ce8edfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:455 (libspng: spng_set_chunk_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:67718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67718)

- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L67674)

  **Форма вызова [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L67674):**

  ```lm2
  image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **Реализация C:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5972)

  Источник: [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665) · [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b1772870dbe4b966).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:523 (libspng: spng_set_unknown_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:67665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67665)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L71515)

  отодвинуть тексты 4 чанка 1 сразу

  **Форма вызова [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L71515):**

  ```lm2
  image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3293)

  Источник: [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:71501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71501) · [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:71501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71501)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_26d5e7736706b048).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:783 (lodepng: lodepng_add_itext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [Адаптер LMX: image.lm2:71501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71501)

- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L71496)

  отодвинуть оба текста одновременно

  **Форма вызова [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L71496):**

  ```lm2
  image\lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3215)

  Источник: [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:71486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71486) · [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:71486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71486)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8bb31ea405765036).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:780 (lodepng: lodepng_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [Адаптер LMX: image.lm2:71486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71486)

- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72091)

  используйте это, чтобы снова очистить itexts после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72091):**

  ```lm2
  image\lodepng\lodepng_clear_itext(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3263)

  Источник: [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_750251b9d3ca687d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:785 (lodepng: lodepng_clear_itext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72097)

  используйте это, чтобы снова очистить тексты после их заполнения

  **Форма вызова [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72097):**

  ```lm2
  image\lodepng\lodepng_clear_text(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3219)

  Источник: [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a4bb3a5e32ae5d04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:781 (lodepng: lodepng_clear_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72223)

  Возвращает английское описание числового error code.

  **Фрагмент исходного примера:**

  ```c
    unsigned error;
    unsigned char* image = 0;
    unsigned width, height;

    error = lodepng_decode32_file(&image, &width, &height, filename);
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    /*use image here*/

    free(image);
  }

  /*
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72223):**

  ```lm2
  image\lodepng\lodepng_error_text(input_code)
  ```

  <a id="worked-capi_239ae9440e2ecd14"></a>
  **Пример на LMX · `lodepng_error_text`**

  Сохраним адрес, возвращённый `lodepng_error_text`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := image\lodepng\lodepng_error_text(code)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C в исходном .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6926)

  Источник: [lodepng.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:72217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72217) · [lodepng.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:72217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_239ae9440e2ecd14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:308 (lodepng: lodepng_error_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:72217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72217)

- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L72650)

  **Фрагмент исходного примера:**

  ```c
              }
          }
      }

      size_t size = 8;
      olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

      return oc;
  }
  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L72650):**

  ```lm2
  image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  **Реализация C:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-891)

  Источник: [olive.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433) · [dots3d.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_91dd8ebf683f2dd3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:433 (olive: olivec_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433)

- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L67596)

  **Фрагмент исходного примера:**

  ```c
  }

  uint32_t n_text = 0;
  struct spng_text *text = NULL;

  ret = spng_get_text(ctx, NULL, &n_text);

  if(ret == SPNG_ECHUNKAVAIL) /* No text chunks in file */
  {
      ret = 0;
      goto no_text;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L67596):**

  ```lm2
  image\libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  **Реализация C:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5476)

  Источник: [spng.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:67587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67587) · [example.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_85d86ee91fa46533).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:494 (libspng: spng_get_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:67587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67587)

- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L67610)

  **Форма вызова [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L67610):**

  ```lm2
  image\libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  **Реализация C:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5790)

  Источник: [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601) · [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4bce1856987fa2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:517 (libspng: spng_set_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:67601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67601)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67351)

  **Форма вызова [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67351):**

  ```lm2
  image\libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  <a id="worked-capi_6fb9848c8f91d4d8"></a>
  **Пример на LMX · `spng_get_bkgd`**

  Сверим ответ `spng_get_bkgd` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := image\libspng\spng_get_bkgd(ctx bkgd)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5508)

  Источник: [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344) · [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_6fb9848c8f91d4d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:495 (libspng: spng_get_bkgd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67369)

  **Форма вызова [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67369):**

  ```lm2
  image\libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  **Реализация C:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5403)

  Источник: [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362) · [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_deaede90f813cb30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:487 (libspng: spng_get_chrm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67388)

  **Форма вызова [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67388):**

  ```lm2
  image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  **Реализация C:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5419)

  Источник: [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380) · [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d63205329bc59ec6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:488 (libspng: spng_get_chrm_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67297)

  **Форма вызова [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67297):**

  ```lm2
  image\libspng\spng_get_gama(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5428)

  Источник: [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290) · [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_eee11fabec716af0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:489 (libspng: spng_get_gama)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:67290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67290)

- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67687)

  **Форма вызова [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67687):**

  ```lm2
  image\libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  **Реализация C:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5438)

  Источник: [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679) · [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b5d0a2e23610f60c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:490 (libspng: spng_get_gama_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67679)

- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67443)

  **Форма вызова [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67443):**

  ```lm2
  image\libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  **Реализация C:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5448)

  Источник: [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436) · [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9cc24b9f62e4ac59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:491 (libspng: spng_get_iccp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L67499)

  **Форма вызова [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L67499):**

  ```lm2
  image\libspng\spng_get_phys(input_ctx input_phys)
  ```

  **Реализация C:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5526)

  Источник: [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492) · [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_517f16e65effa478).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:497 (libspng: spng_get_phys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L67548)

  **Форма вызова [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L67548):**

  ```lm2
  image\libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  **Реализация C:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5457)

  Источник: [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541) · [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f47f9d8011342bcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:492 (libspng: spng_get_sbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L67568)

  **Форма вызова [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L67568):**

  ```lm2
  image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  **Реализация C:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5535)

  Источник: [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559) · [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b2bc33c178583cec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:498 (libspng: spng_get_splt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:67559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67559)

- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L67713)

  **Форма вызова [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L67713):**

  ```lm2
  image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  **Реализация C:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5466)

  Источник: [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706) · [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_5d4f8083ddb456a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:493 (libspng: spng_get_srgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:67706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67706)

- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L67640)

  **Форма вызова [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L67640):**

  ```lm2
  image\libspng\spng_get_trns(input_ctx input_trns)
  ```

  **Реализация C:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5394)

  Источник: [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633) · [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_63204cdff044708e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:486 (libspng: spng_get_trns)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67357)

  **Форма вызова [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67357):**

  ```lm2
  image\libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  **Реализация C:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5870)

  Источник: [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344) · [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_20847bca5987fab3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:518 (libspng: spng_set_bkgd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:67344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67344)

- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67375)

  **Форма вызова [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67375):**

  ```lm2
  image\libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  **Реализация C:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5671)

  Источник: [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362) · [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d165cf79c69697a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:510 (libspng: spng_set_chrm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [Адаптер LMX: image.lm2:67362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67362)

- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67395)

  **Форма вызова [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67395):**

  ```lm2
  image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  **Реализация C:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5696)

  Источник: [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380) · [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea4af888dd2f8b7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:511 (libspng: spng_set_chrm_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:67380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67380)

- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67176)

  **Форма вызова [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67176):**

  ```lm2
  image\libspng\spng_set_gama(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5710)

  Источник: [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169) · [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_872c65ae304a9c91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:512 (libspng: spng_set_gama)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169)

- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67739)

  **Форма вызова [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L67739):**

  ```lm2
  image\libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5727)

  Источник: [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732) · [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_76554bfab8ea74de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:513 (libspng: spng_set_gama_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [Адаптер LMX: image.lm2:67732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67732)

- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67449)

  **Форма вызова [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67449):**

  ```lm2
  image\libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  **Реализация C:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5742)

  Источник: [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436) · [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4ad1202d5dfc8748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:514 (libspng: spng_set_iccp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [Адаптер LMX: image.lm2:67436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67436)

- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L67505)

  **Форма вызова [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L67505):**

  ```lm2
  image\libspng\spng_set_phys(input_ctx input_phys)
  ```

  **Реализация C:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5914)

  Источник: [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492) · [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_bb795d9db1b20869).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:520 (libspng: spng_set_phys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:67492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67492)

- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L67554)

  **Форма вызова [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L67554):**

  ```lm2
  image\libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  **Реализация C:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5760)

  Источник: [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541) · [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_8f430d3fee5d574c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:515 (libspng: spng_set_sbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:67541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67541)

- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L67582)

  **Форма вызова [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L67582):**

  ```lm2
  image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  **Реализация C:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5928)

  Источник: [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573) · [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4e4b724b67114884).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:521 (libspng: spng_set_splt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573)

- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L67765)

  **Форма вызова [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L67765):**

  ```lm2
  image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  **Реализация C:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5776)

  Источник: [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758) · [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_584d1d5b95625ef9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:516 (libspng: spng_set_srgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:67758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67758)

- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L67646)

  **Форма вызова [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L67646):**

  ```lm2
  image\libspng\spng_set_trns(input_ctx input_trns)
  ```

  **Реализация C:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5639)

  Источник: [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633) · [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_68a86cf2ff716256).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:509 (libspng: spng_set_trns)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:67633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67633)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72079)

  используйте это, чтобы снова очистить метаданные exif после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72079):**

  ```lm2
  image\lodepng\lodepng_clear_exif(input_info)
  ```

  <a id="worked-capi_8e2df04a927711c7"></a>
  **Пример на LMX · `lodepng_clear_exif`**

  Вызовем `lodepng_clear_exif` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\lodepng\lodepng_clear_exif(info)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3351)

  Источник: [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8e2df04a927711c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:793 (lodepng: lodepng_clear_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L71547)

  заменяет, если существует

  **Форма вызова [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L71547):**

  ```lm2
  image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3332)

  Источник: [lodepng.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-791) · [Адаптер LMX: image.lm2:71537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71537) · [lodepng.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [Адаптер LMX: image.lm2:71537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a0534406bb2d535b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:792 (lodepng: lodepng_set_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [Адаптер LMX: image.lm2:71537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71537)

- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67407)

  **Форма вызова [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67407):**

  ```lm2
  image\libspng\spng_get_exif(input_ctx input_exif)
  ```

  **Реализация C:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5595)

  Источник: [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400) · [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_933bb68d5148cb4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:504 (libspng: spng_get_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67425)

  **Форма вызова [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67425):**

  ```lm2
  image\libspng\spng_get_hist(input_ctx input_hist)
  ```

  **Реализация C:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5517)

  Источник: [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418) · [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cd6e764b40429fae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:496 (libspng: spng_get_hist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L67622)

  **Форма вызова [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L67622):**

  ```lm2
  image\libspng\spng_get_time(input_ctx input_time)
  ```

  **Реализация C:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5556)

  Источник: [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615) · [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_43883c54941048ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:499 (libspng: spng_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67413)

  **Форма вызова [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67413):**

  ```lm2
  image\libspng\spng_set_exif(input_ctx input_exif)
  ```

  **Реализация C:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6025)

  Источник: [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400) · [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ef6e8b6578d40e63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:527 (libspng: spng_set_exif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:67400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67400)

- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67431)

  **Форма вызова [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67431):**

  ```lm2
  image\libspng\spng_set_hist(input_ctx input_hist)
  ```

  **Реализация C:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5900)

  Источник: [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418) · [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_432676ad50ad00a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:519 (libspng: spng_set_hist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:67418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67418)

- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L67628)

  **Форма вызова [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L67628):**

  ```lm2
  image\libspng\spng_set_time(input_ctx input_time)
  ```

  **Реализация C:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5958)

  Источник: [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615) · [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_0561429a0da53c52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:522 (libspng: spng_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [Адаптер LMX: image.lm2:67615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67615)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
