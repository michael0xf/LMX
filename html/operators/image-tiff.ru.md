# Изображения TIFF

Изображения TIFF — библиотека LibTIFF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\tiff`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTIFF | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70852) | Чтение и запись TIFF и вспомогательные преобразования цветовых пространств. |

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

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L71781)

  Считайте указанное изображение в растр format ABGR. По умолчанию используйте нижнее левое начало координат для растра.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImage(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ba6873cef6396084).

- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L71819)

  Считайте указанное изображение в растр format ABGR с учетом указанной ориентации.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAImageOriented(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_863e3bba3696bc69).

- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L72002)

  Считайте все данные из файла и преобразуйте их в форму RGBA. Если это последняя полоса, то она будет содержать только ту часть полосы, которая фактически находится в пространстве изображения. Результат организован снизу вверх.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4c9231f42126911b).

- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L72018)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBAStripExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; stop_on_error := input_stop_on_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cd8b457c903fdcb0).

- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L71762)

  Считайте данные из файла целиком и преобразуйте их в форму RGBA. Возвращенные данные RGBA организованы снизу вверх по плитке и могут включать обнуленные области, если плитка выходит за пределы изображения.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATile(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ff4e3f3b2ecfd4ce).

- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L71798)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRGBATileExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; stop_on_error := input_stop_on_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8e58091c671188f5).

<a id="family-read-tiles"></a>
### Чтение плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `tile`; `x`, `y`, `z`, `s` | Номер плитки либо координаты её начала и номер цветовой плоскости при раздельном хранении каналов. |
| `buf`, `size` | Выходная память и предел читаемых байтов. ReadEncodedTile декодирует плитку, ReadRawTile читает её сохранённые байты. |

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L72619)

  Возвращает ненулевое значение, если файл организован в виде плиток; ноль, если они организованы в виде полос.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsTiled(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_79772dcd77b41f63).

- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L71925)

  Считайте фрагмент данных и распакуйте указанный объем в предоставленный пользователем buffer.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_319fbd1a381ed05a).

- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L71934)

  Считайте фрагмент данных из файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRawTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f27dedd1d73e13c9).

- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L72185)

  Прочитайте и распакуйте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_84e6ffeda825c37a).

<a id="family-read-strips"></a>
### Чтение полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер полосы изображения. |
| `buf`, `size` | Выходной буфер и предел чтения в байтах. Encoded декодирует полосу, Raw возвращает сохранённые байты. |

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L71875)

  Считайте полосу данных и распакуйте указанный объем в предоставленный пользователем buffer.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadEncodedStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4ca06bd01fc79f91).

- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L71884)

  Прочитайте полосу данных из файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadRawStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0a2a4603f90c33ba).

<a id="family-read-lines"></a>
### Строки и входные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Буфер одной декодированной строки, её номер и номер цветовой плоскости. Ёмкость строки рассчитывается через TIFFScanlineSize. |
| `bp`, `size` | Рабочий входной буфер TIFF и его ёмкость в байтах. |
| `strile`, `inbuf`, `insize`, `outbuf`, `outsize` | Номер полосы/плитки, её входные закодированные байты и выходной буфер декодирования; оба размера задаются в байтах. |

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L72415)

  Возвращает pointer на method чтения файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetReadProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cdc2701fa9b2720b).

- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L72680)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3d3392e9d73b2725).

- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L72726)

  Возвращает количество byte, необходимое для хранения полной декодированной и упакованной растровой строки (в отличие от размера ввода-вывода, возвращаемого TIFFScanlineSize, который может быть меньше, если данные хранятся в отдельных плоскостях).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRasterScanlineSize64(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_11dfc8b0ba97efd3).

- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L72132)

  Настройте buffer необработанных данных для подготовки к чтению полосы необработанных данных. Если buffer указан как ноль, то библиотека выделяет buffer соответствующего размера. В противном случае клиент должен гарантировать, что buffer достаточно велик для хранения любой отдельной полосы необработанных данных.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4ffc73dad62de61).

- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L71985)

  Используйте предоставленный input buffer (inbuf, insize) и распакуйте его в (outbuf, outsize). Эта function заменяет использование TIFFReadEncodedStrip()/TIFFReadEncodedTile(), когда пользователь может предоставить buffer для входных данных, например, когда он хочет избежать чтения libtiff значений offset/счета строк из array [Strip|Tile][Offsets/ByteCounts]. Содержимое inbuf должно быть доступно для записи (если требуется перестановка bit). Возвращает 1 в случае успеха, 0 в противном случае.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadFromUserBuffer(tif := input_tif; strile := input_strile; inbuf := input_inbuf; insize := input_insize; outbuf := input_outbuf; outsize := input_outsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0aa823f358536136).

- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L72156)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_532880442c2a0dc9).

<a id="family-read-directory"></a>
### Выбор каталога для чтения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `diroff` | Смещение каталога в файле в байтах. Обычный TIFFReadDirectory переходит к следующему каталогу. |
| `infoarray` | Описание допустимых тегов пользовательского каталога. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L71563)

  Считайте пользовательский каталог по произвольному offset. Код очень похож на TIFFReadDirectory().

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadCustomDirectory(tif := input_tif; diroff := input_diroff; infoarray := input_infoarray)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4cde705b661748e6).

- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L72776)

  Считайте следующий каталог TIFF из файла и преобразуйте его во внутренний format. Читаем каталоги последовательно.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadDirectory(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e9f0444ab9f7c29e).

- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L71529)

  EXIF — это важный частный случай пользовательского IFD, поэтому у нас есть специальная function для его чтения.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadEXIFDirectory(tif := input_tif; diroff := input_diroff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ec3b982d4dd93cb4).

- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L71536)

  --: EXIF-GPS Чтение пользовательского каталога как еще один частный случай пользовательского IFD.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReadGPSDirectory(tif := input_tif; diroff := input_diroff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f3a1383a41b42dc3).

<a id="family-read-chromaticity"></a>
### Декодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Выходные координаты цветности u′ и v′. |
| `arg3` | Упакованный индекс цветности для декодирования. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/image.lm2#L72316)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\uv_decode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1487229d27c7dc59).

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

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L71952)

  Закодируйте предоставленные данные и запишите их в указанную плитку. Должно быть место для данных. function ограничивает отдельные записи в плитку размером плитки, но не проверяет (и не может) проверить, что множественные записи в одну и ту же плитку не записывают больше данных, чем размер плитки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_617db38a761fd4a2).

- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L71962)

  Запишите предоставленные данные в указанную полосу. Должно быть место для данных; мы не проверяем, перекрываются ли полосы!

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9c328cc646a8e45b).

- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L72196)

  Запишите и сжимайте фрагмент данных. Плитка выбирается по координатам (x,y,z,s).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_19ec7bf35183aa91).

<a id="family-write-strips"></a>
### Запись полос

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strip` | Номер записываемой полосы. |
| `data`, `cc` | Входная память и число байтов. Encoded сжимает исходные отсчёты, Raw записывает готовые закодированные данные. |

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L71900)

  Закодируйте предоставленные данные и запишите их в указанную полосу.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteEncodedStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6b16e2d9fe14ac5b).

- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L71909)

  Запишите предоставленные данные в указанную полосу.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteRawStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dcf0dd20aa8c5a8c).

<a id="family-write-lines"></a>
### Строки и выходные буферы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `buf`, `row`, `sample` | Входные отсчёты строки, номер строки и цветовой плоскости. |
| `bp`, `size` | Рабочий выходной буфер TIFF и его ёмкость в байтах. |

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L72421)

  Возвращает pointer на method записи файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetWriteProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d7db1f3e93a3fddb).

- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L72140)

  Настройте buffer необработанных данных, используемый для кодирования.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_96404151f108f5b0).

- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L72164)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9ebf776d5177c96c).

<a id="family-write-directory"></a>
### Запись каталога изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл с подготовленным текущим каталогом. |
| `TIFFWriteCustomDirectory`: `arg2` | Выходное место для смещения записанного каталога в файле. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L72639)

  Аналогично TIFFWriteDirectory(), но если каталог уже был записан один раз, он перемещается в конец файла, если его размер изменился. Обратите внимание, что это приведет к потере ранее использованного пространства каталога.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRewriteDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5f569faf90aca047).

- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L72237)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4d69ea5273519ed3).

- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L72651)

  Записать содержимое текущего каталога в указанный файл. Эта процедура не обрабатывает перезапись каталога с измененной дополнительной памятью.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a919531025ef3d06).

<a id="family-write-finish"></a>
### Проверка записи и сброс данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `off` | Новое смещение записи в файле в байтах. |
| `TIFFWriteCheck`: `arg1`, `arg2`, `arg3` | TIFF-файл, признак записи плитками и имя модуля для диагностического сообщения. |

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L72763)

  Библиотека TIFF.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFlush(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f6195af5dbe83e48).

- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L72769)

  Сбросить буферизованные данные в файл.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFlushData(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_559f8fa69fd607f2).

- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L71548)

  Установите текущее offset записи. Это следует использовать только для установки offset к известному предыдущему местоположению (очень осторожно) или к 0, чтобы следующая запись добавлялась в конец файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetWriteOffset(tif := input_tif; off := input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_faa83f12d3a96423).

- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L72102)

  Убедитесь, что файл доступен для записи и что информация о каталоге настроена правильно. При выполнении последнего мы также "freeze" состояние каталога, чтобы важная информация не менялась.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFWriteCheck(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8a2ec1a9c73af85f).

<a id="family-write-chromaticity"></a>
### Кодирование цветности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Входные координаты цветности u′ и v′. |
| `arg3` | Режим квантования: SGILOGENCODE_NODITHER либо вариант с dithering. Метод возвращает упакованный индекс цветности. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/image.lm2#L71170)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\uv_encode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1d060f56690b4b9b).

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

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L72662)

  * Это обеспечивает доступ для чтения/записи к TIFFTagMethods в structure TIFF * для кода приложения без предоставления доступа к частной * structure TIFF.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFAccessTagMethods(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dca1c65fad6c17d4).

- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L70911)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldDataType(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5b670b232d17c9f4).

- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L70938)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldIsAnonymous(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_23a61b4e5c0db6ca).

- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L70920)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldName(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_913e1579e5066dd2).

- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L70943)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldPassCount(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8489bb758c25b9d5).

- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L70955)

  Возвращает размер parameter count функций TIFFSetField() и TIFFGetField(), а также, если это необходимо: 0=none, 2=uint16_t, 4=uint32_t

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetCountSize(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5230f1cf4da420d7).

- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L70963)

  Возвращает размер внутренней памяти TIFFSetGetFieldType в byte. TIFFSetField() и TIFFGetField() должны предоставить соответствующий parameter. Заменяет внутренние function _TIFFDataSize() и _TIFFSetGetFieldSize() на доступную теперь внешнюю function TIFFFieldSetGetSize().

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldSetGetSize(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e14f409ed493cebb).

- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L70929)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldTag(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a32cf226c4f86d2c).

- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L71459)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithName(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2fc87dccb6479729).

- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L71575)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldWithTag(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1945b6f1842bfd18).

- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L71692)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFindField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_bf185ab1a2612a30).

- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_2b008a5394fb44b1)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2b008a5394fb44b1).

- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_b4fcd502ccb905ce)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4fcd502ccb905ce).

- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L72589)

  * Материалы, связанные с обработкой тегов и созданием пользовательских тегов.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListCount(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1b9d32b0a518e2f2).

- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L72086)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetTagListEntry(arg1 := input_arg1; tag_index := input_tag_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6e8a6abc74f90ea2).

- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L71447)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFMergeFieldInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ecc289faeb7dc23e).

- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L71341)

  Должно ли выдаваться предупреждение при обнаружении неизвестного тега. По умолчанию — FALSE, поскольку libtiff 4.7.1.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(opts := input_opts; warn_about_unknown_tags := input_warn_about_unknown_tags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a6bef27d58dc8fcf).

- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_ab3690704a5f8f8a)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ab3690704a5f8f8a).

- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L70901)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetTagExtender(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0e36a2e402132539).

- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L71587)

  Очистите содержимое field во внутренней structure.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFUnsetField(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_80116722000e87e3).

- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L71850)

  Как TIFFGetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVGetField(tif := input_tif; tag := input_tag; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6e9f2e354f94add4).

- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L71858)

  Аналогично TIFFGetField, но возвращает любое значение по умолчанию, если тег отсутствует в каталоге.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVGetFieldDefaulted(tif := input_tif; tag := input_tag; ap := input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c10f304ef092d5dd).

- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L71835)

  Подобно TIFFSetField, но принимает список parameter с переменным числом аргументов. Эта процедура полезна для создания интерфейсов более высокого уровня поверх библиотеки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVSetField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e0de4c18a277a747).

- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L70948)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldReadCount(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0c2100868675643c).

- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L70968)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFieldWriteCount(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_08a1474bca012659).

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

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L72537)

  Подобно TIFFWriteDirectory(), записывает каталог, но оставляет все structure данных в memory, чтобы их можно было записать снова. Это сделает частично записанный файл TIFF доступным для чтения до его успешного завершения/закрытия.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCheckpointDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5ee4b887845d9bf6).

- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L71433)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCreateCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6bf1c0aec1268038).

- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L72543)

  Настройка нового каталога. Должны ли мы автоматически вызывать TIFFWriteDirectory(), если текущий грязный?

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCreateDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_23b071c619d9eab0).

- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L72548)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCreateEXIFDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5a11271476b2fbd4).

- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L72554)

  Создает каталог EXIF GPS custom.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCreateGPSDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_38b3ee78405a08cc).

- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L72525)

  Возвращает offset файла текущего каталога.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirOffset(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_20a04f8ee4e0230f).

- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L72471)

  Возвращает index текущего каталога.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCurrentDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_868688993e9bc2fe).

- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L72671)

  Освободите storage, связанное с каталогом.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFreeDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8689ece2a64e6379).

- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L71655)

  Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffset(tif := input_tif; strile := input_strile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7875a8ce1a075a56).

- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L72041)

  Возвращает значение array TileOffsets/StripOffsets для указанного тайла/полосы.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileOffsetWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4d8378c3f655c3c).

- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L72631)

  Возвращает указание того, находимся ли мы в последнем каталоге файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFLastDirectory(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_86ece1600e0f5b9e).

- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L72210)

  Распечатайте содержимое текущего каталога в указанный файловый stream stdio.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFPrintDirectory(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f9e78e8d853eec90).

- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L71495)

  Установите n-й каталог в качестве текущего каталога. NB: Номера каталогов начинаются с 0.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetDirectory(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ab883e94cc4792b6).

- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L72055)

  Установите текущий каталог как каталог, расположенный по указанному offset файла. Этот интерфейс используется в основном для доступа к каталогам, связанным с тегом SubIFD (например, миниатюрам изображений).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetSubDirectory(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f7611985755f4d20).

- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L71503)

  Отсоедините указанный каталог от цепочки каталогов. Примечание. Первый каталог начинается с номера dirn=1. Это отличается от TIFFSetDirectory(), где первый каталог начинается с нуля.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFUnlinkDirectory(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8eda840c1ac7f599).

<a id="family-directories-striles"></a>
### Таблицы полос и плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `strile`, `pbErr` | Номер полосы/плитки и выходной признак ошибки при чтении её размера. Методы Defer/Force управляют моментом записи таблиц для данного TIFF. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L72563)

  Это расширенная function записи, которую необходимо использовать в определенной последовательности и обычно вместе с TIFFForceStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — изменить расположение array [Strip/Tile][Offsets/ByteCounts] в файле. Точнее, при вызове TIFFWriteCheck() записи тегов для этих array будут записаны с type = count = offset = 0 в качестве временного значения.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFDeferStrileArrayWriting(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3f451298305ee3fb).

- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L72577)

  Это расширенная function записи, которую необходимо использовать в определенной последовательности и вместе с TIFFDeferStrileArrayWriting(), чтобы добиться желаемого эффекта. Его цель — принудительно записать array [Strip/Tile][Offsets/ByteCounts] в конец файла, когда они еще не были перезаписаны.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFForceStrileArrayWriting(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b15fa1d0e83e876a).

- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L71648)

  Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCount(tif := input_tif; strile := input_strile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_415a7315472816f7).

- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L72033)

  Возвращает значение array TileByteCounts/StripByteCounts для указанного тайла/строки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetStrileByteCountWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4f686f54d79ca21).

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

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L71744)

  Проверьте координату (x,y,z,s) по границам изображения.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCheckTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d7d9a70488e0fc69).

- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L71707)

  Вычислите, в какой полосе находится значение (строка, выборка).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFComputeStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_843d1824801f5d1f).

- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L71726)

  Вычислите, в какой плитке находится значение (x,y,z,s).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFComputeTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e7ff8f0f575ff3c8).

- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L72497)

  Возвращает текущую строку, читаемую/записываемую.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCurrentRow(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7887e78c9af88c88).

- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L72503)

  Возвратная токовая полоса.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCurrentStrip(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_30d158839436359e).

- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L72710)

  Вернуть текущую плитку.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCurrentTile(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_271b4d4a42e5ff5b).

- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L71636)

  Вычислите размер полосы по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то размер полосы выбираем согласно определенной эвристике.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFDefaultStripSize(tif := input_tif; request := input_request)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7f9680242e78a362).

- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L72225)

  Вычислите размер плитки по умолчанию на основе характеристик изображения и запрошенного значения. Если запрос <1, то мы выбираем размер согласно определенной эвристике.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFDefaultTileSize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b1cf2f88c39b7d4e).

- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L72441)

  Возвращает pointer на method запроса размера файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetSizeProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_792bd1bd025a65c6).

- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L72477)

  Подсчитайте количество каталогов в файле.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfDirectories(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c3255f8fc70ac1b8).

- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L72509)

  Вычислите, сколько полосок в изображении.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfStrips(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d4b9df1ecb67ba36).

- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L72515)

  Вычислите, сколько плиток в изображении.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFNumberOfTiles(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_fe0f060a176adfa4).

- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L71666)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize(tif := input_tif; strip := input_strip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3eac30a68537a58c).

- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L71678)

  Вычислите # byte в необработанной полосе.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRawStripSize64(tif := input_tif; strip := input_strip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_953253e1220d3ca5).

- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L72685)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_041f379714864404).

- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L72735)

  Возвращает количество byte для чтения/записи при вызове одной из процедур ввода-вывода, ориентированных на строку сканирования. Обратите внимание, что это число может быть 1/выборок на пиксель, если данные хранятся в виде отдельных плоскостей. ScanlineSize в случае YCbCrSubsampling определяется как размер полосы, разделенный на высоту полосы, т. е. размер пакета вертикальных строк подвыборки, разделенный на вертикальную подвыборку. Таким образом, это должно иметь смысл при умножении на кратное значение вертикальной подвыборки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFScanlineSize64(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1a6ec3c9113a2c9e).

- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L72644)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetupStrips(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0a27f26c3b2c3576).

- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L72690)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFStripSize(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_41e4d8a19c0c0dc0).

- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L72741)

  Вычислите # byte в полосе (выровненной по строкам).

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFStripSize64(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_aae128034e23d557).

- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L72695)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8b7337419c298b30).

- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L72747)

  Вычислите # byte в каждой строке плитки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFTileRowSize64(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8196b5263367e9b0).

- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L72700)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFTileSize(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f3d03e38144f0933).

- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L72753)

  Вычислите # byte в плитке, выровненной по строкам.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFTileSize64(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_1f5dab2d7c1602eb).

- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L71598)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize(tif := input_tif; nrows := input_nrows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_58e8ca0381008125).

- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L71616)

  Вычислите # byte в полосе переменной высоты с выравниванием по строкам.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVStripSize64(tif := input_tif; nrows := input_nrows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ca5bede6ba017b51).

- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L71604)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize(tif := input_tif; nrows := input_nrows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c80a3d2af5e14b65).

- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L71623)

  Вычислите # byte в плитке переменной длины с выравниванием по строкам.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFVTileSize64(tif := input_tif; nrows := input_nrows)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c8578504c8149dad).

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

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L71233)

  Выделите structure состояний преобразования и создайте таблицы look_up для преобразований Yr,Yb,Yg <=> r,g,b.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2a83eef3b8fde6e7).

- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L71255)

  Преобразование значения цвета из пространства CIE L*a*b* 1976 в CIE XYZ..

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCIELabToXYZ(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_600338a7ca3e5721).

- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L71357)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageBegin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_42836e305fd73d7b).

- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L72820)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageEnd(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2372a73a4af01b09).

- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L71373)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageGet(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_327d51e00922fa33).

- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L71421)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRGBAImageOK(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c3b86d9dcf1f64f7).

- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L72281)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFReverseBits(cp := input_cp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_141fc35b342c54e2).

- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L72302)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfDouble(dp := input_dp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c75172a049f460f0).

- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L72327)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfFloat(fp := input_fp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_484c1f4b618834e4).

- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L72259)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong(lp := input_lp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e4ee8b9e92d256d7).

- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L72270)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfLong8(lp := input_lp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_516882ab55283a80).

- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L72248)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfShort(wp := input_wp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_9d52ebecbf3326b4).

- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L72291)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabArrayOfTriples(tp := input_tp; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_227d656ebd7432f7).

- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L72857)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabDouble(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cf72dd17e4edf009).

- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L72866)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabFloat(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e2b5499b719023a9).

- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L72839)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0b8054fd0565a9de).

- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L72848)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabLong8(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4173a3c9b4de31e9).

- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L72830)

  TIFF Поддержка замены bit и byte библиотеки.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSwabShort(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_734fa8948d2118f0).

- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L71277)

  Преобразуйте значение цвета из пространства XYZ в RGB.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFXYZToRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b89f3b03741355b3).

- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L71409)

  Инициализируйте таблицы преобразования YCbCr->RGB. Преобразование производится согласно спецификации 6.0:

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_64f7e6315e64ab2c).

- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L71394)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFYCbCrtoRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_03f7623eee27e85d).

- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L72356)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\XYZtoRGB24(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_34f84cf4f4f0c972).

- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L71182)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogL10fromY(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_eeec952f04222238).

- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L71021)

  **Пример LMX:**

  ```lm2
  image\tiff\libtiff\LogL10toY(0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

  Источник: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_a5bc24f63861b7ce).

- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L71188)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogL16fromY(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_6a8196a96eae671d).

- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L71026)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogL16toY(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4fca2cdd7ed0edba).

- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L72339)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogLuv24fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5db8d9a7cc3299ac).

- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L71150)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogLuv24toXYZ(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_106d81dd4e0dadd6).

- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L72345)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogLuv32fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f4445094569745d7).

- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L71156)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\LogLuv32toXYZ(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5694797d6f607801).

<a id="example-capi_a5bc24f63861b7ce"></a>
### Пример: `image\tiff\LogL10toY`

Зарезервированный нулевой отсчёт LogL10 преобразуется в нулевую яркость.

```lm2
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: image\tiff\LogL10toY(arg1 := arg1)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_knowledge_extra_libtiff\Examples\usage\run()
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `0` — Encoded ten-bit luminance sample. |

Условия этого примера:

- Admit a build with the public LogLuv helper exported; a static internal-only configuration cannot satisfy this binding.

Проверка ожидает нативный результат: `0.0`.

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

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

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L72787)

  Вспомогательная function для освобождения structure TIFF. Данная structure будет полностью освобождена, поэтому вам следует сохранить handle открытого файла и pointer на процедуру закрытия во внешних переменных перед вызовом _TIFFCleanup(), если они вам понадобятся для закрытия файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFCleanup(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dbb674a8e648e521).

- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L71054)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFClientOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_af73a2540ee87539).

- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L71084)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFClientOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; opts := input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3ef190a6aebffb71).

- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L72487)

  Вернуть клиентские данные открытого файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFClientdata(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b4cedcf31d41fe72).

- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L72793)

  Закройте ранее открытый файл TIFF.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFClose(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_29dfd2be8f6a5fce).

- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L71202)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFdOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b679ebb18f145e9c).

- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L71218)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFdOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; opts := input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_409086e7d13acead).

- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L72461)

  Вернуть имя открытого файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFileName(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_90a5af98a126e695).

- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L72569)

  Возвращает descriptor ввода-вывода открытого файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFileno(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_8529c80af56ed092).

- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L71482)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetClientInfo(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2086fcb9db45882b).

- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L72395)

  Возвращает pointer на method закрытия файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetCloseProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_187370964aacabcd).

- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L72583)

  Вернитесь в режим чтения/записи.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetMode(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_2ddc4c296b2d696d).

- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L70981)

  Откройте файл TIFF для чтения/записи.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpen(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_14f3b07949f990f4).

- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L71098)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e1a1dc5ee55ded25).

- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L72384)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsAlloc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_cc2c2737f00f8acd).

- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L72811)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsFree(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0d93ccd814d07697).

- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L71290)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(opts := input_opts; handler := input_handler; errorhandler_user_data := input_errorhandler_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b6ed0ba09abd0ae8).

- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L71316)

  Определите ограничение в byte для совокупного выделения memory, выполняемого libtiff для данного handle TIFF. Если для max_cumulated_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxSingleMemAlloc() не будут применяться.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(opts := input_opts; max_cumulated_mem_alloc := input_max_cumulated_mem_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_50f31fb7d12463c3).

- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L71329)

  Определите ограничение в byte для одного memory allocation, выполняемого libtiff. Если для max_single_mem_alloc установлено значение 0, которое является значением по умолчанию, никакие другие ограничения базового _TIFFmalloc() или TIFFOpenOptionsSetMaxCumulatedMemAlloc() применяться не будут.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(opts := input_opts; max_single_mem_alloc := input_max_single_mem_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_70f4c4f33f29ecea).

- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L71302)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(opts := input_opts; handler := input_handler; warnhandler_user_data := input_warnhandler_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_df072e46746d1476).

- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L71111)

  Откройте файл TIFF с именем файла в Юникоде для чтения/записи.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenW(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0995f39b4a2e6f7d).

- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L71125)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFOpenWExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_7c022437737fc613).

- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L72115)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetClientInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_be2bc553eb1ac087).

- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L71516)

  Установите клиентские данные открытого файла и верните предыдущее значение.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetClientdata(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_93c995472fb61b11).

- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L71471)

  Установите имя файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetFileName(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c99669b805e2d0d7).

- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L72068)

  Установите descriptor ввода-вывода открытого файла и верните предыдущее значение.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetFileno(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_53024d794b1ce445).

- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L72075)

  Вернитесь в режим чтения/записи.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetMode(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e5328a2d35478bd7).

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

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e592f8646a758913).

- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_44446e60d02774c0)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_44446e60d02774c0).

- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_41497ac628389a63)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_41497ac628389a63).

- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L70991)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFFindCODEC(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_76e0c4e696c94d70).

- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L72376)

  Получить список настроенных кодеков, как встроенных, так и зарегистрированных пользователем. Вызывающая сторона несет ответственность за освобождение этой structure.

  **Результат:** возвращает array record TIFFCodec (последняя record должна быть NULL) или NULL, если function не удалась.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetConfiguredCODECs()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_581ba05e313b9013).

- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L72365)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_e431c40c18f4fcd4).

- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L71002)

  Проверяем, есть ли у нас рабочий кодек для конкретной схемы кодирования.

  **Результат:** возвращает 1, если кодек настроен и работает. В противном случае будет возвращен 0.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsCODECConfigured(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f0701bb764382ae6).

- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L71139)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFRegisterCODEC(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_0835b957c51240b4).

- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L70871)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandler(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_ee236d3c225a9e82).

- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L70886)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetErrorHandlerExt(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_dc3f46e3ee5abb15).

- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L70876)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandler(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_687c3e87744108ea).

- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L70891)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFSetWarningHandlerExt(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_98db305019e654b9).

- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L72802)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFUnRegisterCODEC(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_465110cddc65ee67).

- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_fed3a927e75c05ae)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_fed3a927e75c05ae).

- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_5b4acd641e597672)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_5b4acd641e597672).

- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.md#method-capi_3800512ee49a1863)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_3800512ee49a1863).

<a id="family-resources-format"></a>
### Представление отсчётов и порядок байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tif`; `arg1` у одноаргументных TIFF-методов | Открытый TIFF-файл и его текущий каталог изображения. |
| `TIFFDataWidth`: `arg1` | Тип TIFF-данных, ширина которого запрашивается в байтах. |
| `TIFFGetBitRevTable`: `arg1` | Выбор таблицы обращения порядка битов либо тождественной таблицы байтов. |

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L70861)

  таблица ширины datatype тегов в файле TIFF.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFDataWidth(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_b8fc4b2cb6320a09).

- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L71012)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetBitRevTable(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_4cf7b52b520f4da9).

- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L72719)

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetMaxCompressionRatio(tif := input_tif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_d3fb917aa6d28da6).

- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L72595)

  Возвращает ненулевое значение, если данный файл был записан в порядке обратного байта.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsBigEndian(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_afdb2f613c7e81d6).

- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L72601)

  Возвращает ненулевое значение, если данный файл имеет стиль BigTIFF.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsBigTIFF(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_155e1eadb483a51f).

- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L72607)

  Возвращайте ненулевое значение, если в файле есть данные с перестановкой byte.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsByteSwapped(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c64e1b49f4c3aff0).

- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L72613)

  Возвращает ненулевое значение, если данные возвращаются в порядке bit от MSB до LSB.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsMSB2LSB(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c92fe91053e52bbf).

- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L72625)

  Возвращайте ненулевое значение, если данные возвращаются с повышенной выборкой.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFIsUpSampled(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_acbd6252251b79e4).

<a id="family-resources-file-access"></a>
### Операции доступа к файлу

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1` | Открытый TIFF-файл, у которого запрашивается обработчик seek, map или unmap. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L72405)

  Возвращает pointer на method отображения memory.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetMapFileProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_137116ccc523adf8).

- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L72431)

  Возвращает pointer на method поиска файла.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetSeekProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_c19e78d8cd579d7f).

- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L72451)

  Возвращает pointer на method разображения memory.

  **Форма вызова:**

  ```lm2
  image\tiff\libtiff\TIFFGetUnmapFileProc(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#method-capi_f9b37096c068f4b2).

[Все группы операторов](../operators.ru.md)
