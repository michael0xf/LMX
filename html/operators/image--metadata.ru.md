# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67588) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71783) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73281) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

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

- [`image\lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71952)

  0: это один из критических type блоков, 1: это вспомогательный блок (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L71952):**

  ```lm2
  image\lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2755)

  Источник: [lodepng.h:1057](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1057) · [lodepng.h:1058](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_20d0bd0545563b5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_ancillary](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)

- [`image\lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L72307)

  Добавляет фрагмент к данным на выходе. Данный чанк уже должен иметь заголовок чанка. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L72307):**

  ```lm2
  image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2842)

  Источник: [lodepng.h:1094](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1094) · [lodepng.h:1099](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_95c30cd6def3ade7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_append](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)

- [`image\lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71974)

  возвращает 0, если crc правильный, 1, если он неправильный (0 для OK, как обычно!)

  **Форма вызова [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L71974):**

  ```lm2
  image\lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2781)

  Источник: [lodepng.h:1070](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1070) · [lodepng.h:1071](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_857fc7f65c859625).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_check_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)

- [`image\lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L72466)

  Добавляет новый фрагмент в out. Добавляемый фрагмент задается путем отдельного указания его длины, type и данных. type представляет собой буквенную string 4. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L72466):**

  ```lm2
  image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2905)

  Источник: [lodepng.h:1101](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1101) · [lodepng.h:1107](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4e58c8b740030ae3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_create](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)

- [`image\lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72868)

  получить pointer на данные фрагмента, где входные данные указывают на заголовок фрагмента

  **Форма вызова [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L72868):**

  ```lm2
  image\lodepng\lodepng_chunk_data(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2773)

  Источник: [lodepng.h:1066](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1066) · [lodepng.h:1067](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_19309b1e0b661c57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_data](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)

- [`image\lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71931)

  **Форма вызова [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L71931):**

  ```lm2
  image\lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2777)

  Источник: [lodepng.h:1068](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068) · [lodepng.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3a4f49f323c571e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_data_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068)

- [`image\lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L72631)

  Находит первый чанк заданного type в диапазоне [chunk, end) или возвращает NULL, если не найден.

  **Форма вызова [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L72631):**

  ```lm2
  image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2826)

  Источник: [lodepng.h:1090](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1090) · [lodepng.h:1091](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_856195355132512f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_find](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)

- [`image\lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L72081)

  **Форма вызова [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L72081):**

  ```lm2
  image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2834)

  Источник: [lodepng.h:1092](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092) · [lodepng.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_837546cb5e998ca2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_find_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092)

- [`image\lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72892)

  генерирует правильный CRC из данных и помещает его в последние byte 4 чанка

  **Форма вызова [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L72892):**

  ```lm2
  image\lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2790)

  Источник: [lodepng.h:1073](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1073) · [lodepng.h:1074](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_b62d3d83e03e107f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_generate_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)

- [`image\lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71981)

  Получает длину данных фрагмента. Общая длина чанка на 12 byte больше. Для чтения должно быть не менее 4 byte. Если значение результата слишком велико, возможно, это поврежденные данные.

  **Форма вызова [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L71981):**

  ```lm2
  image\lodepng\lodepng_chunk_length(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2728)

  Источник: [lodepng.h:1044](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1044) · [lodepng.h:1049](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e2c04f972e478c6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_length](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)

- [`image\lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72883)

  Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG. Ввод должен находиться в начале фрагмента (результат предыдущего вызова lodepng_chunk_next или 8-го byte файла PNG, в котором всегда есть первый фрагмент) или, альтернативно, может указывать на первый byte файла PNG (который является не фрагментом, а магическим заголовком, function затем пропустит его и вернет первый реальный фрагмент). Выводит pointer на начало следующего фрагмента или на конец файла или за его пределами, если после этого фрагмента больше нет или, возможно, если фрагмент поврежден. Запустите этот процесс с 8-го byte файла PNG. В неповрежденном файле PNG последний фрагмент должен иметь имя "IEND".

  **Форма вызова [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L72883):**

  ```lm2
  image\lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2796)

  Источник: [lodepng.h:1076](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1076) · [lodepng.h:1087](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_96866e22aa5c2733).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_next](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)

- [`image\lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71942)

  **Форма вызова [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L71942):**

  ```lm2
  image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2811)

  Источник: [lodepng.h:1088](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088) · [lodepng.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1088)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e0aa9647e31e651e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_next_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088)

- [`image\lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71958)

  0: общедоступный, 1: частный (см. стандарт PNG)

  **Форма вызова [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L71958):**

  ```lm2
  image\lodepng\lodepng_chunk_private(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2759)

  Источник: [lodepng.h:1060](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1060) · [lodepng.h:1061](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_76cbdbdd9beda4de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_private](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)

- [`image\lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71964)

  0: копировать чанк небезопасно, 1: копировать чанк безопасно (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L71964):**

  ```lm2
  image\lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2769)

  Источник: [lodepng.h:1063](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1063) · [lodepng.h:1064](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_2ea9e4e2560964af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_safetocopy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)

- [`image\lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L72006)

  помещает type byte 4 в string, завершающуюся нулем

  **Форма вызова [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L72006):**

  ```lm2
  image\lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2732)

  Источник: [lodepng.h:1051](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1051) · [lodepng.h:1052](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_c2c4ffb24c61c247).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)

- [`image\lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L72067)

  проверьте, является ли type заданным type

  **Форма вызова [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L72067):**

  ```lm2
  image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2738)

  Источник: [lodepng.h:1054](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1054) · [lodepng.h:1055](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ebfc725fa75d230c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_type_equals](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)

- [`image\lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L72274)

  Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos). Поддерживает большинство фрагментов метаданных из стандарта PNG (gAMA, bKGD, tEXt, ...).  игнорирует неподдерживаемые, неизвестные, неметаданные или фрагменты IHDR (без ошибок). Требования: &in[pos] должен указывать на начало фрагмента, сначала необходимо использовать обычный lodepng_inspect, поскольку format большинства других фрагментов зависит от IHDR, и если есть чанк PLTE, его необходимо проверить перед tRNS или bKGD.

  **Форма вызова [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L72274):**

  ```lm2
  image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5252)

  Источник: [lodepng.h:998](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L998) · [lodepng.h:1010](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_948828f91e37bfec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_inspect_chunk](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)

- [`image\spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67836)

  **Форма вызова [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L67836):**

  ```lm2
  image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5171)

  Источник: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456) · [spng.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_320bdd9d66326134).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)

- [`image\spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68169)

  **Форма вызова [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68169):**

  ```lm2
  image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5565)

  Источник: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500) · [spng.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d605b95fb618cd95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)

- [`image\spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L68235)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L68235):**

  ```lm2
  image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5160)

  Источник: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c5cdda4b1ce8edfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455)

- [`image\spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68183)

  **Форма вызова [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L68183):**

  ```lm2
  image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5972)

  Источник: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523) · [spng.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b1772870dbe4b966).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image\lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L72197)

  отодвинуть тексты 4 чанка 1 сразу

  **Форма вызова [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L72197):**

  ```lm2
  image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3293)

  Источник: [lodepng.h:783](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783) · [lodepng.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_26d5e7736706b048).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_add_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783)

- [`image\lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L72178)

  отодвинуть оба текста одновременно

  **Форма вызова [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L72178):**

  ```lm2
  image\lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3215)

  Источник: [lodepng.h:780](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780) · [lodepng.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8bb31ea405765036).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_add_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780)

- [`image\lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72771)

  используйте это, чтобы снова очистить itexts после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L72771):**

  ```lm2
  image\lodepng\lodepng_clear_itext(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3263)

  Источник: [lodepng.h:785](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785) · [lodepng.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L785)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_750251b9d3ca687d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785)

- [`image\lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72777)

  используйте это, чтобы снова очистить тексты после их заполнения

  **Форма вызова [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L72777):**

  ```lm2
  image\lodepng\lodepng_clear_text(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3219)

  Источник: [lodepng.h:781](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781) · [lodepng.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L781)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a4bb3a5e32ae5d04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781)

- [`image\lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72903)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L72903):**

  ```lm2
  image\lodepng\lodepng_error_text(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6926)

  Источник: [lodepng.h:307](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L307) · [lodepng.h:308](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_239ae9440e2ecd14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_error_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)

- [`image\olivec_text`](../../docs/core_catalog/bindings/image.lm2#L73330)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

  **Форма вызова [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L73330):**

  ```lm2
  image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-891)

  Источник: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_91dd8ebf683f2dd3).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_text](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433)

- [`image\spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L68105)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L68105):**

  ```lm2
  image\libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5476)

  Источник: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_85d86ee91fa46533).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494)

- [`image\spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L68119)

  **Форма вызова [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L68119):**

  ```lm2
  image\libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5790)

  Источник: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517) · [spng.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4bce1856987fa2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67862)

  **Форма вызова [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67862):**

  ```lm2
  image\libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5508)

  Источник: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495) · [spng.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_6fb9848c8f91d4d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)

- [`image\spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67880)

  **Форма вызова [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L67880):**

  ```lm2
  image\libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5403)

  Источник: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487) · [spng.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_deaede90f813cb30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)

- [`image\spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67898)

  **Форма вызова [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67898):**

  ```lm2
  image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5419)

  Источник: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488) · [spng.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d63205329bc59ec6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)

- [`image\spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67808)

  **Форма вызова [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L67808):**

  ```lm2
  image\libspng\spng_get_gama(input_ctx input_gamma)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5428)

  Источник: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489) · [spng.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_eee11fabec716af0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)

- [`image\spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68195)

  **Форма вызова [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68195):**

  ```lm2
  image\libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5438)

  Источник: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490) · [spng.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b5d0a2e23610f60c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)

- [`image\spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67952)

  **Форма вызова [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L67952):**

  ```lm2
  image\libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5448)

  Источник: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491) · [spng.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9cc24b9f62e4ac59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)

- [`image\spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L68008)

  **Форма вызова [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L68008):**

  ```lm2
  image\libspng\spng_get_phys(input_ctx input_phys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5526)

  Источник: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497) · [spng.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_517f16e65effa478).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)

- [`image\spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L68057)

  **Форма вызова [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L68057):**

  ```lm2
  image\libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5457)

  Источник: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492) · [spng.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f47f9d8011342bcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)

- [`image\spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L68077)

  **Форма вызова [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L68077):**

  ```lm2
  image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5535)

  Источник: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498) · [spng.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b2bc33c178583cec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)

- [`image\spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L68221)

  **Форма вызова [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L68221):**

  ```lm2
  image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5466)

  Источник: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493) · [spng.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_5d4f8083ddb456a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)

- [`image\spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L68149)

  **Форма вызова [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L68149):**

  ```lm2
  image\libspng\spng_get_trns(input_ctx input_trns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5394)

  Источник: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486) · [spng.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_63204cdff044708e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)

- [`image\spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67868)

  **Форма вызова [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L67868):**

  ```lm2
  image\libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5870)

  Источник: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518) · [spng.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_20847bca5987fab3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)

- [`image\spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67886)

  **Форма вызова [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L67886):**

  ```lm2
  image\libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5671)

  Источник: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510) · [spng.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d165cf79c69697a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)

- [`image\spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67904)

  **Форма вызова [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L67904):**

  ```lm2
  image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5696)

  Источник: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511) · [spng.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea4af888dd2f8b7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)

- [`image\spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67687)

  **Форма вызова [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L67687):**

  ```lm2
  image\libspng\spng_set_gama(input_ctx input_gamma)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5710)

  Источник: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512) · [spng.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_872c65ae304a9c91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)

- [`image\spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68247)

  **Форма вызова [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L68247):**

  ```lm2
  image\libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5727)

  Источник: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513) · [spng.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_76554bfab8ea74de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)

- [`image\spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67958)

  **Форма вызова [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L67958):**

  ```lm2
  image\libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5742)

  Источник: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514) · [spng.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4ad1202d5dfc8748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)

- [`image\spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L68014)

  **Форма вызова [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L68014):**

  ```lm2
  image\libspng\spng_set_phys(input_ctx input_phys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5914)

  Источник: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520) · [spng.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_bb795d9db1b20869).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)

- [`image\spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L68063)

  **Форма вызова [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L68063):**

  ```lm2
  image\libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5760)

  Источник: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515) · [spng.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_8f430d3fee5d574c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)

- [`image\spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L68091)

  **Форма вызова [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L68091):**

  ```lm2
  image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5928)

  Источник: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521) · [spng.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4e4b724b67114884).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)

- [`image\spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L68273)

  **Форма вызова [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L68273):**

  ```lm2
  image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5776)

  Источник: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516) · [spng.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_584d1d5b95625ef9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)

- [`image\spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L68155)

  **Форма вызова [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L68155):**

  ```lm2
  image\libspng\spng_set_trns(input_ctx input_trns)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5639)

  Источник: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509) · [spng.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_68a86cf2ff716256).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image\lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72759)

  используйте это, чтобы снова очистить метаданные exif после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L72759):**

  ```lm2
  image\lodepng\lodepng_clear_exif(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3351)

  Источник: [lodepng.h:793](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793) · [lodepng.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8e2df04a927711c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793)

- [`image\lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L72229)

  заменяет, если существует

  **Форма вызова [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L72229):**

  ```lm2
  image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3332)

  Источник: [lodepng.h:791](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L791) · [lodepng.h:792](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a0534406bb2d535b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_set_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)

- [`image\spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67916)

  **Форма вызова [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L67916):**

  ```lm2
  image\libspng\spng_get_exif(input_ctx input_exif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5595)

  Источник: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504) · [spng.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_933bb68d5148cb4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)

- [`image\spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67934)

  **Форма вызова [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L67934):**

  ```lm2
  image\libspng\spng_get_hist(input_ctx input_hist)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5517)

  Источник: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496) · [spng.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cd6e764b40429fae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)

- [`image\spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L68131)

  **Форма вызова [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L68131):**

  ```lm2
  image\libspng\spng_get_time(input_ctx input_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5556)

  Источник: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499) · [spng.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_43883c54941048ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)

- [`image\spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67922)

  **Форма вызова [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L67922):**

  ```lm2
  image\libspng\spng_set_exif(input_ctx input_exif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6025)

  Источник: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527) · [spng.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ef6e8b6578d40e63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)

- [`image\spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67940)

  **Форма вызова [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L67940):**

  ```lm2
  image\libspng\spng_set_hist(input_ctx input_hist)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5900)

  Источник: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519) · [spng.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_432676ad50ad00a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)

- [`image\spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L68137)

  **Форма вызова [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L68137):**

  ```lm2
  image\libspng\spng_set_time(input_ctx input_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5958)

  Источник: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522) · [spng.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_0561429a0da53c52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
