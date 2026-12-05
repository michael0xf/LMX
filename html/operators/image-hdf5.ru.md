# Изображения в HDF5

Изображения в HDF5 — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Группа: `image\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Содержание

- [Чтение и создание изображений](#purpose-images)
- [Палитры](#purpose-palettes)

<a id="purpose-images"></a>
## Чтение и создание изображений

HDF5 хранит изображение как dataset с соглашениями о размерах и представлении цвета. Можно создать восьмибитное индексное изображение или 24-битное RGB, затем прочитать пиксели и сведения о формате.

- `image\hdf5\H5IMget_image_info` — Получить сведения об изображении dset_name в файле или группе loc_id.
- `image\hdf5\H5IMis_image` — Проверить, является ли набор dset_name в файле или группе loc_id изображением по спецификации HDF5 Image and Palette.
- `image\hdf5\H5IMmake_image_24bit` — Создать и записать 24-битное изображение dset_name в файле или группе loc_id.
- `image\hdf5\H5IMmake_image_8bit` — Создать и записать 8-битное изображение dset_name в файле или группе loc_id.
- `image\hdf5\H5IMread_image` — Прочитать изображение dset_name из файла или группы loc_id.

<a id="purpose-palettes"></a>
## Палитры

Палитра — отдельный dataset цветов, связанный с изображением. Индекс пикселя выбирает строку палитры; одно изображение может иметь несколько таких связей.

Индексное изображение использует два цвета: индекс 0 выбирает красный, индекс 1 — зелёный. Палитра и индексы хранятся раздельно.

```lmx
IndexedImage:
    [2][3]u8: palette [[255 0 0] [0 255 0]]
    [4]u8: pixels [0 1 1 0]
```

- `image\hdf5\H5IMget_npalettes` — Получить число палитр, связанных с изображением image_name.
- `image\hdf5\H5IMget_palette` — Получить палитру изображения image_name по индексу pal_number, считая от нуля.
- `image\hdf5\H5IMget_palette_info` — Получить размеры палитры изображения image_name по индексу pal_number, считая от нуля.
- `image\hdf5\H5IMis_palette` — Проверить, является ли набор dset_name в файле или группе loc_id палитрой по спецификации HDF5 Image and Palette.
- `image\hdf5\H5IMlink_palette` — Прикрепить палитру pal_name к изображению image_name.
- `image\hdf5\H5IMmake_palette` — Создать и записать палитру pal_name.
- `image\hdf5\H5IMunlink_palette` — Отсоединить палитру от изображения image_name.

[Все группы операторов](../operators.ru.md)
