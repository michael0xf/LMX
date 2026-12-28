# Метаданные и части файла

Метаданные и части файла — библиотеки libspng, LodePNG и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64684) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70110) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |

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

- [`image.lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L68806)

  0: это один из критических type блоков, 1: это вспомогательный блок (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_ancillary`](../../docs/core_catalog/bindings/image.lm2#L68806):**

  ```lm2
  image.lodepng\lodepng_chunk_ancillary(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2755)

  Источник: [lodepng.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1057) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800) · [lodepng.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1058) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_20d0bd0545563b5b).

  <a id="reading-method-capi_20d0bd0545563b5b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L69150)

  Добавляет фрагмент к данным на выходе. Данный чанк уже должен иметь заголовок чанка. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_append`](../../docs/core_catalog/bindings/image.lm2#L69150):**

  ```lm2
  image.lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2842)

  Источник: [lodepng.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1094) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69139) · [lodepng.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1099) · [LMX adapter: image.lm2:69139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69139)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_95c30cd6def3ade7).

  <a id="reading-method-capi_95c30cd6def3ade7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L68828)

  возвращает 0, если crc правильный, 1, если он неправильный (0 для OK, как обычно!)

  **Форма вызова [`lodepng_chunk_check_crc`](../../docs/core_catalog/bindings/image.lm2#L68828):**

  ```lm2
  image.lodepng\lodepng_chunk_check_crc(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2781)

  Источник: [lodepng.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1070) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68822) · [lodepng.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1071) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68822)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_857fc7f65c859625).

  <a id="reading-method-capi_857fc7f65c859625"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L69308)

  Добавляет новый фрагмент в out. Добавляемый фрагмент задается путем отдельного указания его длины, type и данных. type представляет собой буквенную string 4. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

  **Форма вызова [`lodepng_chunk_create`](../../docs/core_catalog/bindings/image.lm2#L69308):**

  ```lm2
  image.lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2905)

  Источник: [lodepng.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1101) · [LMX adapter: image.lm2:69292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69292) · [lodepng.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1107) · [LMX adapter: image.lm2:69292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69292)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4e58c8b740030ae3).

  <a id="reading-method-capi_4e58c8b740030ae3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L69700)

  получить pointer на данные фрагмента, где входные данные указывают на заголовок фрагмента

  **Форма вызова [`lodepng_chunk_data`](../../docs/core_catalog/bindings/image.lm2#L69700):**

  ```lm2
  image.lodepng\lodepng_chunk_data(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2773)

  Источник: [lodepng.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1066) · [LMX adapter: image.lm2:69694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69694) · [lodepng.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1067) · [LMX adapter: image.lm2:69694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69694)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_19309b1e0b661c57).

  <a id="reading-method-capi_19309b1e0b661c57"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L68786)

  **Форма вызова [`lodepng_chunk_data_const`](../../docs/core_catalog/bindings/image.lm2#L68786):**

  ```lm2
  image.lodepng\lodepng_chunk_data_const(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2777)

  Источник: [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [LMX adapter: image.lm2:68781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68781) · [lodepng.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1068) · [LMX adapter: image.lm2:68781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68781)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3a4f49f323c571e5).

  <a id="reading-method-capi_3a4f49f323c571e5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L69465)

  Находит первый чанк заданного type в диапазоне [chunk, end) или возвращает NULL, если не найден.

  **Форма вызова [`lodepng_chunk_find`](../../docs/core_catalog/bindings/image.lm2#L69465):**

  ```lm2
  image.lodepng\lodepng_chunk_find(input_chunk input_end input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2826)

  Источник: [lodepng.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1090) · [LMX adapter: image.lm2:69456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69456) · [lodepng.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1091) · [LMX adapter: image.lm2:69456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_856195355132512f).

  <a id="reading-method-capi_856195355132512f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L68932)

  **Форма вызова [`lodepng_chunk_find_const`](../../docs/core_catalog/bindings/image.lm2#L68932):**

  ```lm2
  image.lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2834)

  Источник: [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [LMX adapter: image.lm2:68924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68924) · [lodepng.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1092) · [LMX adapter: image.lm2:68924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_837546cb5e998ca2).

  <a id="reading-method-capi_837546cb5e998ca2"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L69723)

  генерирует правильный CRC из данных и помещает его в последние byte 4 чанка

  **Форма вызова [`lodepng_chunk_generate_crc`](../../docs/core_catalog/bindings/image.lm2#L69723):**

  ```lm2
  image.lodepng\lodepng_chunk_generate_crc(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2790)

  Источник: [lodepng.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1073) · [LMX adapter: image.lm2:69718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69718) · [lodepng.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1074) · [LMX adapter: image.lm2:69718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69718)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_b62d3d83e03e107f).

  <a id="reading-method-capi_b62d3d83e03e107f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L68835)

  Получает длину данных фрагмента. Общая длина чанка на 12 byte больше. Для чтения должно быть не менее 4 byte. Если значение результата слишком велико, возможно, это поврежденные данные.

  **Форма вызова [`lodepng_chunk_length`](../../docs/core_catalog/bindings/image.lm2#L68835):**

  ```lm2
  image.lodepng\lodepng_chunk_length(input_chunk)
  ```

  <a id="worked-capi_e2c04f972e478c6c"></a>
  **Пример на LMX · `lodepng_chunk_length`**

  Сравним результат `lodepng_chunk_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint image.lodepng\lodepng_chunk_length(chunk)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2728)

  Источник: [lodepng.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1044) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68822) · [lodepng.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1049) · [LMX adapter: image.lm2:68822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68822)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e2c04f972e478c6c).

  <a id="reading-method-capi_e2c04f972e478c6c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L69714)

  Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG.

  **Форма вызова [`lodepng_chunk_next`](../../docs/core_catalog/bindings/image.lm2#L69714):**

  ```lm2
  image.lodepng\lodepng_chunk_next(input_chunk input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG. Ввод должен находиться в начале фрагмента (результат предыдущего вызова lodepng_chunk_next или 8-го byte файла PNG, в котором всегда есть первый фрагмент) или, альтернативно, может указывать на первый byte файла PNG (который является не фрагментом, а магическим заголовком, function затем пропустит его и вернет первый реальный фрагмент). Выводит pointer на начало следующего фрагмента или на конец файла или за его пределами, если после этого фрагмента больше нет или, возможно, если фрагмент поврежден. Запустите этот процесс с 8-го byte файла PNG. В неповрежденном файле PNG последний фрагмент должен иметь имя "IEND".

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2796)

  Источник: [lodepng.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1076) · [LMX adapter: image.lm2:69704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69704) · [lodepng.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1087) · [LMX adapter: image.lm2:69704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69704)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_96866e22aa5c2733).

  <a id="reading-method-capi_96866e22aa5c2733"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L68796)

  **Форма вызова [`lodepng_chunk_next_const`](../../docs/core_catalog/bindings/image.lm2#L68796):**

  ```lm2
  image.lodepng\lodepng_chunk_next_const(input_chunk input_end)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2811)

  Источник: [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [LMX adapter: image.lm2:68790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68790) · [lodepng.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1088) · [LMX adapter: image.lm2:68790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68790)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e0aa9647e31e651e).

  <a id="reading-method-capi_e0aa9647e31e651e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L68812)

  0: общедоступный, 1: частный (см. стандарт PNG)

  **Форма вызова [`lodepng_chunk_private`](../../docs/core_catalog/bindings/image.lm2#L68812):**

  ```lm2
  image.lodepng\lodepng_chunk_private(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2759)

  Источник: [lodepng.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1060) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800) · [lodepng.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1061) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_76cbdbdd9beda4de).

  <a id="reading-method-capi_76cbdbdd9beda4de"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L68818)

  0: копировать чанк небезопасно, 1: копировать чанк безопасно (см. стандарт PNG).

  **Форма вызова [`lodepng_chunk_safetocopy`](../../docs/core_catalog/bindings/image.lm2#L68818):**

  ```lm2
  image.lodepng\lodepng_chunk_safetocopy(input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2769)

  Источник: [lodepng.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1063) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800) · [lodepng.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1064) · [LMX adapter: image.lm2:68800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68800)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_2ea9e4e2560964af).

  <a id="reading-method-capi_2ea9e4e2560964af"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L68860)

  помещает type byte 4 в string, завершающуюся нулем

  **Форма вызова [`lodepng_chunk_type`](../../docs/core_catalog/bindings/image.lm2#L68860):**

  ```lm2
  image.lodepng\lodepng_chunk_type(input_type input_chunk)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2732)

  Источник: [lodepng.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1051) · [LMX adapter: image.lm2:68853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68853) · [lodepng.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1052) · [LMX adapter: image.lm2:68853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68853)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_c2c4ffb24c61c247).

  <a id="reading-method-capi_c2c4ffb24c61c247"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L68919)

  проверьте, является ли type заданным type

  **Форма вызова [`lodepng_chunk_type_equals`](../../docs/core_catalog/bindings/image.lm2#L68919):**

  ```lm2
  image.lodepng\lodepng_chunk_type_equals(input_chunk input_type)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2738)

  Источник: [lodepng.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1054) · [LMX adapter: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68911) · [lodepng.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1055) · [LMX adapter: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68911)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ebfc725fa75d230c).

  <a id="reading-method-capi_ebfc725fa75d230c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L69117)

  Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

  **Форма вызова [`lodepng_inspect_chunk`](../../docs/core_catalog/bindings/image.lm2#L69117):**

  ```lm2
  image.lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos).

  Поддерживает большинство фрагментов метаданных из стандарта PNG (gAMA, bKGD, tEXt, ...).  игнорирует неподдерживаемые, неизвестные, неметаданные или фрагменты IHDR (без ошибок). Требования: &in[pos] должен указывать на начало фрагмента, сначала необходимо использовать обычный lodepng_inspect, поскольку format большинства других фрагментов зависит от IHDR, и если есть чанк PLTE, его необходимо проверить перед tRNS или bKGD.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:5252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5252)

  Источник: [lodepng.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-998) · [LMX adapter: image.lm2:69103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69103) · [lodepng.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1010) · [LMX adapter: image.lm2:69103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69103)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_948828f91e37bfec).

  <a id="reading-method-capi_948828f91e37bfec"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L64919)

  **Форма вызова [`spng_get_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L64919):**

  ```lm2
  image.libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **Реализация C:** [spng.c:5171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5171)

  Источник: [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [LMX adapter: image.lm2:64911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64911) · [spng.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-456) · [LMX adapter: image.lm2:64911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64911)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_320bdd9d66326134).

  <a id="reading-method-capi_320bdd9d66326134"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65254)

  **Форма вызова [`spng_get_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65254):**

  ```lm2
  image.libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **Реализация C:** [spng.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5565)

  Источник: [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [LMX adapter: image.lm2:65245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65245) · [spng.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-500) · [LMX adapter: image.lm2:65245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65245)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d605b95fb618cd95).

  <a id="reading-method-capi_d605b95fb618cd95"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L65319)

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

  **Форма вызова [`spng_set_chunk_limits`](../../docs/core_catalog/bindings/image.lm2#L65319):**

  ```lm2
  image.libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
  ```

  **Реализация C:** [spng.c:5160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5160)

  Источник: [spng.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-455) · [LMX adapter: image.lm2:65311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65311) · [example.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c5cdda4b1ce8edfa).

  <a id="reading-method-capi_c5cdda4b1ce8edfa"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65268)

  **Форма вызова [`spng_set_unknown_chunks`](../../docs/core_catalog/bindings/image.lm2#L65268):**

  ```lm2
  image.libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
  ```

  **Реализация C:** [spng.c:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5972)

  Источник: [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [LMX adapter: image.lm2:65259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65259) · [spng.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-523) · [LMX adapter: image.lm2:65259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65259)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b1772870dbe4b966).

  <a id="reading-method-capi_b1772870dbe4b966"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-metadata-text"></a>
### Текстовые записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info`, `color` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `key`, `text`, `n_text`, `langtag`, `transkey`, `str`, `font`, `code`, `oc`, `x`, `y`, `size` | Ключи и текстовые записи, язык и перевод ключа; у операций рисования текста — строка, шрифт, холст и положение. |

- [`image.lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L69040)

  отодвинуть тексты 4 чанка 1 сразу

  **Форма вызова [`lodepng_add_itext`](../../docs/core_catalog/bindings/image.lm2#L69040):**

  ```lm2
  image.lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3293)

  Источник: [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [LMX adapter: image.lm2:69029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69029) · [lodepng.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-783) · [LMX adapter: image.lm2:69029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69029)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_26d5e7736706b048).

  <a id="reading-method-capi_26d5e7736706b048"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L69024)

  отодвинуть оба текста одновременно

  **Форма вызова [`lodepng_add_text`](../../docs/core_catalog/bindings/image.lm2#L69024):**

  ```lm2
  image.lodepng\lodepng_add_text(input_info input_key input_str)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3215)

  Источник: [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [LMX adapter: image.lm2:69015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69015) · [lodepng.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-780) · [LMX adapter: image.lm2:69015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69015)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8bb31ea405765036).

  <a id="reading-method-capi_8bb31ea405765036"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L69603)

  используйте это, чтобы снова очистить itexts после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_itext`](../../docs/core_catalog/bindings/image.lm2#L69603):**

  ```lm2
  image.lodepng\lodepng_clear_itext(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3263)

  Источник: [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-785) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_750251b9d3ca687d).

  <a id="reading-method-capi_750251b9d3ca687d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L69609)

  используйте это, чтобы снова очистить тексты после их заполнения

  **Форма вызова [`lodepng_clear_text`](../../docs/core_catalog/bindings/image.lm2#L69609):**

  ```lm2
  image.lodepng\lodepng_clear_text(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3219)

  Источник: [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-781) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a4bb3a5e32ae5d04).

  <a id="reading-method-capi_a4bb3a5e32ae5d04"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L69734)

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

  **Форма вызова [`lodepng_error_text`](../../docs/core_catalog/bindings/image.lm2#L69734):**

  ```lm2
  image.lodepng\lodepng_error_text(input_code)
  ```

  <a id="worked-capi_239ae9440e2ecd14"></a>
  **Пример на LMX · `lodepng_error_text`**

  Сохраним адрес, возвращённый `lodepng_error_text`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char image.lodepng\lodepng_error_text(code)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C в исходном .cpp:** [lodepng.cpp:6926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6926)

  Источник: [lodepng.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-307) · [LMX adapter: image.lm2:69728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69728) · [lodepng.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-308) · [LMX adapter: image.lm2:69728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69728)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_239ae9440e2ecd14).

  <a id="reading-method-capi_239ae9440e2ecd14"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.olivec_text`](../../docs/core_catalog/bindings/image.lm2#L70159)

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

  **Форма вызова [`olivec_text`](../../docs/core_catalog/bindings/image.lm2#L70159):**

  ```lm2
  image.olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
  ```

  **Реализация C:** [olive.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-891)

  Источник: [olive.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433) · [dots3d.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_91dd8ebf683f2dd3).

  <a id="reading-method-capi_91dd8ebf683f2dd3"></a>

  [По теме: Как rasterization превращает линии и фигуры в pixels](../read.html?doc=html/reading/raster-vector.ru.md&lang=ru)

- [`image.spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L65190)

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

  **Форма вызова [`spng_get_text`](../../docs/core_catalog/bindings/image.lm2#L65190):**

  ```lm2
  image.libspng\spng_get_text(input_ctx input_text input_n_text)
  ```

  **Реализация C:** [spng.c:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5476)

  Источник: [spng.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-494) · [LMX adapter: image.lm2:65181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65181) · [example.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_85d86ee91fa46533).

  <a id="reading-method-capi_85d86ee91fa46533"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L65204)

  **Форма вызова [`spng_set_text`](../../docs/core_catalog/bindings/image.lm2#L65204):**

  ```lm2
  image.libspng\spng_set_text(input_ctx input_text input_n_text)
  ```

  **Реализация C:** [spng.c:5790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5790)

  Источник: [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [LMX adapter: image.lm2:65195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65195) · [spng.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-517) · [LMX adapter: image.lm2:65195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65195)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4bce1856987fa2fe).

  <a id="reading-method-capi_4bce1856987fa2fe"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-metadata-color"></a>
### Цветовой профиль и прозрачность

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `bkgd`, `chrm`, `chrm_int`, `gama_int`, `gamma`, `iccp`, `n_splt`, `phys`, `rendering_intent`, `sbit`, `splt`, `trns` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image.spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64945)

  **Форма вызова [`spng_get_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64945):**

  ```lm2
  image.libspng\spng_get_bkgd(input_ctx input_bkgd)
  ```

  <a id="worked-capi_6fb9848c8f91d4d8"></a>
  **Пример на LMX · `spng_get_bkgd`**

  Сверим ответ `spng_get_bkgd` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image.libspng\spng_get_bkgd(ctx bkgd), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [spng.c:5508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5508)

  Источник: [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64938) · [spng.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-495) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64938)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_6fb9848c8f91d4d8).

  <a id="reading-method-capi_6fb9848c8f91d4d8"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L64963)

  **Форма вызова [`spng_get_chrm`](../../docs/core_catalog/bindings/image.lm2#L64963):**

  ```lm2
  image.libspng\spng_get_chrm(input_ctx input_chrm)
  ```

  **Реализация C:** [spng.c:5403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5403)

  Источник: [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64956) · [spng.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-487) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64956)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_deaede90f813cb30).

  <a id="reading-method-capi_deaede90f813cb30"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64982)

  **Форма вызова [`spng_get_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64982):**

  ```lm2
  image.libspng\spng_get_chrm_int(input_ctx input_chrm_int)
  ```

  **Реализация C:** [spng.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5419)

  Источник: [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64974) · [spng.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-488) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64974)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d63205329bc59ec6).

  <a id="reading-method-capi_d63205329bc59ec6"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L64892)

  **Форма вызова [`spng_get_gama`](../../docs/core_catalog/bindings/image.lm2#L64892):**

  ```lm2
  image.libspng\spng_get_gama(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5428)

  Источник: [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [LMX adapter: image.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64885) · [spng.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-489) · [LMX adapter: image.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64885)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_eee11fabec716af0).

  <a id="reading-method-capi_eee11fabec716af0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65281)

  **Форма вызова [`spng_get_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65281):**

  ```lm2
  image.libspng\spng_get_gama_int(input_ctx input_gama_int)
  ```

  **Реализация C:** [spng.c:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5438)

  Источник: [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [LMX adapter: image.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65273) · [spng.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-490) · [LMX adapter: image.lm2:65273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b5d0a2e23610f60c).

  <a id="reading-method-capi_b5d0a2e23610f60c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L65037)

  **Форма вызова [`spng_get_iccp`](../../docs/core_catalog/bindings/image.lm2#L65037):**

  ```lm2
  image.libspng\spng_get_iccp(input_ctx input_iccp)
  ```

  **Реализация C:** [spng.c:5448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5448)

  Источник: [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65030) · [spng.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-491) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65030)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9cc24b9f62e4ac59).

  <a id="reading-method-capi_9cc24b9f62e4ac59"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L65093)

  **Форма вызова [`spng_get_phys`](../../docs/core_catalog/bindings/image.lm2#L65093):**

  ```lm2
  image.libspng\spng_get_phys(input_ctx input_phys)
  ```

  **Реализация C:** [spng.c:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5526)

  Источник: [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65086) · [spng.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-497) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65086)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_517f16e65effa478).

  <a id="reading-method-capi_517f16e65effa478"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L65142)

  **Форма вызова [`spng_get_sbit`](../../docs/core_catalog/bindings/image.lm2#L65142):**

  ```lm2
  image.libspng\spng_get_sbit(input_ctx input_sbit)
  ```

  **Реализация C:** [spng.c:5457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5457)

  Источник: [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65135) · [spng.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-492) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65135)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f47f9d8011342bcc).

  <a id="reading-method-capi_f47f9d8011342bcc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L65162)

  **Форма вызова [`spng_get_splt`](../../docs/core_catalog/bindings/image.lm2#L65162):**

  ```lm2
  image.libspng\spng_get_splt(input_ctx input_splt input_n_splt)
  ```

  **Реализация C:** [spng.c:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5535)

  Источник: [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [LMX adapter: image.lm2:65153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65153) · [spng.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-498) · [LMX adapter: image.lm2:65153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65153)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_b2bc33c178583cec).

  <a id="reading-method-capi_b2bc33c178583cec"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L65306)

  **Форма вызова [`spng_get_srgb`](../../docs/core_catalog/bindings/image.lm2#L65306):**

  ```lm2
  image.libspng\spng_get_srgb(input_ctx input_rendering_intent)
  ```

  **Реализация C:** [spng.c:5466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5466)

  Источник: [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [LMX adapter: image.lm2:65299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65299) · [spng.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-493) · [LMX adapter: image.lm2:65299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65299)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_5d4f8083ddb456a8).

  <a id="reading-method-capi_5d4f8083ddb456a8"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L65234)

  **Форма вызова [`spng_get_trns`](../../docs/core_catalog/bindings/image.lm2#L65234):**

  ```lm2
  image.libspng\spng_get_trns(input_ctx input_trns)
  ```

  **Реализация C:** [spng.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5394)

  Источник: [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65227) · [spng.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-486) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65227)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_63204cdff044708e).

  <a id="reading-method-capi_63204cdff044708e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64951)

  **Форма вызова [`spng_set_bkgd`](../../docs/core_catalog/bindings/image.lm2#L64951):**

  ```lm2
  image.libspng\spng_set_bkgd(input_ctx input_bkgd)
  ```

  **Реализация C:** [spng.c:5870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5870)

  Источник: [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64938) · [spng.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-518) · [LMX adapter: image.lm2:64938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64938)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_20847bca5987fab3).

  <a id="reading-method-capi_20847bca5987fab3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L64969)

  **Форма вызова [`spng_set_chrm`](../../docs/core_catalog/bindings/image.lm2#L64969):**

  ```lm2
  image.libspng\spng_set_chrm(input_ctx input_chrm)
  ```

  **Реализация C:** [spng.c:5671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5671)

  Источник: [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64956) · [spng.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-510) · [LMX adapter: image.lm2:64956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64956)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d165cf79c69697a7).

  <a id="reading-method-capi_d165cf79c69697a7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64989)

  **Форма вызова [`spng_set_chrm_int`](../../docs/core_catalog/bindings/image.lm2#L64989):**

  ```lm2
  image.libspng\spng_set_chrm_int(input_ctx input_chrm_int)
  ```

  **Реализация C:** [spng.c:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5696)

  Источник: [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64974) · [spng.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-511) · [LMX adapter: image.lm2:64974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64974)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea4af888dd2f8b7f).

  <a id="reading-method-capi_ea4af888dd2f8b7f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L64773)

  **Форма вызова [`spng_set_gama`](../../docs/core_catalog/bindings/image.lm2#L64773):**

  ```lm2
  image.libspng\spng_set_gama(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5710)

  Источник: [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [LMX adapter: image.lm2:64766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64766) · [spng.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-512) · [LMX adapter: image.lm2:64766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64766)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_872c65ae304a9c91).

  <a id="reading-method-capi_872c65ae304a9c91"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65331)

  **Форма вызова [`spng_set_gama_int`](../../docs/core_catalog/bindings/image.lm2#L65331):**

  ```lm2
  image.libspng\spng_set_gama_int(input_ctx input_gamma)
  ```

  **Реализация C:** [spng.c:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5727)

  Источник: [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [LMX adapter: image.lm2:65324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65324) · [spng.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-513) · [LMX adapter: image.lm2:65324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65324)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_76554bfab8ea74de).

  <a id="reading-method-capi_76554bfab8ea74de"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L65043)

  **Форма вызова [`spng_set_iccp`](../../docs/core_catalog/bindings/image.lm2#L65043):**

  ```lm2
  image.libspng\spng_set_iccp(input_ctx input_iccp)
  ```

  **Реализация C:** [spng.c:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5742)

  Источник: [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65030) · [spng.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-514) · [LMX adapter: image.lm2:65030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65030)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4ad1202d5dfc8748).

  <a id="reading-method-capi_4ad1202d5dfc8748"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L65099)

  **Форма вызова [`spng_set_phys`](../../docs/core_catalog/bindings/image.lm2#L65099):**

  ```lm2
  image.libspng\spng_set_phys(input_ctx input_phys)
  ```

  **Реализация C:** [spng.c:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5914)

  Источник: [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65086) · [spng.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-520) · [LMX adapter: image.lm2:65086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65086)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_bb795d9db1b20869).

  <a id="reading-method-capi_bb795d9db1b20869"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L65148)

  **Форма вызова [`spng_set_sbit`](../../docs/core_catalog/bindings/image.lm2#L65148):**

  ```lm2
  image.libspng\spng_set_sbit(input_ctx input_sbit)
  ```

  **Реализация C:** [spng.c:5760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5760)

  Источник: [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65135) · [spng.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-515) · [LMX adapter: image.lm2:65135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65135)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_8f430d3fee5d574c).

  <a id="reading-method-capi_8f430d3fee5d574c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L65176)

  **Форма вызова [`spng_set_splt`](../../docs/core_catalog/bindings/image.lm2#L65176):**

  ```lm2
  image.libspng\spng_set_splt(input_ctx input_splt input_n_splt)
  ```

  **Реализация C:** [spng.c:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5928)

  Источник: [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [LMX adapter: image.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65167) · [spng.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-521) · [LMX adapter: image.lm2:65167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65167)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4e4b724b67114884).

  <a id="reading-method-capi_4e4b724b67114884"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L65356)

  **Форма вызова [`spng_set_srgb`](../../docs/core_catalog/bindings/image.lm2#L65356):**

  ```lm2
  image.libspng\spng_set_srgb(input_ctx input_rendering_intent)
  ```

  **Реализация C:** [spng.c:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5776)

  Источник: [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [LMX adapter: image.lm2:65349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65349) · [spng.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-516) · [LMX adapter: image.lm2:65349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65349)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_584d1d5b95625ef9).

  <a id="reading-method-capi_584d1d5b95625ef9"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L65240)

  **Форма вызова [`spng_set_trns`](../../docs/core_catalog/bindings/image.lm2#L65240):**

  ```lm2
  image.libspng\spng_set_trns(input_ctx input_trns)
  ```

  **Реализация C:** [spng.c:5639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5639)

  Источник: [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65227) · [spng.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-509) · [LMX adapter: image.lm2:65227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65227)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_68a86cf2ff716256).

  <a id="reading-method-capi_68a86cf2ff716256"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-metadata-fields"></a>
### Остальные свойства изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `info` | Контекст PNG или описание метаданных, которое читается или изменяется. |
| `hist`, `exif`, `exif_size`, `time` | Запись метаданных соответствующего PNG-типа: фон, цветность, gamma/ICC, палитра, прозрачность, EXIF или время. Get читает запись, Set передаёт новое значение. |

- [`image.lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L69591)

  используйте это, чтобы снова очистить метаданные exif после того, как вы их заполнили

  **Форма вызова [`lodepng_clear_exif`](../../docs/core_catalog/bindings/image.lm2#L69591):**

  ```lm2
  image.lodepng\lodepng_clear_exif(input_info)
  ```

  <a id="worked-capi_8e2df04a927711c7"></a>
  **Пример на LMX · `lodepng_clear_exif`**

  Вызовем `lodepng_clear_exif` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.lodepng\lodepng_clear_exif(info)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3351)

  Источник: [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586) · [lodepng.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-793) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69586)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_8e2df04a927711c7).

  <a id="reading-method-capi_8e2df04a927711c7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L69072)

  заменяет, если существует

  **Форма вызова [`lodepng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L69072):**

  ```lm2
  image.lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3332)

  Источник: [lodepng.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-791) · [LMX adapter: image.lm2:69062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69062) · [lodepng.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-792) · [LMX adapter: image.lm2:69062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69062)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a0534406bb2d535b).

  <a id="reading-method-capi_a0534406bb2d535b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L65001)

  **Форма вызова [`spng_get_exif`](../../docs/core_catalog/bindings/image.lm2#L65001):**

  ```lm2
  image.libspng\spng_get_exif(input_ctx input_exif)
  ```

  **Реализация C:** [spng.c:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5595)

  Источник: [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64994) · [spng.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-504) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64994)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_933bb68d5148cb4a).

  <a id="reading-method-capi_933bb68d5148cb4a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L65019)

  **Форма вызова [`spng_get_hist`](../../docs/core_catalog/bindings/image.lm2#L65019):**

  ```lm2
  image.libspng\spng_get_hist(input_ctx input_hist)
  ```

  **Реализация C:** [spng.c:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5517)

  Источник: [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65012) · [spng.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-496) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65012)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cd6e764b40429fae).

  <a id="reading-method-capi_cd6e764b40429fae"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L65216)

  **Форма вызова [`spng_get_time`](../../docs/core_catalog/bindings/image.lm2#L65216):**

  ```lm2
  image.libspng\spng_get_time(input_ctx input_time)
  ```

  **Реализация C:** [spng.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5556)

  Источник: [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65209) · [spng.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-499) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65209)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_43883c54941048ea).

  <a id="reading-method-capi_43883c54941048ea"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L65007)

  **Форма вызова [`spng_set_exif`](../../docs/core_catalog/bindings/image.lm2#L65007):**

  ```lm2
  image.libspng\spng_set_exif(input_ctx input_exif)
  ```

  **Реализация C:** [spng.c:6025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6025)

  Источник: [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64994) · [spng.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-527) · [LMX adapter: image.lm2:64994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64994)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ef6e8b6578d40e63).

  <a id="reading-method-capi_ef6e8b6578d40e63"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L65025)

  **Форма вызова [`spng_set_hist`](../../docs/core_catalog/bindings/image.lm2#L65025):**

  ```lm2
  image.libspng\spng_set_hist(input_ctx input_hist)
  ```

  **Реализация C:** [spng.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5900)

  Источник: [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65012) · [spng.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-519) · [LMX adapter: image.lm2:65012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65012)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_432676ad50ad00a4).

  <a id="reading-method-capi_432676ad50ad00a4"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L65222)

  **Форма вызова [`spng_set_time`](../../docs/core_catalog/bindings/image.lm2#L65222):**

  ```lm2
  image.libspng\spng_set_time(input_ctx input_time)
  ```

  **Реализация C:** [spng.c:5958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5958)

  Источник: [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65209) · [spng.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-522) · [LMX adapter: image.lm2:65209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65209)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_0561429a0da53c52).

  <a id="reading-method-capi_0561429a0da53c52"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
