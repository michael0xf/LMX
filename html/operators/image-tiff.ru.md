# Изображения TIFF

Изображения TIFF — библиотека LibTIFF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\tiff`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTIFF | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76950) | Чтение и запись TIFF и вспомогательные преобразования цветовых пространств. |

## Содержание

- [Чтение изображений](#purpose-read)
- [Запись изображений](#purpose-write)
- [Каталоги, теги и метаданные](#purpose-directories)
- [Плитки, полосы и размеры](#purpose-tiles)
- [Цвета и преобразования](#purpose-colors)
- [Файлы, память и диагностика](#purpose-resources)

<a id="purpose-read"></a>
## Чтение изображений

TIFF можно читать построчно, полосами или плитками в зависимости от организации файла. Выберите соответствующую форму чтения и подготовьте буфер нужного размера; функции RGBA дополнительно выполняют преобразование представления.

<a id="family-read-whole"></a>
### Получение RGBA-изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл. |
| `TIFFReadRGBAImage*`: `arg2`, `arg3`, `arg4` | Ширина, высота и выходной массив из width × height пикселей RGBA, по одному uint32_t на пиксель. |
| `TIFFReadRGBAImage`: `arg5`; `TIFFReadRGBAImageOriented`: `arg5`, `arg6` | В обычном варианте arg5 останавливает чтение при ошибке. В Oriented arg5 выбирает ориентацию результата, arg6 включает остановку при ошибке. |
| `TIFFReadRGBAStrip*`: `arg2`, `arg3` | Начальная строка полосы и выходной массив её RGBA-пикселей. |
| `TIFFReadRGBATile*`: `arg2`, `arg3`, `arg4` | Колонка, строка начала плитки и выходной массив её RGBA-пикселей. |
| `stop_on_error` | В вариантах Ext включает остановку декодирования при первой ошибке. |

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L78294)

  Считайте указанное изображение в растр format ABGR. По умолчанию используйте нижнее левое начало координат для растра.

  **Форма вызова [`TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L78294):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [tif_getimage.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-659)

  Источник: [tif_getimage.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-655) · [tiffio.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:78281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78281)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ba6873cef6396084).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L78329)

  Считайте указанное изображение в растр format ABGR с учетом указанной ориентации.

  **Форма вызова [`TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L78329):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [tif_getimage.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-634)

  Источник: [tif_getimage.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-630) · [tiffio.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:78315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78315)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_863e3bba3696bc69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L78228)

  Считайте все данные из файла и преобразуйте их в форму RGBA. Если это последняя полоса, то она будет содержать только ту часть полосы, которая фактически находится в пространстве изображения. Результат организован снизу вверх.

  **Форма вызова [`TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L78228):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_4c9231f42126911b"></a>
  **Пример на LMX · `TIFFReadRGBAStrip`**

  Сверим ответ `TIFFReadRGBAStrip` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\tiff\libtiff\TIFFReadRGBAStrip(inputTIFF1 inputUint32T2 inputUint32T3)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_getimage.c:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3426)

  Источник: [tif_getimage.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3419) · [tiffio.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:78216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78216)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4c9231f42126911b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L78244)

  **Форма вызова [`TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L78244):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
  ```

  **Реализация C:** [tif_getimage.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3432)

  Источник: [tiffio.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:78233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78233) · [tif_getimage.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3432)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cd8b457c903fdcb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L78276)

  Считайте данные из файла целиком и преобразуйте их в форму RGBA. Возвращенные данные RGBA организованы снизу вверх по плитке и могут включать обнуленные области, если плитка выходит за пределы изображения.

  **Форма вызова [`TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L78276):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [tif_getimage.c:3501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3501)

  Источник: [tif_getimage.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3495) · [tiffio.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:78264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78264)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ff4e3f3b2ecfd4ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L78310)

  **Форма вызова [`TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L78310):**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
  ```

  **Реализация C:** [tif_getimage.c:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3507)

  Источник: [tiffio.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:78298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78298) · [tif_getimage.c:3507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8e58091c671188f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-tiles"></a>
### Чтение плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `tile`; `x`, `y`, `z`, `s` | Номер плитки либо координаты её начала и номер цветовой плоскости при раздельном хранении каналов. |
| `buf`, `size` | Выходная память и предел читаемых байтов. ReadEncodedTile декодирует плитку, ReadRawTile читает её сохранённые байты. |

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L78763)

  Возвращает ненулевое значение, если файл организован в виде плиток; ноль, если они организованы в виде полос.

  **Форма вызова [`TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L78763):**

  ```lm2
  image\tiff\libtiff\TIFFIsTiled(input_arg1)
  ```

  <a id="worked-capi_79772dcd77b41f63"></a>
  **Пример на LMX · `TIFFIsTiled`**

  Сохраним ответ `TIFFIsTiled` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0, flag := image\tiff\libtiff\TIFFIsTiled(inputTIFF1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [tif_open.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-866)

  Источник: [tif_open.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-862) · [tiffio.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-421) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_79772dcd77b41f63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L78128)

  Считайте фрагмент данных и распакуйте указанный объем в предоставленный пользователем buffer.

  **Форма вызова [`TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L78128):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
  ```

  **Реализация C:** [tif_read.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1039)

  Источник: [tif_read.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1035) · [tiffio.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78116)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_319fbd1a381ed05a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L78137)

  Считайте фрагмент данных из файла.

  **Форма вызова [`TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L78137):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
  ```

  **Реализация C:** [tif_read.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1260)

  Источник: [tif_read.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1257) · [tiffio.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78116)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f27dedd1d73e13c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L77802)

  Прочитайте и распакуйте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

  **Форма вызова [`TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L77802):**

  ```lm2
  image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  **Реализация C:** [tif_read.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1026)

  Источник: [tif_read.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1022) · [tiffio.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:77788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77788)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_84e6ffeda825c37a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-strips"></a>
### Чтение полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер полосы изображения. |
| `buf`, `size` | Выходной буфер и предел чтения в байтах. Encoded декодирует полосу, Raw возвращает сохранённые байты. |

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L78078)

  Считайте полосу данных и распакуйте указанный объем в предоставленный пользователем buffer.

  **Форма вызова [`TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L78078):**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
  ```

  **Реализация C:** [tif_read.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-570)

  Источник: [tif_read.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-566) · [tiffio.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:78066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78066)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4ca06bd01fc79f91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L78087)

  Прочитайте полосу данных из файла.

  **Форма вызова [`TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L78087):**

  ```lm2
  image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
  ```

  <a id="worked-capi_0a2a4603f90c33ba"></a>
  **Пример на LMX · `TIFFReadRawStrip`**

  Соберём входные данные для `TIFFReadRawStrip` в одном описании метода.

  ```lm2
  ReadTIFFReadRawStrip:
      tif :@image\tiff\libtiff\TIFF
      strip :uint32_t
      buf :@
      size :image\tiff\libtiff\tmsize_t
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFReadRawStrip(tif strip buf size)
  ```

  При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tif_read.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-775)

  Источник: [tif_read.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-772) · [tiffio.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:78066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78066)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0a2a4603f90c33ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-lines"></a>
### Строки и входные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Буфер одной декодированной строки, её номер и номер цветовой плоскости. Ёмкость строки рассчитывается через TIFFScanlineSize. |
| `bp`, `size` | Рабочий входной буфер TIFF и его ёмкость в байтах. |
| `strile`, `inbuf`, `insize`, `outbuf`, `outsize` | Номер полосы/плитки, её входные закодированные байты и выходной буфер декодирования; оба размера задаются в байтах. |

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L78623)

  Возвращает pointer на method чтения файла.

  **Форма вызова [`TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L78623):**

  ```lm2
  image\tiff\libtiff\TIFFGetReadProc(input_arg1)
  ```

  **Реализация C:** [tif_open.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-919)

  Источник: [tif_open.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-916) · [tiffio.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-427) · [Адаптер LMX: image.lm2:78617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78617)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cdc2701fa9b2720b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L78911)

  **Форма вызова [`TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L78911):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
  ```

  <a id="worked-capi_3d3392e9d73b2725"></a>
  **Пример на LMX · `TIFFRasterScanlineSize`**

  Соберём входные данные для `TIFFRasterScanlineSize` в одном описании метода.

  ```lm2
  ReadTIFFRasterScanlineSize:
      tif :@image\tiff\libtiff\TIFF
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFRasterScanlineSize(tif)
  ```

  При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tif_strip.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-409)

  Источник: [tiffio.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-400) · [Адаптер LMX: image.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3d3392e9d73b2725).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L78957)

  Возвращает количество byte, необходимое для хранения полной декодированной и упакованной растровой строки (в отличие от размера ввода-вывода, возвращаемого TIFFScanlineSize, который может быть меньше, если данные хранятся в отдельных плоскостях).

  **Форма вызова [`TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L78957):**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
  ```

  **Реализация C:** [tif_strip.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-391)

  Источник: [tif_strip.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-385) · [tiffio.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-399) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_11dfc8b0ba97efd3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L77751)

  Настройте buffer необработанных данных для подготовки к чтению полосы необработанных данных. Если buffer указан как ноль, то библиотека выделяет buffer соответствующего размера. В противном случае клиент должен гарантировать, что buffer достаточно велик для хранения любой отдельной полосы необработанных данных.

  **Форма вызова [`TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L77751):**

  ```lm2
  image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
  ```

  **Реализация C:** [tif_read.c:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1486)

  Источник: [tif_read.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1477) · [tiffio.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:77739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77739)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4ffc73dad62de61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L78188)

  Используйте предоставленный input buffer (inbuf, insize) и распакуйте его в (outbuf, outsize). Эта function заменяет использование TIFFReadEncodedStrip()/TIFFReadEncodedTile(), когда пользователь может предоставить buffer для входных данных, например, когда он хочет избежать чтения libtiff значений offset/счета строк из array [Strip|Tile][Offsets/ByteCounts]. Содержимое inbuf должно быть доступно для записи (если требуется перестановка bit). Возвращает 1 в случае успеха, 0 в противном случае.

  **Форма вызова [`TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L78188):**

  ```lm2
  image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
  ```

  **Реализация C:** [tif_read.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1661)

  Источник: [tif_read.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-1652) · [tiffio.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:78170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78170)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0aa823f358536136).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L77775)

  **Форма вызова [`TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L77775):**

  ```lm2
  image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
  ```

  **Реализация C:** [tif_read.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=ru#line-489)

  Источник: [tiffio.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:77764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77764)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_532880442c2a0dc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

  <a id="scenario-more_data_tiff_scanline"></a>
  **Прочитать строку пикселей TIFF**

  Запишем минимальный встроенный TIFF с двумя оттенками серого и прочитаем его строку пикселей. Размер строки запросим у декодера до чтения в фиксированный буфер.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_data_tiff_scanline.lm3"

  TiffScanline:
      return: int
      run:
          file :@Standard\File Standard\fopen("pixels.tif", "wb")
          Standard\assert(file != 0 && Standard\fwrite(@(TiffScanlineFixture\bytes[0]), 1, 124, file) = 124)
          Standard\assert(Standard\fclose(file) = 0)
          tiffImage :@image\tiff\libtiff\TIFF image\tiff\TIFFOpen("pixels.tif", "r")
          pixels :[2]uint8_t
          Standard\assert(tiffImage != 0 && image\tiff\TIFFScanlineSize(tiffImage) = 2)
          Standard\assert(image\tiff\TIFFReadScanline(tiffImage, @pixels[0], 0, 0) = 1)
          Standard\assert(pixels[0] = 0 && pixels[1] = 255)
          image\tiff\TIFFClose(tiffImage)
          Standard\assert(Standard\remove("pixels.tif") = 0)
          Standard\puts("TIFF grayscale row: 0, 255")
          return: 0
  ```

  Проверим, что строка занимает два байта и содержит чёрный 0 и белый 255. Закроем изображение и удалим временный файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.lm3&lang=ru&ref=main#line-1)

<a id="family-read-directory"></a>
### Выбор каталога для чтения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `diroff` | Смещение каталога в файле в байтах. Обычный TIFFReadDirectory переходит к следующему каталогу. |
| `infoarray` | Описание допустимых тегов пользовательского каталога. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77932)

  Считайте пользовательский каталог по произвольному offset. Код очень похож на TIFFReadDirectory().

  **Форма вызова [`TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77932):**

  ```lm2
  image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
  ```

  **Реализация C:** [tif_dirread.c:5374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5374)

  Источник: [tif_dirread.c:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5370) · [tiffio.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-393) · [Адаптер LMX: image.lm2:77922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77922)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4cde705b661748e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L78902)

  Считайте следующий каталог TIFF из файла и преобразуйте его во внутренний format. Читаем каталоги последовательно.

  **Форма вызова [`TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L78902):**

  ```lm2
  image\tiff\libtiff\TIFFReadDirectory(input_tif)
  ```

  <a id="worked-capi_e9f0444ab9f7c29e"></a>
  **Пример на LMX · `TIFFReadDirectory`**

  Сверим ответ `TIFFReadDirectory` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := image\tiff\libtiff\TIFFReadDirectory(tif), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_dirread.c:4328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-4328)

  Источник: [tif_dirread.c:4324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-4324) · [tiffio.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:78883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78883)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e9f0444ab9f7c29e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L77898)

  EXIF — это важный частный случай пользовательского IFD, поэтому у нас есть специальная function для его чтения.

  **Форма вызова [`TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L77898):**

  ```lm2
  image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
  ```

  **Реализация C:** [tif_dirread.c:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5560)

  Источник: [tif_dirread.c:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5556) · [tiffio.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-395) · [Адаптер LMX: image.lm2:77890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77890)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ec3b982d4dd93cb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L77905)

  --: EXIF-GPS Чтение пользовательского каталога как еще один частный случай пользовательского IFD.

  **Форма вызова [`TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L77905):**

  ```lm2
  image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
  ```

  **Реализация C:** [tif_dirread.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5568)

  Источник: [tif_dirread.c:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-5565) · [tiffio.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-396) · [Адаптер LMX: image.lm2:77890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77890)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f3a1383a41b42dc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-read-chromaticity"></a>
### Декодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Выходные координаты цветности u′ и v′. |
| `arg3` | Упакованный индекс цветности для декодирования. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/image.lm2#L78428)

  **Форма вызова [`uv_decode`](../../docs/core_catalog/bindings/image.lm2#L78428):**

  ```lm2
  image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_1487229d27c7dc59"></a>
  **Пример на LMX · `uv_decode`**

  Сверим ответ `uv_decode` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\tiff\libtiff\uv_decode(inputDouble1 inputDouble2 inputInt3)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_luv.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-993)

  Источник: [tiffio.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:78420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78420) · [tif_luv.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-993)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1487229d27c7dc59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-write"></a>
## Запись изображений

Перед записью задайте размеры, тип отсчётов и организацию данных через теги. Затем записывайте строки, полосы или плитки выбранного представления и завершите каталог изображения.

<a id="family-write-tiles"></a>
### Запись плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `tile`; `x`, `y`, `z`, `s` | Номер плитки либо координаты и номер цветовой плоскости. |
| `data`, `cc`; `buf` | Входная память и число байтов. WriteEncodedTile сжимает исходные отсчёты, WriteRawTile записывает уже закодированные байты; WriteTile принимает полную плитку отсчётов. |

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L78155)

  Закодируйте предоставленные данные и запишите их в указанную плитку. Должно быть место для данных. function ограничивает отдельные записи в плитку размером плитки, но не проверяет (и не может) проверить, что множественные записи в одну и ту же плитку не записывают больше данных, чем размер плитки.

  **Форма вызова [`TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L78155):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

  </details>

  **Реализация C:** [tif_write.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-448)

  Источник: [tif_write.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-436) · [tiffio.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:78141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78141)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_617db38a761fd4a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L78165)

  Запишите предоставленные данные в указанную полосу. Должно быть место для данных; мы не проверяем, перекрываются ли полосы!

  **Форма вызова [`TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L78165):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
  ```

  <a id="worked-capi_9c328cc646a8e45b"></a>
  **Пример на LMX · `TIFFWriteRawTile`**

  Соберём входные данные для `TIFFWriteRawTile` в одном описании метода.

  ```lm2
  ReadTIFFWriteRawTile:
      tif :@image\tiff\libtiff\TIFF
      tile :uint32_t
      data :@
      cc :image\tiff\libtiff\tmsize_t
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFWriteRawTile(tif tile data cc)
  ```

  При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: длина изображения должна быть установлена перед записью; этот интерфейс не поддерживает автоматическое увеличение изображения при каждой записи (как это делает TIFFWriteScanline).

  </details>

  **Реализация C:** [tif_write.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-567)

  Источник: [tif_write.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-558) · [tiffio.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:78141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78141)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9c328cc646a8e45b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L77813)

  Запишите и сжимайте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

  **Форма вызова [`TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L77813):**

  ```lm2
  image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
  ```

  **Реализация C:** [tif_write.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-421)

  Источник: [tif_write.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-417) · [tiffio.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:77788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77788)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_19ec7bf35183aa91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-strips"></a>
### Запись полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер записываемой полосы. |
| `data`, `cc` | Входная память и число байтов. Encoded сжимает исходные отсчёты, Raw записывает готовые закодированные данные. |

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L78103)

  Закодируйте предоставленные данные и запишите их в указанную полосу.

  **Форма вызова [`TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L78103):**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: длину изображения необходимо настроить перед записью.

  </details>

  **Реализация C:** [tif_write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-249)

  Источник: [tif_write.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-243) · [tiffio.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:78091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78091)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6b16e2d9fe14ac5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L78112)

  Запишите предоставленные данные в указанную полосу.

  **Форма вызова [`TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L78112):**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
  ```

  <a id="worked-capi_dcf0dd20aa8c5a8c"></a>
  **Пример на LMX · `TIFFWriteRawStrip`**

  Соберём входные данные для `TIFFWriteRawStrip` в одном описании метода.

  ```lm2
  ReadTIFFWriteRawStrip:
      tif :@image\tiff\libtiff\TIFF
      strip :uint32_t
      data :@
      cc :image\tiff\libtiff\tmsize_t
      return: image\tiff\libtiff\tmsize_t
      run:
          return: image\tiff\libtiff\TIFFWriteRawStrip(tif strip data cc)
  ```

  При вызове `run` получим значение типа `tmsize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: длину изображения необходимо настроить перед записью.

  </details>

  **Реализация C:** [tif_write.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-362)

  Источник: [tif_write.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-357) · [tiffio.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-581) · [Адаптер LMX: image.lm2:78091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78091)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dcf0dd20aa8c5a8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-lines"></a>
### Строки и выходные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Входные отсчёты строки, номер строки и цветовой плоскости. |
| `bp`, `size` | Рабочий выходной буфер TIFF и его ёмкость в байтах. |

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L78629)

  Возвращает pointer на method записи файла.

  **Форма вызова [`TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L78629):**

  ```lm2
  image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
  ```

  <a id="worked-capi_d7db1f3e93a3fddb"></a>
  **Пример на LMX · `TIFFGetWriteProc`**

  Соберём входные данные для `TIFFGetWriteProc` в одном описании метода.

  ```lm2
  ReadTIFFGetWriteProc:
      inputTIFF1 :@image\tiff\libtiff\TIFF
      return: image\tiff\libtiff\TIFFReadWriteProc
      run:
          return: image\tiff\libtiff\TIFFGetWriteProc(inputTIFF1)
  ```

  При вызове `run` получим значение типа `TIFFReadWriteProc`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tif_open.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-924)

  Источник: [tif_open.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-921) · [tiffio.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-428) · [Адаптер LMX: image.lm2:78617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78617)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d7db1f3e93a3fddb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L77759)

  Настройте buffer необработанных данных, используемый для кодирования.

  **Форма вызова [`TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L77759):**

  ```lm2
  image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
  ```

  **Реализация C:** [tif_write.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-713)

  Источник: [tif_write.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-710) · [tiffio.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-441) · [Адаптер LMX: image.lm2:77739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77739)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_96404151f108f5b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L77783)

  **Форма вызова [`TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L77783):**

  ```lm2
  image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
  ```

  **Реализация C:** [tif_write.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-47)

  Источник: [tiffio.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:77764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77764)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9ebf776d5177c96c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-directory"></a>
### Запись каталога изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл с подготовленным текущим каталогом. |
| `TIFFWriteCustomDirectory`: `arg2` | Выходное место для смещения записанного каталога в файле. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L78783)

  Аналогично TIFFWriteDirectory(), но если каталог уже был записан один раз, он перемещается в конец файла, если его размер изменился. Обратите внимание, что это приведет к потере ранее использованного пространства каталога.

  **Форма вызова [`TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L78783):**

  ```lm2
  image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dirwrite.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-482)

  Источник: [tif_dirwrite.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-476) · [tiffio.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5f569faf90aca047).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77851)

  **Форма вызова [`TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77851):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dirwrite.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-303)

  Источник: [tiffio.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-457) · [Адаптер LMX: image.lm2:77844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77844) · [tif_dirwrite.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-303)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4d69ea5273519ed3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L78795)

  Записать содержимое текущего каталога в указанный файл. Эта процедура не обрабатывает перезапись каталога с измененной дополнительной памятью.

  **Форма вызова [`TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L78795):**

  ```lm2
  image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
  ```

  <a id="worked-capi_a919531025ef3d06"></a>
  **Пример на LMX · `TIFFWriteDirectory`**

  Сверим ответ `TIFFWriteDirectory` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\tiff\libtiff\TIFFWriteDirectory(inputTIFF1)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_dirwrite.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-238)

  Источник: [tif_dirwrite.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-232) · [tiffio.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-456) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a919531025ef3d06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-finish"></a>
### Проверка записи и сброс данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `off` | Новое смещение записи в файле в байтах. |
| `TIFFWriteCheck`: `arg1`, `arg2`, `arg3` | TIFF-файл, признак записи плитками и имя модуля для диагностического сообщения. |

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L78889)

  Библиотека TIFF.

  **Форма вызова [`TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L78889):**

  ```lm2
  image\tiff\libtiff\TIFFFlush(input_tif)
  ```

  <a id="worked-capi_f6195af5dbe83e48"></a>
  **Пример на LMX · `TIFFFlush`**

  Сверим ответ `TIFFFlush` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := image\tiff\libtiff\TIFFFlush(tif), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_flush.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-30)

  Источник: [tif_flush.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-25) · [tiffio.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-386) · [Адаптер LMX: image.lm2:78883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78883)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f6195af5dbe83e48).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L78895)

  Сбросить буферизованные данные в файл.

  **Форма вызова [`TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L78895):**

  ```lm2
  image\tiff\libtiff\TIFFFlushData(input_tif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фрэнк Вармердам'2000: Я изменил это, чтобы возвращать 1, если TIFF_BEENWRITING не установлен, так что TIFFFlush() продолжит запись каталога.
  В документации говорится, что возврат 1 является индикатором ошибки, но отсутствие записи не является ошибкой.  Надеюсь, это не создаст проблем для других людей.

  </details>

  **Реализация C:** [tif_flush.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-146)

  Источник: [tif_flush.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-137) · [tiffio.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:78883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78883)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_559f8fa69fd607f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L77917)

  Установите текущее offset записи. Это следует использовать только для установки offset к известному предыдущему местоположению (очень осторожно) или к 0, чтобы следующая запись добавлялась в конец файла.

  **Форма вызова [`TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L77917):**

  ```lm2
  image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
  ```

  **Реализация C:** [tif_write.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-1022)

  Источник: [tif_write.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-1016) · [tiffio.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:77909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77909)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_faa83f12d3a96423).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L77707)

  Убедитесь, что файл доступен для записи и что информация о каталоге настроена правильно. При выполнении последнего мы также "freeze" состояние каталога, чтобы важная информация не менялась.

  **Форма вызова [`TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L77707):**

  ```lm2
  image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_write.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-641)

  Источник: [tif_write.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-635) · [tiffio.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:77696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77696)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8a2ec1a9c73af85f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-write-chromaticity"></a>
### Кодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Входные координаты цветности u′ и v′. |
| `arg3` | Режим квантования: SGILOGENCODE_NODITHER либо вариант с dithering. Метод возвращает упакованный индекс цветности. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/image.lm2#L77373)

  **Форма вызова [`uv_encode`](../../docs/core_catalog/bindings/image.lm2#L77373):**

  ```lm2
  image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_1d060f56690b4b9b"></a>
  **Пример на LMX · `uv_encode`**

  Сверим ответ `uv_encode` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\tiff\libtiff\uv_encode(inputDouble1 inputDouble2 inputInt3)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_luv.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-962)

  Источник: [tiffio.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:77365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77365) · [tif_luv.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1d060f56690b4b9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-directories"></a>
## Каталоги, теги и метаданные

Каталог TIFF содержит теги одного изображения и ссылки на его данные. Переход между каталогами выбирает другое изображение; операции с тегами читают и меняют его размеры, формат и дополнительные свойства.

<a id="family-directories-tags"></a>
### Чтение и изменение тегов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFField*`: `arg1` | Описание одного поля TIFF; для TIFFFieldWithName/WithTag вместо него передаётся открытый TIFF-файл. |
| `TIFFFieldWithName`: `arg2`; `TIFFFieldWithTag`: `arg2` | Имя или числовой код искомого тега. |
| `TIFFFindField`: `arg1`, `arg2`, `arg3` | TIFF-файл, код тега и тип его данных. |
| `tif`, `tag`; `TIFFSetField`/`TIFFUnsetField`/`TIFFVSetField`: `arg1`, `arg2` | TIFF-файл и код читаемого, записываемого или удаляемого тега. |
| `varargs`, `ap`; `TIFFVSetField`: `arg3` | Дополнительные значения тега или список аргументов. Для Get передаются выходные адреса; для Set — значения. Число и типы определяются тегом. |
| `TIFFMergeFieldInfo`: `arg1`, `arg2`, `arg3` | TIFF-файл, массив описаний пользовательских тегов и число описаний. |
| `TIFFSetTagExtender`: `arg1` | Обработчик, добавляющий определения тегов при открытии TIFF. |
| `TIFFAccessTagMethods`/`TIFFGetTagList*`: `arg1`; `tag_index` | TIFF-файл; tag_index выбирает запись в списке дополнительных тегов. |
| `opts`, `warn_about_unknown_tags` | Настройки открытия и включение предупреждений о неизвестных тегах. |

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L78806)

  * Это обеспечивает доступ для чтения/записи к TIFFTagMethods в structure TIFF * для кода приложения без предоставления доступа к частной * structure TIFF.

  **Форма вызова [`TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L78806):**

  ```lm2
  image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
  ```

  **Реализация C:** [tif_extension.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-58)

  Источник: [tif_extension.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-53) · [tiffio.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:78799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78799)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dca1c65fad6c17d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L79038)

  **Форма вызова [`TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L79038):**

  ```lm2
  image\tiff\libtiff\TIFFFieldDataType(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-959)

  Источник: [tiffio.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:79033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79033) · [tif_dirinfo.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-959)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5b670b232d17c9f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L79056)

  **Форма вызова [`TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L79056):**

  ```lm2
  image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-967)

  Источник: [tiffio.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-367) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051) · [tif_dirinfo.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_23a61b4e5c0db6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L79047)

  **Форма вызова [`TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L79047):**

  ```lm2
  image\tiff\libtiff\TIFFFieldName(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-957)

  Источник: [tiffio.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:79042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79042) · [tif_dirinfo.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-957)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_913e1579e5066dd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L79061)

  **Форма вызова [`TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L79061):**

  ```lm2
  image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-961)

  Источник: [tiffio.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051) · [tif_dirinfo.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-961)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8489bb758c25b9d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L79073)

  Возвращает размер parameter count функций TIFFSetField() и TIFFGetField(), а также, если это необходимо: 0=none, 2=uint16_t, 4=uint32_t

  **Форма вызова [`TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L79073):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-815)

  Источник: [tif_dirinfo.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-811) · [tiffio.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-364) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5230f1cf4da420d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L79081)

  Возвращает размер внутренней памяти TIFFSetGetFieldType в byte. TIFFSetField() и TIFFGetField() должны предоставить соответствующий parameter. Заменяет внутренние function _TIFFDataSize() и _TIFFSetGetFieldSize() на доступную теперь внешнюю function TIFFFieldSetGetSize().

  **Форма вызова [`TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L79081):**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-731)

  Источник: [tif_dirinfo.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-725) · [tiffio.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-362) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e14f409ed493cebb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L79095)

  **Форма вызова [`TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L79095):**

  ```lm2
  image\tiff\libtiff\TIFFFieldTag(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-955)

  Источник: [tiffio.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:79090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79090) · [tif_dirinfo.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-955)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a32cf226c4f86d2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L77660)

  **Форма вызова [`TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L77660):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dirinfo.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-944)

  Источник: [tiffio.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-353) · [Адаптер LMX: image.lm2:77653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77653) · [tif_dirinfo.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2fc87dccb6479729).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L77956)

  **Форма вызова [`TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L77956):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dirinfo.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-933)

  Источник: [tiffio.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-352) · [Адаптер LMX: image.lm2:77949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77949) · [tif_dirinfo.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1945b6f1842bfd18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L78061)

  **Форма вызова [`TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L78061):**

  ```lm2
  image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_dirinfo.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-881)

  Источник: [tiffio.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:78052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78052) · [tif_dirinfo.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-881)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_bf185ab1a2612a30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1)

  **Форма вызова `TIFFGetField`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_dir.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1607)

  Источник: [tiffio.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-388) · [Описание LMX: knowledge_extra_libtiff.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-123)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2b008a5394fb44b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce)

  **Форма вызова `TIFFGetFieldDefaulted`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_aux.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-477)

  Источник: [tiffio.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-390) · [Описание LMX: knowledge_extra_libtiff.lmx:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-124)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4fcd502ccb905ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L78733)

  * Материалы, связанные с обработкой тегов и созданием пользовательских тегов.

  **Форма вызова [`TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L78733):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
  ```

  <a id="worked-capi_1b9d32b0a518e2f2"></a>
  **Пример на LMX · `TIFFGetTagListCount`**

  Сравним результат `TIFFGetTagListCount` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := image\tiff\libtiff\TIFFGetTagListCount(inputTIFF1)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека TIFF.

  Различные процедуры поддерживают внешнее расширение набора тегов и другие возможности расширения приложения.

  </details>

  **Реализация C:** [tif_extension.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-34)

  Источник: [tif_extension.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-25) · [tiffio.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-335) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1b9d32b0a518e2f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L77691)

  **Форма вызова [`TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L77691):**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
  ```

  **Реализация C:** [tif_extension.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-42)

  Источник: [tiffio.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-339) · [Адаптер LMX: image.lm2:77684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77684) · [tif_extension.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6e8a6abc74f90ea2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L77625)

  **Форма вызова [`TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L77625):**

  ```lm2
  image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_dirinfo.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-1244)

  Источник: [tiffio.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-666) · [Адаптер LMX: image.lm2:77616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77616) · [tif_dirinfo.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-1244)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ecc289faeb7dc23e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L77508)

  Должно ли выдаваться предупреждение при обнаружении неизвестного тега. По умолчанию — FALSE, поскольку libtiff 4.7.1.

  **Форма вызова [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L77508):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
  ```

  **Реализация C:** [tif_open.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-115)

  Источник: [tif_open.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-112) · [tiffio.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:77501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77501)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a6bef27d58dc8fcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a)

  **Форма вызова `TIFFSetField`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_dir.c:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1167)

  Источник: [tiffio.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-453) · [Описание LMX: knowledge_extra_libtiff.lmx:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-207) · [tif_dir.c:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ab3690704a5f8f8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L77230)

  **Форма вызова [`TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L77230):**

  ```lm2
  image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1716)

  Источник: [tiffio.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:77225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77225) · [tif_dir.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1716)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0e36a2e402132539).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L77945)

  Очистите содержимое field во внутренней structure.

  **Форма вызова [`TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L77945):**

  ```lm2
  image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dir.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1181)

  Источник: [tif_dir.c:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1178) · [tiffio.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:77937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77937)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_80116722000e87e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L78393)

  Как TIFFGetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

  **Форма вызова [`TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L78393):**

  ```lm2
  image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
  ```

  **Реализация C:** [tif_dir.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1624)

  Источник: [tif_dir.c:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1618) · [tiffio.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:78382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6e9f2e354f94add4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L78401)

  Аналогично TIFFGetField, но возвращает любое значение по умолчанию, если тег отсутствует в каталоге.

  **Форма вызова [`TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L78401):**

  ```lm2
  image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: Мы используем значение в каталоге, а не явные значения, поэтому значения по умолчанию существуют только в одном месте в библиотеке — в TIFFDefaultDirectory.

  </details>

  **Реализация C:** [tif_aux.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-308)

  Источник: [tif_aux.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=ru#line-300) · [tiffio.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-391) · [Адаптер LMX: image.lm2:78382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c10f304ef092d5dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L78378)

  Подобно TIFFSetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

  **Форма вызова [`TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L78378):**

  ```lm2
  image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_dir.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1226)

  Источник: [tif_dir.c:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1220) · [tiffio.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:78367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78367)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e0de4c18a277a747).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L79066)

  **Форма вызова [`TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L79066):**

  ```lm2
  image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-963)

  Источник: [tiffio.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051) · [tif_dirinfo.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-963)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0c2100868675643c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L79086)

  **Форма вызова [`TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L79086):**

  ```lm2
  image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
  ```

  **Реализация C:** [tif_dirinfo.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-965)

  Источник: [tiffio.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-360) · [Адаптер LMX: image.lm2:79051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79051) · [tif_dirinfo.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-965)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_08a1474bca012659).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-directories-directories"></a>
### Переходы и устройство каталогов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `TIFFSetDirectory`/`TIFFUnlinkDirectory`: `arg2` | Номер выбираемого/удаляемого каталога. |
| `TIFFSetSubDirectory`: `arg2` | Байтовое смещение выбираемого каталога. |
| `TIFFCreateCustomDirectory`: `arg2` | Описание тегов создаваемого пользовательского каталога. |
| `TIFFPrintDirectory`: `arg2`, `arg3` | Выходной поток и флаги состава печатаемой информации. |
| `strile`, `pbErr` | Номер полосы/плитки для запроса её смещения и выходной признак ошибки. |

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L78681)

  Подобно TIFFWriteDirectory(), записывает каталог, но оставляет все structure данных в memory, чтобы их можно было записать снова. Это сделает частично записанный файл TIFF доступным для чтения до его успешного завершения/закрытия.

  **Форма вызова [`TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L78681):**

  ```lm2
  image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dirwrite.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-292)

  Источник: [tif_dirwrite.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-286) · [tiffio.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5ee4b887845d9bf6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77825)

  **Форма вызова [`TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L77825):**

  ```lm2
  image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dir.c:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1742)

  Источник: [tiffio.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:77818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77818) · [tif_dir.c:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1742)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6bf1c0aec1268038).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L78687)

  Настройка нового каталога. Должны ли мы автоматически вызывать TIFFWriteDirectory(), если текущий грязный?

  **Форма вызова [`TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L78687):**

  ```lm2
  image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вновь созданный каталог не будет существовать в файле до тех пор, пока не будет вызвана TIFFWriteDirectory(), TIFFFlush() или TIFFClose().

  </details>

  **Реализация C:** [tif_dir.c:1730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1730)

  Источник: [tif_dir.c:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1723) · [tiffio.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-445) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_23b071c619d9eab0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L78692)

  **Форма вызова [`TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L78692):**

  ```lm2
  image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1767)

  Источник: [tiffio.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673) · [tif_dir.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1767)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5a11271476b2fbd4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L78698)

  Создает каталог EXIF GPS custom.

  **Форма вызова [`TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L78698):**

  ```lm2
  image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1777)

  Источник: [tif_dir.c:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1774) · [tiffio.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_38b3ee78405a08cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L78870)

  Возвращает offset файла текущего каталога.

  **Форма вызова [`TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L78870):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2260)

  Источник: [tif_dir.c:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2257) · [tiffio.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-437) · [Адаптер LMX: image.lm2:78864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78864)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_20a04f8ee4e0230f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L78816)

  Возвращает index текущего каталога.

  **Форма вызова [`TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L78816):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
  ```

  **Реализация C:** [tif_open.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-876)

  Источник: [tif_open.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-873) · [tiffio.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-435) · [Адаптер LMX: image.lm2:78810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78810)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_868688993e9bc2fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L78879)

  Освободите storage, связанное с каталогом.

  **Форма вызова [`TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L78879):**

  ```lm2
  image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1659)

  Источник: [tif_dir.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-1656) · [tiffio.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78874)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8689ece2a64e6379).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L78024)

  Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

  **Форма вызова [`TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L78024):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
  ```

  <a id="worked-capi_7875a8ce1a075a56"></a>
  **Пример на LMX · `TIFFGetStrileOffset`**

  Сверим ответ `TIFFGetStrileOffset` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint64_t image\tiff\libtiff\TIFFGetStrileOffset(tif strile)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tif_dirread.c:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8507)

  Источник: [tif_dirread.c:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8505) · [tiffio.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:78009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78009)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7875a8ce1a075a56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L78211)

  Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

  **Форма вызова [`TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L78211):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
  ```

  **Реализация C:** [tif_dirread.c:8514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8514)

  Источник: [tif_dirread.c:8512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8512) · [tiffio.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:78193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78193)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4d8378c3f655c3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L78775)

  Возвращает указание того, находимся ли мы в последнем каталоге файла.

  **Форма вызова [`TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L78775):**

  ```lm2
  image\tiff\libtiff\TIFFLastDirectory(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2266)

  Источник: [tif_dir.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2262) · [tiffio.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-449) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_86ece1600e0f5b9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L77721)

  Распечатайте содержимое текущего каталога в указанный файловый stream stdio.

  **Форма вызова [`TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L77721):**

  ```lm2
  image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_print.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-248)

  Источник: [tif_print.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=ru#line-244) · [tiffio.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:77712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77712)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f9e78e8d853eec90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L77864)

  Установите n-й каталог в качестве текущего каталога. NB: Номера каталогов начинаются с 0.

  **Форма вызова [`TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L77864):**

  ```lm2
  image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dir.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2094)

  Источник: [tif_dir.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2090) · [tiffio.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:77856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77856)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ab883e94cc4792b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L78415)

  Установите текущий каталог как каталог, расположенный по указанному offset файла. Этот интерфейс используется в основном для доступа к каталогам, связанным с тегом SubIFD (например, миниатюрам изображений).

  **Форма вызова [`TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L78415):**

  ```lm2
  image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dir.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2190)

  Источник: [tif_dir.c:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2184) · [tiffio.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:78406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78406)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f7611985755f4d20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L77872)

  Отсоедините указанный каталог от цепочки каталогов. Примечание. Первый каталог начинается с номера dirn=1. Это отличается от TIFFSetDirectory(), где первый каталог начинается с нуля.

  **Форма вызова [`TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L77872):**

  ```lm2
  image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_dir.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2274)

  Источник: [tif_dir.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2268) · [tiffio.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:77856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77856)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8eda840c1ac7f599).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-directories-striles"></a>
### Таблицы полос и плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strile`, `pbErr` | Номер полосы/плитки и выходной признак ошибки при чтении её размера. Методы Defer/Force управляют моментом записи таблиц для данного TIFF. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L78707)

  Это расширенная function записи, которую необходимо использовать в определенной последовательности и обычно вместе с TIFFForceStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — изменить расположение array [Strip/Tile][Offsets/ByteCounts] в файле. Точнее, при вызове TIFFWriteCheck() записи тегов для этих array будут записаны с type = count = offset = 0 в качестве временного значения.

  **Форма вызова [`TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L78707):**

  ```lm2
  image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его эффект действителен только для текущего каталога и до первого вызова TIFFWriteDirectory() и будет сброшен при смене каталога.

  Типичная последовательность вызовов:
  TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif): создать array в конце файла

  Возвращает 1 в случае успеха и 0 в противном случае.

  </details>

  **Реализация C:** [tif_dirwrite.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-268)

  Источник: [tif_dirwrite.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=ru#line-243) · [tiffio.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3f451298305ee3fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L78721)

  Это расширенная function записи, которую необходимо использовать в определенной последовательности и вместе с TIFFDeferStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — принудительно записать array [Strip/Tile][Offsets/ByteCounts] в конец файла, когда они еще не были перезаписаны.

  **Форма вызова [`TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L78721):**

  ```lm2
  image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Типичная последовательность вызовов:
  TIFFOpen() [ TIFFCreateDirectory(tif) ] Установить field с вызовами TIFFSetField(tif, ...) TIFFDeferStrileArrayWriting(tif) TIFFWriteCheck(tif, ...) TIFFWriteDirectory(tif) ... потенциально создать другие каталоги и вернуться в указанный выше каталог TIFFForceStrileArrayWriting(tif)

  Возвращает 1 в случае успеха и 0 в противном случае.

  </details>

  **Реализация C:** [tif_flush.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-76)

  Источник: [tif_flush.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=ru#line-57) · [tiffio.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b15fa1d0e83e876a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L78017)

  Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

  **Форма вызова [`TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L78017):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
  ```

  <a id="worked-capi_415a7315472816f7"></a>
  **Пример на LMX · `TIFFGetStrileByteCount`**

  Сравним результат `TIFFGetStrileByteCount` с порогом 16, включая саму границу.

  ```lm2
  measured :uint64_t image\tiff\libtiff\TIFFGetStrileByteCount(tif strile)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tif_dirread.c:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8524)

  Источник: [tif_dirread.c:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8522) · [tiffio.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:78009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78009)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_415a7315472816f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L78203)

  Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

  **Форма вызова [`TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L78203):**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
  ```

  **Реализация C:** [tif_dirread.c:8531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8531)

  Источник: [tif_dirread.c:8529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=ru#line-8529) · [tiffio.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:78193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78193)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4f686f54d79ca21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-tiles"></a>
## Плитки, полосы и размеры

Полоса покрывает последовательные строки, плитка — прямоугольную область. Размеры буферов и номер части вычисляйте по текущим тегам изображения; варианты размера с суффиксом 64 возвращают 64-битную величину.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `x`, `y`, `z`, `s` | Координаты плитки и номер цветовой плоскости. |
| `TIFFComputeStrip`: `arg2`, `arg3` | Номер строки и цветовой плоскости для вычисления номера полосы. |
| `TIFFDefaultTileSize`: `arg2`, `arg3` | Изменяемые ширина и высота плитки: метод приводит предложенные размеры к подходящим значениям. |
| `request`, `nrows`, `strip` | Желаемый размер полосы в строках, число строк для расчёта объёма либо номер уже записанной полосы. Методы Size возвращают требуемое число байтов. |

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L78346)

  Проверьте координату (x,y,z,s) по границам изображения.

  **Форма вызова [`TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L78346):**

  ```lm2
  image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
  ```

  **Реализация C:** [tif_tile.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-109)

  Источник: [tif_tile.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-105) · [tiffio.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:78334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d7d9a70488e0fc69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L78259)

  Вычислите, в какой полосе находится значение (строка, выборка).

  **Форма вызова [`TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L78259):**

  ```lm2
  image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_strip.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-35)

  Источник: [tif_strip.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-32) · [tiffio.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:78249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78249)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_843d1824801f5d1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L78362)

  Вычислите, в какой плитке находится значение (x,y,z,s).

  **Форма вызова [`TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L78362):**

  ```lm2
  image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
  ```

  **Реализация C:** [tif_tile.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-35)

  Источник: [tif_tile.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-32) · [tiffio.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:78350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78350)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e7ff8f0f575ff3c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L78842)

  Возвращает текущую строку, читаемую/записываемую.

  **Форма вызова [`TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L78842):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentRow(input_arg1)
  ```

  **Реализация C:** [tif_open.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-871)

  Источник: [tif_open.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-868) · [tiffio.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:78836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78836)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7887e78c9af88c88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L78848)

  Возвратная токовая полоса.

  **Форма вызова [`TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L78848):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
  ```

  **Реализация C:** [tif_open.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-881)

  Источник: [tif_open.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-878) · [tiffio.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:78836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78836)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_30d158839436359e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L78941)

  Вернуть текущую плитку.

  **Форма вызова [`TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L78941):**

  ```lm2
  image\tiff\libtiff\TIFFCurrentTile(input_tif)
  ```

  **Реализация C:** [tif_open.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-886)

  Источник: [tif_open.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-883) · [tiffio.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-439) · [Адаптер LMX: image.lm2:78935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78935)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_271b4d4a42e5ff5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L78005)

  Вычислите размер полосы по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то размер полосы выбираем согласно определенной эвристике.

  **Форма вызова [`TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L78005):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
  ```

  **Реализация C:** [tif_strip.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-252)

  Источник: [tif_strip.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-246) · [tiffio.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:77996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77996)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7f9680242e78a362).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L77839)

  Вычислите размер плитки по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то мы выбираем размер согласно определенной эвристике.

  **Форма вызова [`TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L77839):**

  ```lm2
  image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_tile.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-260)

  Источник: [tif_tile.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-254) · [tiffio.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-414) · [Адаптер LMX: image.lm2:77830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77830)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b1cf2f88c39b7d4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L78649)

  Возвращает pointer на method запроса размера файла.

  **Форма вызова [`TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L78649):**

  ```lm2
  image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
  ```

  **Реализация C:** [tif_open.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-939)

  Источник: [tif_open.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-936) · [tiffio.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-431) · [Адаптер LMX: image.lm2:78643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78643)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_792bd1bd025a65c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L78822)

  Подсчитайте количество каталогов в файле.

  **Форма вызова [`TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L78822):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
  ```

  **Реализация C:** [tif_dir.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2069)

  Источник: [tif_dir.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=ru#line-2066) · [tiffio.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:78810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78810)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c3255f8fc70ac1b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L78854)

  Вычислите, сколько полосок в изображении.

  **Форма вызова [`TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L78854):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
  ```

  **Реализация C:** [tif_strip.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-76)

  Источник: [tif_strip.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-73) · [tiffio.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:78836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78836)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d4b9df1ecb67ba36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L78860)

  Вычислите, сколько плиток в изображении.

  **Форма вызова [`TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L78860):**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
  ```

  **Реализация C:** [tif_tile.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-146)

  Источник: [tif_tile.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-143) · [tiffio.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:78836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78836)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_fe0f060a176adfa4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L78035)

  **Форма вызова [`TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L78035):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
  ```

  **Реализация C:** [tif_strip.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-202)

  Источник: [tiffio.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-404) · [Адаптер LMX: image.lm2:78028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78028)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3eac30a68537a58c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L78047)

  Вычислите # byte в необработанной полосе.

  **Форма вызова [`TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L78047):**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
  ```

  **Реализация C:** [tif_strip.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-187)

  Источник: [tif_strip.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-184) · [tiffio.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:78039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78039)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_953253e1220d3ca5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L78916)

  **Форма вызова [`TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L78916):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize(input_tif)
  ```

  **Реализация C:** [tif_strip.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-377)

  Источник: [tiffio.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_041f379714864404).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L78966)

  Возвращает количество byte для чтения/записи при вызове одной из процедур ввода-вывода, ориентированных на строку сканирования. Обратите внимание, что это число может быть 1/выборок на пиксель, если данные хранятся в виде отдельных плоскостей. ScanlineSize в случае YCbCrSubsampling определяется как размер полосы, разделенный на высоту полосы, т. е. размер пакета вертикальных строк подвыборки, разделенный на вертикальную подвыборку. Таким образом, это должно иметь смысл при умножении на кратное значение вертикальной подвыборки.

  **Форма вызова [`TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L78966):**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize64(input_tif)
  ```

  **Реализация C:** [tif_strip.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-291)

  Источник: [tif_strip.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-281) · [tiffio.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1a6ec3c9113a2c9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L78788)

  **Форма вызова [`TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L78788):**

  ```lm2
  image\tiff\libtiff\TIFFSetupStrips(input_arg1)
  ```

  **Реализация C:** [tif_write.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=ru#line-587)

  Источник: [tiffio.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0a27f26c3b2c3576).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L78921)

  **Форма вызова [`TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L78921):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize(input_tif)
  ```

  **Реализация C:** [tif_strip.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-238)

  Источник: [tiffio.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_41e4d8a19c0c0dc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L78972)

  Вычислите # byte в полосе (выровненной по строкам).

  **Форма вызова [`TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L78972):**

  ```lm2
  image\tiff\libtiff\TIFFStripSize64(input_tif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: если RowsPerStrip больше, чем записанное ImageLength, размер полосы усекается, чтобы отразить фактическое пространство, необходимое для хранения полосы.

  </details>

  **Реализация C:** [tif_strip.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-230)

  Источник: [tif_strip.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-222) · [tiffio.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-401) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_aae128034e23d557).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L78926)

  **Форма вызова [`TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L78926):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize(input_tif)
  ```

  **Реализация C:** [tif_tile.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-215)

  Источник: [tiffio.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-408) · [Адаптер LMX: image.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8b7337419c298b30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L78978)

  Вычислите # byte в каждой строке плитки.

  **Форма вызова [`TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L78978):**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize64(input_tif)
  ```

  **Реализация C:** [tif_tile.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-178)

  Источник: [tif_tile.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-175) · [tiffio.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-407) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8196b5263367e9b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L78931)

  **Форма вызова [`TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L78931):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize(input_tif)
  ```

  **Реализация C:** [tif_tile.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-246)

  Источник: [tiffio.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f3d03e38144f0933).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L78984)

  Вычислите # byte в плитке, выровненной по строкам.

  **Форма вызова [`TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L78984):**

  ```lm2
  image\tiff\libtiff\TIFFTileSize64(input_tif)
  ```

  <a id="worked-capi_1f5dab2d7c1602eb"></a>
  **Пример на LMX · `TIFFTileSize64`**

  Сравним результат `TIFFTileSize64` с порогом 16, включая саму границу.

  ```lm2
  measured :uint64_t image\tiff\libtiff\TIFFTileSize64(tif)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tif_tile.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-242)

  Источник: [tif_tile.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-239) · [tiffio.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1f5dab2d7c1602eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L77967)

  **Форма вызова [`TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L77967):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
  ```

  **Реализация C:** [tif_strip.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-176)

  Источник: [tiffio.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:77960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77960)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_58e8ca0381008125).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L77985)

  Вычислите # byte в полосе переменной высоты с выравниванием по строкам.

  **Форма вызова [`TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L77985):**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
  ```

  **Реализация C:** [tif_strip.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-171)

  Источник: [tif_strip.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=ru#line-168) · [tiffio.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-405) · [Адаптер LMX: image.lm2:77977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77977)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ca5bede6ba017b51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L77973)

  **Форма вызова [`TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L77973):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
  ```

  **Реализация C:** [tif_tile.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-231)

  Источник: [tiffio.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:77960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77960)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c80a3d2af5e14b65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L77992)

  Вычислите # byte в плитке переменной длины с выравниванием по строкам.

  **Форма вызова [`TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L77992):**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
  ```

  **Реализация C:** [tif_tile.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-226)

  Источник: [tif_tile.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=ru#line-223) · [tiffio.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:77977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77977)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c8578504c8149dad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="purpose-colors"></a>
## Цвета и преобразования

Цветовые помощники переводят отсчёты между представлениями TIFF: RGB, YCbCr, CIELab и LogL/LogLuv. Параметры преобразования должны соответствовать тегам и типу исходных отсчётов.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFCIELabToRGBInit`: `arg1`, `arg2`, `arg3` | Подготавливаемый контекст CIELab, описание дисплея и XYZ опорного белого. |
| `TIFFCIELabToXYZ`: `arg1`…`arg7` | Контекст; входные L, a, b; выходные X, Y, Z. |
| `TIFFXYZToRGB`: `arg1`…`arg7` | Контекст; входные X, Y, Z; выходные r, g, b. |
| `TIFFYCbCrToRGBInit`: `arg1`, `arg2`, `arg3` | Контекст YCbCr, коэффициенты яркости и опорные уровни чёрного/белого. |
| `TIFFYCbCrtoRGB`: `arg1`…`arg7` | Контекст; входные Y, Cb, Cr; выходные r, g, b. |
| `XYZtoRGB24`: `arg1`, `arg2` | Входной массив XYZ и выходной RGB из трёх байтов. |
| `TIFFRGBAImageBegin`: `arg1`…`arg4`; `TIFFRGBAImageOK`: `arg1`, `arg2` | Begin принимает контекст RGBA, TIFF-файл, флаг остановки при ошибке и буфер сообщения на 1024 байта. OK принимает TIFF-файл и такой же буфер сообщения. |
| `TIFFRGBAImageGet`: `arg1`…`arg4`; `TIFFRGBAImageEnd`: `arg1` | Get получает контекст, выходной массив пикселей, ширину и высоту. End завершает работу с контекстом. |
| `cp`, `dp`, `fp`, `lp`, `wp`, `tp`, `n`; `TIFFSwab*`: `arg1` | Изменяемая память и число элементов: ReverseBits обращает биты каждого байта; Swab меняет порядок байтов элементов, включая трёхбайтовые элементы у Triples. Одиночный Swab получает адрес одного значения. |
| `LogL10fromY`/`LogL16fromY`: `arg1`, `arg2`; `LogL*toY`: `arg1` | FromY принимает яркость Y и режим quantization/dithering; ToY принимает упакованное LogL-значение и возвращает яркость. |
| `LogLuv*fromXYZ`: `arg1`, `arg2`; `LogLuv*toXYZ`: `arg1`, `arg2` | FromXYZ принимает массив XYZ и режим quantization/dithering, возвращая упакованный цвет. ToXYZ принимает упакованный цвет и записывает выходной массив XYZ. |

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L77452)

  Выделите structure состояний преобразования и создайте таблицы look_up для преобразований Yr,Yb,Yg <=> r,g,b.

  **Форма вызова [`TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L77452):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_color.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-135)

  Источник: [tif_color.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-131) · [tiffio.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:77442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77442)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2a83eef3b8fde6e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L77471)

  Преобразование значения цвета из пространства CIE L*a*b* 1976 в CIE XYZ..

  **Форма вызова [`TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L77471):**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [tif_color.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-43)

  Источник: [tif_color.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-40) · [tiffio.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:77457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77457)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_600338a7ca3e5721).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L77552)

  **Форма вызова [`TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L77552):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [tif_getimage.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-311)

  Источник: [tiffio.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:77541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77541) · [tif_getimage.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-311)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_42836e305fd73d7b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L79028)

  **Форма вызова [`TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L79028):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
  ```

  **Реализация C:** [tif_getimage.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-254)

  Источник: [tiffio.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:79024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79024) · [tif_getimage.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2372a73a4af01b09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L77567)

  **Форма вызова [`TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L77567):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [tif_getimage.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-590)

  Источник: [tiffio.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:77557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77557) · [tif_getimage.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-590)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_327d51e00922fa33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L77611)

  **Форма вызова [`TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L77611):**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_getimage.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-84)

  Источник: [tiffio.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:77604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77604) · [tif_getimage.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c3b86d9dcf1f64f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L78523)

  **Форма вызова [`TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L78523):**

  ```lm2
  image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
  ```

  **Реализация C:** [tif_swab.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-310)

  Источник: [tiffio.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:78517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78517)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_141fc35b342c54e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L78439)

  **Форма вызова [`TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L78439):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
  ```

  **Реализация C:** [tif_swab.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-222)

  Источник: [tiffio.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:78433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78433)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c75172a049f460f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L78479)

  **Форма вызова [`TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L78479):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
  ```

  **Реализация C:** [tif_swab.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-180)

  Источник: [tiffio.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:78473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78473)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_484c1f4b618834e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L78501)

  **Форма вызова [`TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L78501):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
  ```

  **Реализация C:** [tif_swab.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-117)

  Источник: [tiffio.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:78495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78495)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e4ee8b9e92d256d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L78512)

  **Форма вызова [`TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L78512):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
  ```

  **Реализация C:** [tif_swab.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-138)

  Источник: [tiffio.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78506)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_516882ab55283a80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L78490)

  **Форма вызова [`TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L78490):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
  ```

  **Реализация C:** [tif_swab.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-81)

  Источник: [tiffio.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:78484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9d52ebecbf3326b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L78533)

  **Форма вызова [`TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L78533):**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
  ```

  **Реализация C:** [tif_swab.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-99)

  Источник: [tiffio.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:78527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78527) · [tif_swab.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-99)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_227d656ebd7432f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L79104)

  **Форма вызова [`TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L79104):**

  ```lm2
  image\tiff\libtiff\TIFFSwabDouble(input_arg1)
  ```

  **Реализация C:** [tif_swab.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-201)

  Источник: [tiffio.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:79100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79100) · [tif_swab.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cf72dd17e4edf009).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L79113)

  **Форма вызова [`TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L79113):**

  ```lm2
  image\tiff\libtiff\TIFFSwabFloat(input_arg1)
  ```

  **Реализация C:** [tif_swab.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-165)

  Источник: [tiffio.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:79109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79109) · [tif_swab.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e2b5499b719023a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L79132)

  **Форма вызова [`TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L79132):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong(input_arg1)
  ```

  **Реализация C:** [tif_swab.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-45)

  Источник: [tiffio.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79128) · [tif_swab.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0b8054fd0565a9de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L79141)

  **Форма вызова [`TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L79141):**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong8(input_arg1)
  ```

  **Реализация C:** [tif_swab.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-60)

  Источник: [tiffio.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:79137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79137) · [tif_swab.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4173a3c9b4de31e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L79123)

  TIFF Поддержка замены bit и byte библиотеки.

  **Форма вызова [`TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L79123):**

  ```lm2
  image\tiff\libtiff\TIFFSwabShort(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  XXX Предположим, короткие = 16-bit и длинные = 32-bit XXX.

  </details>

  **Реализация C:** [tif_swab.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-33)

  Источник: [tif_swab.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-25) · [tiffio.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-591) · [Адаптер LMX: image.lm2:79118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_734fa8948d2118f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L77437)

  Преобразуйте значение цвета из пространства XYZ в RGB.

  **Форма вызова [`TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L77437):**

  ```lm2
  image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [tif_color.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-89)

  Источник: [tif_color.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-86) · [tiffio.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-641) · [Адаптер LMX: image.lm2:77424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77424)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b89f3b03741355b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L77581)

  Инициализируйте таблицы преобразования YCbCr->RGB. Преобразование производится согласно спецификации 6.0:

  **Форма вызова [`TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L77581):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  R = Y + Cr*(2 - 2*LumaRed) B = Y + Cb*(2 - 2*LumaBlue) G = Y
  - LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
  - LumaRed*Cr*(2-2*LumaRed)/LumaGreen

  Чтобы избежать арифметики с плавающей запятой, дробные константы, выходящие из уравнений, представлены в виде значений с фиксированной запятой в диапазоне 0...2^16.  Мы также устраняем умножения, предварительно вычисляя возможные значения, индексированные Cb и Cr (в этом коде предполагается, что преобразование выполняется для выборок bit 8).

  </details>

  **Реализация C:** [tif_color.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-251)

  Источник: [tif_color.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-235) · [tiffio.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:77572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77572)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_64f7e6315e64ab2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L77599)

  **Форма вызова [`TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L77599):**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [tif_color.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-199)

  Источник: [tiffio.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:77586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77586) · [tif_color.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_03f7623eee27e85d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L78468)

  **Форма вызова [`XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L78468):**

  ```lm2
  image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-858)

  Источник: [tiffio.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:78462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78462) · [tif_luv.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-858)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_34f84cf4f4f0c972).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L77385)

  **Форма вызова [`LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L77385):**

  ```lm2
  image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-888)

  Источник: [tiffio.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:77378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77378) · [tif_luv.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-888)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_eeec952f04222238).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L77261)

  **Пример LMX:**

  ```lm2
  image\tiff\libtiff\LogL10toY(0)
  ```

  Ожидаемый результат — `0.0`.

  **Форма вызова [`LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L77261):**

  ```lm2
  image\tiff\libtiff\LogL10toY(input_arg1)
  ```

  **Реализация C:** [tif_luv.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-878)

  Источник: [tiffio.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:77256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77256) · [tif_luv.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-878)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a5bc24f63861b7ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L77391)

  **Форма вызова [`LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L77391):**

  ```lm2
  image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-810)

  Источник: [tiffio.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:77378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77378) · [tif_luv.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-810)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6a8196a96eae671d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L77266)

  **Форма вызова [`LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L77266):**

  ```lm2
  image\tiff\libtiff\LogL16toY(input_arg1)
  ```

  <a id="worked-capi_4fca2cdd7ed0edba"></a>
  **Пример на LMX · `LogL16toY`**

  Измерим отклонение результата `LogL16toY` от опорного значения `reference`.

  ```lm2
  double:
      observed := image\tiff\libtiff\LogL16toY(inputInt1)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [tif_luv.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-796)

  Источник: [tiffio.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:77256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77256) · [tif_luv.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-796)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4fca2cdd7ed0edba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L78451)

  **Форма вызова [`LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L78451):**

  ```lm2
  image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1057)

  Источник: [tiffio.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:78444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78444) · [tif_luv.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1057)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5db8d9a7cc3299ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L78558)

  **Форма вызова [`LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L78558):**

  ```lm2
  image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1027)

  Источник: [tiffio.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:78552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78552) · [tif_luv.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_106d81dd4e0dadd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L78457)

  **Форма вызова [`LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L78457):**

  ```lm2
  image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1198)

  Источник: [tiffio.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:78444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78444) · [tif_luv.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1198)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f4445094569745d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L78564)

  **Форма вызова [`LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L78564):**

  ```lm2
  image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_luv.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1173)

  Источник: [tiffio.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:78552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78552) · [tif_luv.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=ru#line-1173)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5694797d6f607801).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="example-capi_a5bc24f63861b7ce"></a>
### Пример на LMX · `LogL10toY`

В формате TIFF LogL10 нулевой код выделен для чёрного. Преобразуем его в линейную яркость.

```lm2
BlackLuminance:
    return: double
    run:
        sample :int 0
        return: image\tiff\libtiff\LogL10toY(sample)
```

Получим 0,0. Этот код учитывается отдельно от положительных уровней логарифмической шкалы.

[`LogL10toY`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a5bc24f63861b7ce) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L59)

**Практические примеры**

- [Прочитать строку пикселей TIFF](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#scenario-more_data_tiff_scanline)

<a id="purpose-resources"></a>
## Файлы, память и диагностика

Файл TIFF открывается обычным путём или через предоставленные методы ввода-вывода. Контекст хранит параметры обработки и диагностики; закройте его после завершения операций с изображениями.

<a id="family-resources-open"></a>
### Открытие, закрытие и настройка файла

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFOpen*`: `arg1`, `arg2`; `TIFFFdOpen*`: `arg1`, `arg2`, `arg3` | Open получает имя файла и режим, например r или w. FdOpen дополнительно получает первым аргументом открытый файловый дескриптор. W-варианты принимают имя в wchar_t. |
| `TIFFClientOpen*`: `arg1`…`arg10` | Имя, режим, данные клиента; затем обработчики read, write, seek, close, size, map и unmap. Данные клиента передаются этим обработчикам. |
| `tif`; `TIFFFileName`/`TIFFFileno`/`TIFFGetMode`/`TIFFClientdata`/`TIFFGetCloseProc`: `arg1` | Открытый TIFF-файл, который закрывается или чьи параметры запрашиваются. |
| `TIFFSetFileName`/`TIFFSetFileno`/`TIFFSetMode`/`TIFFSetClientdata`: `arg1`, `arg2` | TIFF-файл и новое имя, дескриптор, режим или значение данных клиента соответственно. |
| `TIFFGetClientInfo`: `arg1`, `arg2`; `TIFFSetClientInfo`: `arg1`, `arg2`, `arg3` | Get принимает TIFF-файл и ключ данных клиента. Set принимает TIFF-файл, сохраняемые данные и их ключ. |
| `opts`; `TIFFOpenOptionsFree`: `arg1` | Настройки открытия, используемые Ext-вариантами. Free освобождает объект настроек. |
| `handler`, `errorhandler_user_data`, `warnhandler_user_data` | Обработчик ошибки/предупреждения и данные, которые ему будут передаваться. |
| `max_single_mem_alloc`, `max_cumulated_mem_alloc` | Предел одной операции выделения памяти и суммарного выделения, в байтах. |

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L78995)

  Вспомогательная function для освобождения structure TIFF. Данная structure будет полностью освобождена, поэтому вам следует сохранить handle открытого файла и pointer на процедуру закрытия во внешних переменных перед вызовом _TIFFCleanup(), если они вам понадобятся для закрытия файла.

  **Форма вызова [`TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L78995):**

  ```lm2
  image\tiff\libtiff\TIFFCleanup(input_tif)
  ```

  **Реализация C:** [tif_close.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-44)

  Источник: [tif_close.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-35) · [tiffio.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-384) · [Адаптер LMX: image.lm2:78988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78988)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dbb674a8e648e521).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L77305)

  **Форма вызова [`TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L77305):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
  ```

  **Реализация C:** [tif_open.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-289)

  Источник: [tiffio.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-547) · [Адаптер LMX: image.lm2:77284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77284) · [tif_open.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_af73a2540ee87539).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77333)

  **Форма вызова [`TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77333):**

  ```lm2
  image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
  ```

  **Реализация C:** [tif_open.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-300)

  Источник: [tiffio.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:77310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77310) · [tif_open.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3ef190a6aebffb71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L78832)

  Вернуть клиентские данные открытого файла.

  **Форма вызова [`TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L78832):**

  ```lm2
  image\tiff\libtiff\TIFFClientdata(input_arg1)
  ```

  **Реализация C:** [tif_open.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-835)

  Источник: [tif_open.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-832) · [tiffio.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-417) · [Адаптер LMX: image.lm2:78826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78826)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4cedcf31d41fe72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L79001)

  Закройте ранее открытый файл TIFF.

  **Форма вызова [`TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L79001):**

  ```lm2
  image\tiff\libtiff\TIFFClose(input_tif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TIFFClose закрывает файл, который ранее был открыт с помощью TIFFOpen().
  Все буферизованные данные сбрасываются в файл, включая содержимое текущего каталога (если оно изменено); и все ресурсы будут восстановлены.

  </details>

  **Реализация C:** [tif_close.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-155)

  Источник: [tif_close.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=ru#line-145) · [tiffio.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-385) · [Адаптер LMX: image.lm2:78988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78988)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_29dfd2be8f6a5fce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L77404)

  **Форма вызова [`TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L77404):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-210) · [tif_win32.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-209)

  Источник: [tiffio.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-544) · [Адаптер LMX: image.lm2:77396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b679ebb18f145e9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77419)

  **Форма вызова [`TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77419):**

  ```lm2
  image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-215) · [tif_win32.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-214)

  Источник: [tiffio.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-545) · [Адаптер LMX: image.lm2:77409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77409)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_409086e7d13acead).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L78669)

  Вернуть имя открытого файла.

  **Форма вызова [`TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L78669):**

  ```lm2
  image\tiff\libtiff\TIFFFileName(input_arg1)
  ```

  **Реализация C:** [tif_open.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-805)

  Источник: [tif_open.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-802) · [tiffio.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:78663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78663)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_90a5af98a126e695).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L78713)

  Возвращает descriptor ввода-вывода открытого файла.

  **Форма вызова [`TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L78713):**

  ```lm2
  image\tiff\libtiff\TIFFFileno(input_arg1)
  ```

  <a id="worked-capi_8529c80af56ed092"></a>
  **Пример на LMX · `TIFFFileno`**

  Файл TIFF открыт через файловый дескриптор `original`. Проверим, какой дескриптор связан с объектом `tiff`.

  ```lm2
  int:
      descriptor := image\tiff\libtiff\TIFFFileno(tiff)
      sameFileDescriptor := descriptor = original
  ```

  Если после открытия дескриптор не меняли, получим исходный номер и `sameFileDescriptor` будет равно 1.

  **Реализация C:** [tif_open.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-820)

  Источник: [tif_open.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-817) · [tiffio.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8529c80af56ed092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L77649)

  **Форма вызова [`TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L77649):**

  ```lm2
  image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_extension.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-64)

  Источник: [tiffio.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-381) · [Адаптер LMX: image.lm2:77642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77642) · [tif_extension.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2086fcb9db45882b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L78603)

  Возвращает pointer на method закрытия файла.

  **Форма вызова [`TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L78603):**

  ```lm2
  image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
  ```

  **Реализация C:** [tif_open.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-934)

  Источник: [tif_open.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-931) · [tiffio.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-430) · [Адаптер LMX: image.lm2:78597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78597)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_187370964aacabcd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L78727)

  Вернитесь в режим чтения/записи.

  **Форма вызова [`TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L78727):**

  ```lm2
  image\tiff\libtiff\TIFFGetMode(input_arg1)
  ```

  **Реализация C:** [tif_open.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-850)

  Источник: [tif_open.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-847) · [tiffio.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2ddc4c296b2d696d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L77242)

  Откройте файл TIFF для чтения/записи.

  **Форма вызова [`TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L77242):**

  ```lm2
  image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-233) · [tif_win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-246)

  Источник: [tif_unix.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-230) · [tiffio.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-537) · [Адаптер LMX: image.lm2:77235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77235)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_14f3b07949f990f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77279)

  **Форма вызова [`TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L77279):**

  ```lm2
  image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-238) · [tif_win32.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-251)

  Источник: [tiffio.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:77271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77271) · [tif_unix.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e1a1dc5ee55ded25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L78592)

  **Форма вызова [`TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L78592):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsAlloc()
  ```

  **Реализация C:** [tif_open.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-80)

  Источник: [tiffio.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:78587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78587)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cc2c2737f00f8acd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L79019)

  **Форма вызова [`TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L79019):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
  ```

  **Реализация C:** [tif_open.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-87)

  Источник: [tiffio.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-518) · [Адаптер LMX: image.lm2:79015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79015) · [tif_open.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-87)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0d93ccd814d07697).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L77484)

  **Форма вызова [`TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L77484):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
  ```

  **Реализация C:** [tif_open.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-121)

  Источник: [tiffio.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:77476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77476)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b6ed0ba09abd0ae8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L77522)

  Определите ограничение в byte для совокупного выделения memory, выполняемого libtiff для данного handle TIFF. Если для max_cumulated_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxSingleMemAlloc() не будут применяться.

  **Форма вызова [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L77522):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
  ```

  **Реализация C:** [tif_open.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-106)

  Источник: [tif_open.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-100) · [tiffio.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:77513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77513)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_50f31fb7d12463c3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L77536)

  Определите ограничение в byte для одного memory allocation, выполняемого libtiff. Если для max_single_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxCumulatedMemAlloc() применяться не будут.

  **Форма вызова [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L77536):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
  ```

  **Реализация C:** [tif_open.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-94)

  Источник: [tif_open.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-89) · [tiffio.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:77526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77526)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_70f4c4f33f29ecea).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L77496)

  **Форма вызова [`TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L77496):**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
  ```

  **Реализация C:** [tif_open.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-129)

  Источник: [tiffio.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:77488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77488)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_df072e46746d1476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L77346)

  Откройте файл TIFF с именем файла в Юникоде для чтения/записи.

  **Форма вызова [`TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L77346):**

  ```lm2
  image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-279) · [tif_win32.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-302)

  Источник: [tif_unix.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-276) · [tiffio.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-540) · [Адаптер LMX: image.lm2:77338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77338)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0995f39b4a2e6f7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L77360)

  **Форма вызова [`TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L77360):**

  ```lm2
  image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
  ```

  **Реализация C — варианты исходников:** [tif_unix.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-283) · [tif_win32.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=ru#line-307)

  Источник: [tiffio.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-541) · [Адаптер LMX: image.lm2:77351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77351) · [tif_unix.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7c022437737fc613).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L77734)

  **Форма вызова [`TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L77734):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_extension.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-78)

  Источник: [tiffio.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-382) · [Адаптер LMX: image.lm2:77726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77726) · [tif_extension.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_be2bc553eb1ac087).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L77885)

  Установите клиентские данные открытого файла и верните предыдущее значение.

  **Форма вызова [`TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L77885):**

  ```lm2
  image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_open.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-840)

  Источник: [tif_open.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-837) · [tiffio.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:77877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77877)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_93c995472fb61b11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L77638)

  Установите имя файла.

  **Форма вызова [`TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L77638):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_open.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-810)

  Источник: [tif_open.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-807) · [tiffio.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:77630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77630)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c99669b805e2d0d7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L77673)

  Установите descriptor ввода-вывода открытого файла и верните предыдущее значение.

  **Форма вызова [`TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L77673):**

  ```lm2
  image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_open.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-825)

  Источник: [tif_open.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-822) · [tiffio.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-416) · [Адаптер LMX: image.lm2:77665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77665)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_53024d794b1ce445).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L77680)

  Вернитесь в режим чтения/записи.

  **Форма вызова [`TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L77680):**

  ```lm2
  image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
  ```

  **Реализация C:** [tif_open.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-855)

  Источник: [tif_open.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-852) · [tiffio.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-420) · [Адаптер LMX: image.lm2:77665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77665)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e5328a2d35478bd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-diagnostics"></a>
### Диагностика и сведения о библиотеке

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `TIFFError`/`TIFFWarning`: `arg1`, `arg2`, `varargs` | Имя модуля, строка формата и аргументы сообщения. |
| `TIFFErrorExt*`/`TIFFWarningExt*`: `arg1`, `arg2`, `arg3`, `varargs` | Ext принимает данные клиента, ExtR — TIFF-файл; затем идут имя модуля, формат и аргументы сообщения. |
| `TIFFSetErrorHandler*`/`TIFFSetWarningHandler*`: `arg1` | Новый обработчик диагностических сообщений. Метод возвращает предыдущий обработчик. |
| `TIFFFindCODEC`/`TIFFIsCODECConfigured`: `arg1`; `TIFFRegisterCODEC`: `arg1`, `arg2`, `arg3` | Числовой код схемы сжатия; регистрация дополнительно принимает имя и метод инициализации codec. |
| `TIFFUnRegisterCODEC`: `arg1` | Описание ранее зарегистрированного codec. Запросы версии и списка codec не принимают аргументов. |

- [`image\tiff\TIFFError`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_e592f8646a758913)

  **Форма вызова `TIFFError`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_error.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-46)

  Источник: [tiffio.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-498) · [Описание LMX: knowledge_extra_libtiff.lmx:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-89) · [tif_error.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e592f8646a758913).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0)

  **Форма вызова `TIFFErrorExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_error.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-63)

  Источник: [tiffio.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-500) · [Описание LMX: knowledge_extra_libtiff.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-90) · [tif_error.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_44446e60d02774c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63)

  **Форма вызова `TIFFErrorExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_error.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-107)

  Источник: [tiffio.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-513) · [Описание LMX: knowledge_extra_libtiff.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-91) · [tif_error.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_41497ac628389a63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L79162)

  **Форма вызова [`TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L79162):**

  ```lm2
  image\tiff\libtiff\TIFFFindCODEC(input_arg1)
  ```

  **Реализация C:** [tif_compress.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-214)

  Источник: [tiffio.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-316) · [Адаптер LMX: image.lm2:79157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79157) · [tif_compress.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_76e0c4e696c94d70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L78584)

  Получить список настроенных кодеков, как встроенных, так и зарегистрированных пользователем. Вызывающая сторона несет ответственность за освобождение этой structure.

  **Результат:** возвращает array record TIFFCodec (последняя record должна быть NULL) или NULL, если function не удалась.

  **Форма вызова [`TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L78584):**

  ```lm2
  image\tiff\libtiff\TIFFGetConfiguredCODECs()
  ```

  **Реализация C:** [tif_compress.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-285)

  Источник: [tif_compress.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-277) · [tiffio.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-320) · [Адаптер LMX: image.lm2:78576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78576)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_581ba05e313b9013).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L78573)

  **Форма вызова [`TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L78573):**

  ```lm2
  image\tiff\libtiff\TIFFGetVersion()
  ```

  <a id="worked-capi_e431c40c18f4fcd4"></a>
  **Пример на LMX · `TIFFGetVersion`**

  Сохраним адрес, возвращённый `TIFFGetVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char image\tiff\libtiff\TIFFGetVersion()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [tif_version.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=ru#line-28)

  Источник: [tiffio.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-314) · [Адаптер LMX: image.lm2:78568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78568)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e431c40c18f4fcd4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L79153)

  Проверяем, есть ли у нас рабочий кодек для конкретной схемы кодирования.

  **Результат:** возвращает 1, если кодек настроен и работает. В противном случае будет возвращен 0.

  **Форма вызова [`TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L79153):**

  ```lm2
  image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
  ```

  **Реализация C:** [tif_codec.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-146)

  Источник: [tif_codec.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=ru#line-139) · [tiffio.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-319) · [Адаптер LMX: image.lm2:79146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79146)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f0701bb764382ae6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L78547)

  **Форма вызова [`TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L78547):**

  ```lm2
  image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [tif_compress.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-228)

  Источник: [tiffio.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-317) · [Адаптер LMX: image.lm2:78538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78538) · [tif_compress.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0835b957c51240b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L77215)

  **Форма вызова [`TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L77215):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
  ```

  **Реализация C:** [tif_error.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-32)

  Источник: [tiffio.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:77210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77210) · [tif_error.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ee236d3c225a9e82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L77200)

  **Форма вызова [`TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L77200):**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
  ```

  **Реализация C:** [tif_error.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-39)

  Источник: [tiffio.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:77195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77195) · [tif_error.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dc3f46e3ee5abb15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L77220)

  **Форма вызова [`TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L77220):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
  ```

  **Реализация C:** [tif_warning.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-32)

  Источник: [tiffio.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:77210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77210) · [tif_warning.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_687c3e87744108ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L77205)

  **Форма вызова [`TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L77205):**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
  ```

  **Реализация C:** [tif_warning.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-39)

  Источник: [tiffio.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-509) · [Адаптер LMX: image.lm2:77195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77195) · [tif_warning.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_98db305019e654b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L79010)

  **Форма вызова [`TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L79010):**

  ```lm2
  image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
  ```

  **Реализация C:** [tif_compress.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-256)

  Источник: [tiffio.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:79006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79006) · [tif_compress.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_465110cddc65ee67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae)

  **Форма вызова `TIFFWarning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_warning.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-46)

  Источник: [tiffio.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-502) · [Описание LMX: knowledge_extra_libtiff.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-248) · [tif_warning.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_fed3a927e75c05ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672)

  **Форма вызова `TIFFWarningExt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_warning.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-63)

  Источник: [tiffio.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-504) · [Описание LMX: knowledge_extra_libtiff.lmx:249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-249) · [tif_warning.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5b4acd641e597672).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3800512ee49a1863)

  **Форма вызова `TIFFWarningExtR`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [tif_warning.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-80)

  Источник: [tiffio.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-511) · [Описание LMX: knowledge_extra_libtiff.lmx:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=ru#line-250) · [tif_warning.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3800512ee49a1863).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-format"></a>
### Представление отсчётов и порядок байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `TIFFDataWidth`: `arg1` | Тип TIFF-данных, ширина которого запрашивается в байтах. |
| `TIFFGetBitRevTable`: `arg1` | Выбор таблицы обращения порядка битов либо тождественной таблицы байтов. |

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L77190)

  таблица ширины datatype тегов в файле TIFF.

  **Форма вызова [`TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L77190):**

  ```lm2
  image\tiff\libtiff\TIFFDataWidth(input_arg1)
  ```

  <a id="worked-capi_b8fc4b2cb6320a09"></a>
  **Пример на LMX · `TIFFDataWidth`**

  Сравним результат `TIFFDataWidth` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := image\tiff\libtiff\TIFFDataWidth(inputTIFFDataType1)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемый размер TIFFDataType в файле TIFF в byte

  </details>

  **Реализация C:** [tif_dirinfo.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-695)

  Источник: [tif_dirinfo.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=ru#line-692) · [tiffio.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:77184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b8fc4b2cb6320a09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L77252)

  **Форма вызова [`TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L77252):**

  ```lm2
  image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
  ```

  **Реализация C:** [tif_swab.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-305)

  Источник: [tiffio.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:77247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77247) · [tif_swab.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4cf7b52b520f4da9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L78950)

  **Форма вызова [`TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L78950):**

  ```lm2
  image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
  ```

  **Реализация C:** [tif_compress.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=ru#line-195)

  Источник: [tiffio.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:78945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78945)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d3fb917aa6d28da6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L78739)

  Возвращает ненулевое значение, если данный файл был записан в порядке обратного байта.

  **Форма вызова [`TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L78739):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
  ```

  **Реализация C:** [tif_open.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-906)

  Источник: [tif_open.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-903) · [tiffio.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_afdb2f613c7e81d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L78745)

  Возвращает ненулевое значение, если данный файл имеет стиль BigTIFF.

  **Форма вызова [`TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L78745):**

  ```lm2
  image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
  ```

  **Реализация C:** [tif_open.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-914)

  Источник: [tif_open.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-911) · [tiffio.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_155e1eadb483a51f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L78751)

  Возвращайте ненулевое значение, если в файле есть данные с перестановкой byte.

  **Форма вызова [`TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L78751):**

  ```lm2
  image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
  ```

  **Реализация C:** [tif_open.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-891)

  Источник: [tif_open.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-888) · [tiffio.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-422) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c64e1b49f4c3aff0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L78757)

  Возвращает ненулевое значение, если данные возвращаются в порядке bit от MSB до LSB.

  **Форма вызова [`TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L78757):**

  ```lm2
  image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
  ```

  **Реализация C:** [tif_open.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-901)

  Источник: [tif_open.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-898) · [tiffio.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c92fe91053e52bbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L78769)

  Возвращайте ненулевое значение, если данные возвращаются с повышенной выборкой.

  **Форма вызова [`TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L78769):**

  ```lm2
  image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
  ```

  **Реализация C:** [tif_open.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-896)

  Источник: [tif_open.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-893) · [tiffio.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-423) · [Адаптер LMX: image.lm2:78673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78673)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_acbd6252251b79e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="family-resources-file-access"></a>
### Операции доступа к файлу

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл, у которого запрашивается обработчик seek, map или unmap. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L78613)

  Возвращает pointer на method отображения memory.

  **Форма вызова [`TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L78613):**

  ```lm2
  image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
  ```

  **Реализация C:** [tif_open.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-944)

  Источник: [tif_open.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-941) · [tiffio.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:78607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78607)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_137116ccc523adf8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L78639)

  Возвращает pointer на method поиска файла.

  **Форма вызова [`TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L78639):**

  ```lm2
  image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
  ```

  <a id="worked-capi_c19e78d8cd579d7f"></a>
  **Пример на LMX · `TIFFGetSeekProc`**

  Соберём входные данные для `TIFFGetSeekProc` в одном описании метода.

  ```lm2
  ReadTIFFGetSeekProc:
      inputTIFF1 :@image\tiff\libtiff\TIFF
      return: image\tiff\libtiff\TIFFSeekProc
      run:
          return: image\tiff\libtiff\TIFFGetSeekProc(inputTIFF1)
  ```

  При вызове `run` получим значение типа `TIFFSeekProc`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tif_open.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-929)

  Источник: [tif_open.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-926) · [tiffio.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:78633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78633)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c19e78d8cd579d7f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L78659)

  Возвращает pointer на method разображения memory.

  **Форма вызова [`TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L78659):**

  ```lm2
  image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
  ```

  **Реализация C:** [tif_open.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-949)

  Источник: [tif_open.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=ru#line-946) · [tiffio.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=ru#line-433) · [Адаптер LMX: image.lm2:78653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78653)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f9b37096c068f4b2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: TIFF](https://ru.wikipedia.org/wiki/TIFF) · [Репозиторий: libtiff](https://gitlab.com/libtiff/libtiff)

[Все группы операторов](../operators.ru.md)
