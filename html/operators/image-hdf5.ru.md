# Изображения в HDF5

Изображения в HDF5 — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65486) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`image\hdf5\H5IMget_image_info`](../../docs/core_catalog/bindings/image.lm2#L65725)

  --------------------------------------------------------- H5IMget_image_info() получает информацию об изображении с именем `dset_name`, прикрепленном к файлу или группе, указанной идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMget_image_info`](../../docs/core_catalog/bindings/image.lm2#L65725):**

  ```lm2
  image\hdf5\hdf5\H5IMget_image_info(input_loc_id input_dset_name input_width input_height input_planes input_interlace input_npals)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMget_image_info

  Цель: Получает информацию о dataset изображения (размеры, режим чересстрочной развертки и количество связанных палитр).

  </details>

  **Реализация C:** [H5IM.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-200)

  Источник: [H5IM.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-186) · [H5IMpublic.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:65706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6f8c147afed5cdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMis_image`](../../docs/core_catalog/bindings/image.lm2#L65549)

  ------------------------------------------------------------------------- H5IMis_image() запрашивает, является ли dataset с именем `dset_name`, прикрепленный к файлу или группе, указанной идентификатором loc_id, изображением, основанным на спецификации изображения и палитры HDF5.

  **Результат:** \htri_t

  правда, ложь, неудача

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMis_image`](../../docs/core_catalog/bindings/image.lm2#L65549):**

  ```lm2
  image\hdf5\hdf5\H5IMis_image(input_loc_id input_dset_name)
  ```

  <a id="worked-capi_93f9ecfbec992cf9"></a>
  **Пример на LMX · `H5IMis_image`**

  Проверим ответ HDF5 после `H5IMis_image`.

  ```lm2
  image\hdf5\hdf5\H5HL_DLL_herr_t: status := image\hdf5\hdf5\H5IMis_image(loc_id dset_name)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMis_image

  Цель:

  </details>

  **Реализация C:** [H5IM.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-1078)

  Источник: [H5IM.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-1064) · [H5IMpublic.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-331) · [Адаптер LMX: image.lm2:65537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_93f9ecfbec992cf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMmake_image_24bit`](../../docs/core_catalog/bindings/image.lm2#L65617)

  ------------------------------------------------------------------------- H5IMmake_image_24bit() создает и записывает dataset с именем dset_name, прикрепленный к файлу или группе, указанной идентификатором `loc_id.`. Эта function определяет изображение истинного цвета, соответствующее спецификации изображения и палитры HDF5. function предполагает, что данные изображения имеют type #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  Размеры в режиме чересстрочной развертки в dataspace INTERLACE_PIXEL [высота][ширина][компоненты пикселей] INTERLACE_PLANE [компоненты пикселей][высота][ширина]

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMmake_image_24bit`](../../docs/core_catalog/bindings/image.lm2#L65617):**

  ```lm2
  image\hdf5\hdf5\H5IMmake_image_24bit(input_loc_id input_dset_name input_width input_height input_interlace input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настоящее цветное изображение — это изображение, в котором память пикселей содержит несколько цветовых плоскостей. В цветовой модели 24 bit RGB эти плоскости имеют красный, зеленый и синий цвета. В полноцветном изображении stream byte может храниться несколькими различными способами, что определяет режим чересстрочной развертки (или чередования).

  Наиболее часто используемые type режима чересстрочной развертки 2 — это чересстрочная развертка по пикселям и чересстрочная развертка по плоскости. В примере цветовой модели 24 bit RGB чересстрочная развертка по плоскости означает, что сначала сохраняются все красные компоненты для всего dataset, затем все зеленые компоненты, а затем все синие компоненты. Чересстрочная развертка по пикселям в этом примере означает, что для каждого пикселя определена последовательность красного, зеленого и синего.

  В этой function режим чересстрочной развертки определяется parameter interlace — string, которая может иметь значения INTERLACE_PIXEL или INTERLACE_PLANE.

  -------------------------------------------------------------------------
  function: H5IMmake_image_24bit

  Цель:

  </details>

  **Реализация C:** [H5IM.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-80)

  Источник: [H5IM.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-62) · [H5IMpublic.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:65596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0ade78b2fc615dd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMmake_image_8bit`](../../docs/core_catalog/bindings/image.lm2#L65639)

  ------------------------------------------------------------------------- H5IMmake_image_8bit() создает и записывает dataset с именем dset_name, прикрепленный к файлу или группе, указанным идентификатором `loc_id.`. Атрибуты, соответствующие спецификации изображения и палитры HDF5 для индексированного изображения, прикрепляются к dataset, таким образом идентифицируя его как изображение. Данные изображения имеют type #H5T_NATIVE_UCHAR. Индексированное изображение — это изображение, в котором каждое storage информации о пикселях является index табличной палитры.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMmake_image_8bit`](../../docs/core_catalog/bindings/image.lm2#L65639):**

  ```lm2
  image\hdf5\hdf5\H5IMmake_image_8bit(input_loc_id input_dset_name input_width input_height input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMmake_image_8bit

  Цель: Создает и записывает образ битового образа 8.

  </details>

  **Реализация C:** [H5IM.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-30)

  Источник: [H5IM.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-16) · [H5IMpublic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-97) · [Адаптер LMX: image.lm2:65622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65622)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e7e8d2ae6af030b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMread_image`](../../docs/core_catalog/bindings/image.lm2#L65761)

  ------------------------------------------------------------------------- H5IMread_image() считывает dataset с именем `dset_name`, прикрепленный к файлу или группе, указанной идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMread_image`](../../docs/core_catalog/bindings/image.lm2#L65761):**

  ```lm2
  image\hdf5\hdf5\H5IMread_image(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMread_image

  Назначение: Считывает данные изображения с диска.

  </details>

  **Реализация C:** [H5IM.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-362)

  Источник: [H5IM.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-348) · [H5IMpublic.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-189) · [Адаптер LMX: image.lm2:65748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_441d85ed98a0c408).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-palettes"></a>
## Палитры

Палитра — отдельный dataset цветов, связанный с изображением. Индекс пикселя выбирает строку палитры; одно изображение может иметь несколько таких связей.

Индексное изображение использует два цвета: индекс 0 выбирает красный, индекс 1 — зелёный. Палитра и индексы хранятся раздельно.

```lmx
IndexedImage:
    [2][3]u8: palette := [[255 0 0] [0 255 0]]
    [4]u8: pixels := [0 1 1 0]
```

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `loc_id`, `image_name`, `dset_name`, `pal_name` | Объект HDF5 и имена dataset изображения и палитры. |
| `pal_data`, `pal_dims` | Массив цветов и размерности палитры: число записей и компонентов цвета. |
| `pal_number`, `npals` | Индекс связанной палитры и выходное количество палитр. |

- [`image\hdf5\H5IMget_npalettes`](../../docs/core_catalog/bindings/image.lm2#L65743)

  -------------------------------------------------------------------------- H5IMget_npalettes() получает количество палитр, связанных с изображением, указанным `image_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMget_npalettes`](../../docs/core_catalog/bindings/image.lm2#L65743):**

  ```lm2
  image\hdf5\hdf5\H5IMget_npalettes(input_loc_id input_image_name input_npals)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMget_npalettes

  Цель: Получает количество палитр, связанных с изображением.

  </details>

  **Реализация C:** [H5IM.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-704)

  Источник: [H5IM.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-691) · [H5IMpublic.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-270) · [Адаптер LMX: image.lm2:65730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_82be4e1d59d7de7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMget_palette`](../../docs/core_catalog/bindings/image.lm2#L65680)

  -------------------------------------------------------------------------- H5IMget_palette() получает dataset палитры, идентифицированный `pal_number` (index, начинающийся с нуля), связанный с изображением, указанным `image_name.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMget_palette`](../../docs/core_catalog/bindings/image.lm2#L65680):**

  ```lm2
  image\hdf5\hdf5\H5IMget_palette(input_loc_id input_image_name input_pal_number input_pal_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMget_palette

  Цель: прочитать палитру

  </details>

  **Реализация C:** [H5IM.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-887)

  Источник: [H5IM.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-873) · [H5IMpublic.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-309) · [Адаптер LMX: image.lm2:65665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65665)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33ab86ca06620dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMget_palette_info`](../../docs/core_catalog/bindings/image.lm2#L65660)

  -------------------------------------------------------------------------- H5IMget_palette_info() получает размеры dataset палитры, идентифицированного `pal_number` (index, начинающийся с нуля), связанного с изображением, указанным `image_name.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMget_palette_info`](../../docs/core_catalog/bindings/image.lm2#L65660):**

  ```lm2
  image\hdf5\hdf5\H5IMget_palette_info(input_loc_id input_image_name input_pal_number input_pal_dims)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMget_palette_info

  Цель: Получить информацию о палитре.

  </details>

  **Реализация C:** [H5IM.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-784)

  Источник: [H5IM.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-770) · [H5IMpublic.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-288) · [Адаптер LMX: image.lm2:65644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65644)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_60999b6b8980e7b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMis_palette`](../../docs/core_catalog/bindings/image.lm2#L65560)

  ------------------------------------------------------------------------- H5IMis_palette() запрашивает, является ли dataset с именем `dset_name`, прикрепленный к файлу или группе, указанным идентификатором `loc_id`, палитрой, основанной на спецификации изображения и палитры HDF5.

  **Результат:** \htri_t

  правда, ложь, неудача

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMis_palette`](../../docs/core_catalog/bindings/image.lm2#L65560):**

  ```lm2
  image\hdf5\hdf5\H5IMis_palette(input_loc_id input_dset_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMis_palette

  Цель:

  </details>

  **Реализация C:** [H5IM.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-1097)

  Источник: [H5IM.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-1083) · [H5IMpublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-350) · [Адаптер LMX: image.lm2:65537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a10d797a735c6e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMlink_palette`](../../docs/core_catalog/bindings/image.lm2#L65580)

  ---------------------------------------------------------- H5IMlink_palette() присоединяет палитру с именем `pal_name` к изображению, указанному `image_name.`. dataset изображения может уже иметь или не иметь прикрепленную палитру. Если да, то array ссылок на палитру расширяется и содержит ссылку на новую палитру.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  Изображение (dataset) в файле HDF5 может дополнительно указывать array палитр для просмотра. dataset будет иметь атрибут, который содержит array pointer ссылок на object, которые ссылаются на палитры в файле.

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMlink_palette`](../../docs/core_catalog/bindings/image.lm2#L65580):**

  ```lm2
  image\hdf5\hdf5\H5IMlink_palette(input_loc_id input_image_name input_pal_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMlink_palette

  Цель: эта function присоединяет палитру к существующему dataset изображения.

  </details>

  **Реализация C:** [H5IM.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-453)

  Источник: [H5IM.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-435) · [H5IMpublic.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-231) · [Адаптер LMX: image.lm2:65565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2e0dcca600760f4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMmake_palette`](../../docs/core_catalog/bindings/image.lm2#L65701)

  ------------------------------------------------------------------------- H5IMmake_palette() создает и записывает dataset с именем `pal_name.` Атрибуты, соответствующие спецификации изображения и палитры HDF5, прикрепляются к dataset, таким образом идентифицируя его как палитру. Данные палитры имеют type #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMmake_palette`](../../docs/core_catalog/bindings/image.lm2#L65701):**

  ```lm2
  image\hdf5\hdf5\H5IMmake_palette(input_loc_id input_pal_name input_pal_dims input_pal_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMmake_palette

  Цель: Создает и записывает палитру.

  </details>

  **Реализация C:** [H5IM.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-403)

  Источник: [H5IM.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-389) · [H5IMpublic.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:65685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9e808d7952fd6799).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`image\hdf5\H5IMunlink_palette`](../../docs/core_catalog/bindings/image.lm2#L65591)

  -------------------------------------------------------------------------- H5IMunlink_palette() отделяет палитру от изображения, указанного `image_name.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:
  на основе спецификации изображения и палитры HDF5

  -------------------------------------------------------------------------

  **Форма вызова [`H5IMunlink_palette`](../../docs/core_catalog/bindings/image.lm2#L65591):**

  ```lm2
  image\hdf5\hdf5\H5IMunlink_palette(input_loc_id input_image_name input_pal_name)
  ```

  <a id="worked-capi_0a3a5a9b334a19e2"></a>
  **Пример на LMX · `H5IMunlink_palette`**

  Проверим ответ HDF5 после `H5IMunlink_palette`.

  ```lm2
  image\hdf5\hdf5\H5HL_DLL_herr_t: status := image\hdf5\hdf5\H5IMunlink_palette(loc_id image_name pal_name)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5IMunlink_palette

  Цель: эта function отделяет палитру от существующего dataset изображения.

  </details>

  **Реализация C:** [H5IM.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-614)

  Источник: [H5IM.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IM.c&lang=ru#line-600) · [H5IMpublic.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5IMpublic.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:65565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0a3a5a9b334a19e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md)
