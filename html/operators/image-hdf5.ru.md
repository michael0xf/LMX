# Изображения в HDF5

Изображения в HDF5 — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L59497) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Содержание

- [Чтение и создание изображений](#purpose-images)
- [Палитры](#purpose-palettes)

<a id="purpose-images"></a>
## Чтение и создание изображений

HDF5 хранит изображение как dataset с соглашениями о размерах и представлении цвета. Можно создать восьмибитное индексное изображение или 24-битное RGB, затем прочитать пиксели и сведения о формате.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name` | Открытый объект HDF5 и имя dataset изображения относительно него. |
| `buffer` | Пиксели: вход для создания изображения, выход для чтения. |
| `width`, `height`, `planes`, `interlace`, `npals` | Размеры, число цветовых плоскостей, порядок размещения компонентов и количество связанных палитр. При запросе сведений эти параметры заполняются методом. |

- [`image\hdf5\H5IMget_image_info`](../../docs/core_catalog/bindings/image.lm2#L59690)

  ------------------------------------------------------------------------- H5IMget_image_info() gets information about an image named `dset_name` attached to the file or group specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMget_image_info(loc_id := input_loc_id; dset_name := input_dset_name; width := input_width; height := input_height; planes := input_planes; interlace := input_interlace; npals := input_npals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L186) · [H5IMpublic.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c6f8c147afed5cdb).

- [`image\hdf5\H5IMis_image`](../../docs/core_catalog/bindings/image.lm2#L59512)

  -------------------------------------------------------------------------- H5IMis_image() inquires if a dataset named `dset_name`, attached to the file or group specified by the identifier loc_id, is an image based on the HDF5 Image and Palette Specification.

  **Результат:** \htri_t

  true, false, fail

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMis_image(loc_id := input_loc_id; dset_name := input_dset_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L1064) · [H5IMpublic.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_93f9ecfbec992cf9).

- [`image\hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/bindings/image.lm2#L59664)

  -------------------------------------------------------------------------- H5IMmake_image_24bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier `loc_id.` This function defines a true color image conforming to the HDF5 Image and Palette specification. The function assumes that the image data is of the type #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  Interlace Mode Dimensions in the Dataspace
  INTERLACE_PIXEL [height][width][pixel components]
  INTERLACE_PLANE [pixel components][height][width]

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMmake_image_24bit(loc_id := input_loc_id; dset_name := input_dset_name; width := input_width; height := input_height; interlace := input_interlace; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L62) · [H5IMpublic.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0ade78b2fc615dd0).

- [`image\hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/bindings/image.lm2#L59637)

  -------------------------------------------------------------------------- H5IMmake_image_8bit() creates and writes a dataset named dset_name attached to the file or group specified by the identifier `loc_id.` Attributes conforming to the HDF5 Image and Palette specification for an indexed image are attached to the dataset, thus identifying it as an image. The image data is of the type #H5T_NATIVE_UCHAR. An indexed image is an image in which each each pixel information storage is an index to a table palette.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMmake_image_8bit(loc_id := input_loc_id; dset_name := input_dset_name; width := input_width; height := input_height; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L16) · [H5IMpublic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e7e8d2ae6af030b7).

- [`image\hdf5\H5IMread_image`](../../docs/core_catalog/bindings/image.lm2#L59614)

  -------------------------------------------------------------------------- H5IMread_image() reads a dataset named `dset_name` attached to the file or group specified by the identifier `loc_id.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMread_image(loc_id := input_loc_id; dset_name := input_dset_name; buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L348) · [H5IMpublic.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_441d85ed98a0c408).

<a id="purpose-palettes"></a>
## Палитры

Палитра — отдельный dataset цветов, связанный с изображением. Индекс пикселя выбирает строку палитры; одно изображение может иметь несколько таких связей.

Индексное изображение использует два цвета: индекс 0 выбирает красный, индекс 1 — зелёный. Палитра и индексы хранятся раздельно.

```lmx
IndexedImage:
    [2][3]u8: palette [[255 0 0] [0 255 0]]
    [4]u8: pixels [0 1 1 0]
```

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `loc_id`, `image_name`, `dset_name`, `pal_name` | Объект HDF5 и имена dataset изображения и палитры. |
| `pal_data`, `pal_dims` | Массив цветов и размерности палитры: число записей и компонентов цвета. |
| `pal_number`, `npals` | Индекс связанной палитры и выходное количество палитр. |

- [`image\hdf5\H5IMget_npalettes`](../../docs/core_catalog/bindings/image.lm2#L59729)

  -------------------------------------------------------------------------- H5IMget_npalettes() gets the number of palettes associated to an image specified by `image_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMget_npalettes(loc_id := input_loc_id; image_name := input_image_name; npals := input_npals)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L691) · [H5IMpublic.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_82be4e1d59d7de7a).

- [`image\hdf5\H5IMget_palette`](../../docs/core_catalog/bindings/image.lm2#L59575)

  -------------------------------------------------------------------------- H5IMget_palette() gets the palette dataset identified by `pal_number` (a zero based index) associated to an image specified by `image_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMget_palette(loc_id := input_loc_id; image_name := input_image_name; pal_number := input_pal_number; pal_data := input_pal_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L873) · [H5IMpublic.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_33ab86ca06620dbb).

- [`image\hdf5\H5IMget_palette_info`](../../docs/core_catalog/bindings/image.lm2#L59711)

  -------------------------------------------------------------------------- H5IMget_palette_info() gets the dimensions of the palette dataset identified by `pal_number` (a zero based index) associated to an image specified by `image_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMget_palette_info(loc_id := input_loc_id; image_name := input_image_name; pal_number := input_pal_number; pal_dims := input_pal_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L770) · [H5IMpublic.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_60999b6b8980e7b8).

- [`image\hdf5\H5IMis_palette`](../../docs/core_catalog/bindings/image.lm2#L59523)

  -------------------------------------------------------------------------- H5IMis_palette() inquires if a dataset named `dset_name`, attached to the file or group specified by the identifier `loc_id`, is a palette based on the HDF5 Image and Palette Specification.

  **Результат:** \htri_t

  true, false, fail

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMis_palette(loc_id := input_loc_id; dset_name := input_dset_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L1083) · [H5IMpublic.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8a10d797a735c6e4).

- [`image\hdf5\H5IMlink_palette`](../../docs/core_catalog/bindings/image.lm2#L59544)

  -------------------------------------------------------------------------- H5IMlink_palette() attaches a palette named `pal_name` to an image specified by `image_name.` The image dataset may or not already have an attached palette. If it has, the array of palette references is extended to hold the reference to the new palette.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  An image (dataset) within an HDF5 file may optionally specify an array of
  palettes to be viewed with. The dataset will have an attribute
  which contains an array of object reference pointers which refer to palettes in the file.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMlink_palette(loc_id := input_loc_id; image_name := input_image_name; pal_name := input_pal_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L435) · [H5IMpublic.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2e0dcca600760f4b).

- [`image\hdf5\H5IMmake_palette`](../../docs/core_catalog/bindings/image.lm2#L59596)

  -------------------------------------------------------------------------- H5IMmake_palette() creates and writes a dataset named `pal_name.` Attributes conforming to the HDF5 Image and Palette specification are attached to the dataset, thus identifying it as a palette. The palette data is of the type #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMmake_palette(loc_id := input_loc_id; pal_name := input_pal_name; pal_dims := input_pal_dims; pal_data := input_pal_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L389) · [H5IMpublic.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9e808d7952fd6799).

- [`image\hdf5\H5IMunlink_palette`](../../docs/core_catalog/bindings/image.lm2#L59555)

  -------------------------------------------------------------------------- H5IMunlink_palette() detaches a palette from an image specified by `image_name.`

  **Результат:** \herr_t

  Success: 0, Failure: -1

  Comments:
  based on HDF5 Image and Palette Specification

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  image\hdf5\hdf5\H5IMunlink_palette(loc_id := input_loc_id; image_name := input_image_name; pal_name := input_pal_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5IM.c:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IM.c#L600) · [H5IMpublic.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5IMpublic.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0a3a5a9b334a19e2).

[Все группы операторов](../operators.ru.md)
