# Табличные данные

Табличные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\table`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L106430) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Содержание

- [Поля и чтение таблицы](#purpose-reading)
- [Запись данных](#purpose-writing)
- [Создание и изменение записей](#purpose-configuration)

<a id="purpose-reading"></a>
## Поля и чтение таблицы

H5TB представляет таблицу HDF5 как записи с именованными полями. Можно прочитать всю таблицу, диапазон записей или выбранные поля по именам либо индексам; описание полей задаёт размещение результата в памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name`, `dset_id`, `table_title` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `nrecords`, `start`, `nfields`, `field_name`, `field_names`, `field_index`, `position` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_offset`, `dst_size`, `field_sizes`, `field_offsets`, `field_type` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf`, `dst_buf`, `fill_data` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/bindings/document.lm2#L106688)

  ---------------------------------------------------------- H5TBget_fill() считывает значения заполнения атрибутов таблицы в buffer `dst_buf` для таблицы, указанной `dset_id` и `dset_name`, расположенной в `loc_id.`

  **Результат:** return value 1 указывает на наличие значения заполнения.
  return value 0 указывает на отсутствие значения заполнения.
  return value <0 указывает на ошибку.

  Успех: правда/ложь, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBAget_fill`](../../docs/core_catalog/bindings/document.lm2#L106688):**

  ```lm2
  document\table\hdf5\H5TBAget_fill(input_loc_id input_dset_name input_dset_id input_dst_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример H5TBAget_fill.c

  -------------------------------------------------------------------------
  function: H5TBAget_fill

  Цель: прочитать значения заполнения атрибутов таблицы.

  </details>

  **Реализация C:** [H5TB.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2842)

  Источник: [H5TB.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2830) · [H5TBpublic.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:106671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106671)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca358577df2c63d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBAget_title`](../../docs/core_catalog/bindings/document.lm2#L106962)

  ------------------------------------------------------------------------- H5TBget_title() возвращает заголовок таблицы, идентифицированной `loc_id`, в buffer `table_title.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBAget_title`](../../docs/core_catalog/bindings/document.lm2#L106962):**

  ```lm2
  document\table\hdf5\H5TBAget_title(input_loc_id input_table_title)
  ```

  <a id="worked-capi_922e0df6f22b67f8"></a>
  **Пример на LMX · `H5TBAget_title`**

  Проверим ответ HDF5 после `H5TBAget_title`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBAget_title(loc_id table_title)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBAget_title

  Цель: Прочитать заголовок таблицы.

  </details>

  **Реализация C:** [H5TB.c:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2820)

  Источник: [H5TB.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2808) · [H5TBpublic.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-705) · [Адаптер LMX: document.lm2:106951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106951)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_922e0df6f22b67f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBdelete_field`](../../docs/core_catalog/bindings/document.lm2#L106560)

  ------------------------------------------------------------------------- H5TBdelete_field() удаляет field с именем `field_name` из таблицы `dset_name.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBdelete_field`](../../docs/core_catalog/bindings/document.lm2#L106560):**

  ```lm2
  document\table\hdf5\H5TBdelete_field(input_loc_id input_dset_name input_field_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- H5TBdelete_field() удаляет field с именем `field_name` из таблицы `dset_name.`

  Примечание: эта function требует, чтобы таблица была заново создана и переписана полностью, и это может привести к появлению некоторого неиспользуемого пространства в файле, а также может занять много времени, если таблица большая.

  -------------------------------------------------------------------------
  function: H5TBdelete_field

  Цель: Удаляет field

  </details>

  **Реализация C:** [H5TB.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2362)

  Источник: [H5TB.c:2350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2350) · [H5TBpublic.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:106546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5aebd550a1f3dde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBget_field_info`](../../docs/core_catalog/bindings/document.lm2#L106541)

  ---------------------------------------------------------- H5TBget_field_info() получает информацию о dataset с именем `dset_name`, прикрепленном к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBget_field_info`](../../docs/core_catalog/bindings/document.lm2#L106541):**

  ```lm2
  document\table\hdf5\H5TBget_field_info(input_loc_id input_dset_name input_field_names input_field_sizes input_field_offsets input_type_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBget_field_info

  Цель: Получить информацию о field

  </details>

  **Реализация C:** [H5TB.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2989)

  Источник: [H5TB.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2977) · [H5TBpublic.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:106519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e449f75908d025a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBget_table_info`](../../docs/core_catalog/bindings/document.lm2#L106921)

  ---------------------------------------------------------- H5TBget_table_info() извлекает измерения таблицы из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBget_table_info`](../../docs/core_catalog/bindings/document.lm2#L106921):**

  ```lm2
  document\table\hdf5\H5TBget_table_info(input_loc_id input_dset_name input_nfields input_nrecords)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBget_table_info

  Цель: Получает количество record и field таблицы.

  </details>

  **Реализация C:** [H5TB.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2908)

  Источник: [H5TB.c:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-2896) · [H5TBpublic.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:106907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9e6b3eaf3ba7654).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBinsert_field`](../../docs/core_catalog/bindings/document.lm2#L106586)

  ------------------------------------------------------------------------- H5TBinsert_field() вставляет новое field с именем `field_name` в таблицу `dset_name.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBinsert_field`](../../docs/core_catalog/bindings/document.lm2#L106586):**

  ```lm2
  document\table\hdf5\H5TBinsert_field(input_loc_id input_dset_name input_field_name input_field_type input_position input_fill_data input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- H5TBinsert_field() вставляет новое field с именем `field_name` в таблицу `dset_name.`

  Примечание: эта function требует, чтобы таблица была заново создана и перезаписана целиком, и это может привести к появлению некоторого неиспользуемого пространства в файле, а также может занять много времени, если таблица большая.

  -------------------------------------------------------------------------
  function: H5TBinsert_field

  Цель: вставляет field

  </details>

  **Реализация C:** [H5TB.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1940)

  Источник: [H5TB.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1928) · [H5TBpublic.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-647) · [Адаптер LMX: document.lm2:106565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_62b79a00ec5250d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106719)

  ------------------------------------------------------------------------- array field_index.) field для чтения H5TBread_fields_index() считывает field, идентифицированные `field_index`, из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBread_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106719):**

  ```lm2
  document\table\hdf5\H5TBread_fields_index(input_loc_id input_dset_name input_nfields input_field_index input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBread_fields_index

  Назначение: Чтение field

  </details>

  **Реализация C:** [H5TB.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1005)

  Источник: [H5TB.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-993) · [H5TBpublic.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:106693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106693)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6aaf18747b6e8cbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106614)

  ------------------------------------------------------------------------- H5TBread_fields_name() считывает field, идентифицированные `field_names`, из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBread_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106614):**

  ```lm2
  document\table\hdf5\H5TBread_fields_name(input_loc_id input_dset_name input_field_names input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBread_fields_name

  Назначение: Чтение field

  </details>

  **Реализация C:** [H5TB.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-852)

  Источник: [H5TB.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-840) · [H5TBpublic.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:106591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e8fd141e0202b2ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_records`](../../docs/core_catalog/bindings/document.lm2#L106875)

  ------------------------------------------------------------------------- H5TBread_records() считывает некоторые record, идентифицированные из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBread_records`](../../docs/core_catalog/bindings/document.lm2#L106875):**

  ```lm2
  document\table\hdf5\H5TBread_records(input_loc_id input_dset_name input_start input_nrecords input_type_size input_dst_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBread_records

  Цель: Чтение record

  </details>

  **Реализация C:** [H5TB.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-790)

  Источник: [H5TB.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-778) · [H5TBpublic.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:106853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_62bcf05ec8209220).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBread_table`](../../docs/core_catalog/bindings/document.lm2#L106946)

  ------------------------------------------------------------------------- H5TBread_table() считывает таблицу с именем dset_name, прикрепленную к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBread_table`](../../docs/core_catalog/bindings/document.lm2#L106946):**

  ```lm2
  document\table\hdf5\H5TBread_table(input_loc_id input_dset_name input_dst_size input_dst_offset input_dst_sizes input_dst_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBread_table

  Цель: Читает таблицу.

  </details>

  **Реализация C:** [H5TB.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-721)

  Источник: [H5TB.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-709) · [H5TBpublic.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:106926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d9610425e9a03995).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-writing"></a>
## Запись данных

Перезапись записей сохраняет структуру таблицы и заменяет данные начиная с указанного индекса. Для записи отдельных полей передают их имена или индексы и соответствующее размещение буфера.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `start`, `nrecords`, `nfields`, `field_names`, `field_index` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/bindings/document.lm2#L106823)

  ------------------------------------------------------------------------- H5TBwrite_records() перезаписывает record, начиная с нулевой позиции index таблицы с именем `dset_name`, прикрепленной к object, указанному идентификатором `loc_id.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Использует offset memory.

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBwrite_records`](../../docs/core_catalog/bindings/document.lm2#L106823):**

  ```lm2
  document\table\hdf5\H5TBwrite_records(input_loc_id input_dset_name input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <a id="worked-capi_9075c7fb5f39c955"></a>
  **Пример на LMX · `H5TBwrite_records`**

  Проверим ответ HDF5 после `H5TBwrite_records`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBwrite_records(loc_id dset_name start nrecords type_size field_offset dst_sizes buf)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBwrite_records

  Цель: Записывает записи

  </details>

  **Реализация C:** [H5TB.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-313)

  Источник: [H5TB.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-301) · [H5TBpublic.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:106800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106800)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9075c7fb5f39c955).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106751)

  -------------------------------------------------------------------------- array field_index. H5TBwrite_fields_index() перезаписывает одно или несколько field, указанных `field_index`, buffer `buf` из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Использует offset memory.

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBwrite_fields_index`](../../docs/core_catalog/bindings/document.lm2#L106751):**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_index(input_loc_id input_dset_name input_nfields input_field_index input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBwrite_fields_index

  Цель: Записывает field

  </details>

  **Реализация C:** [H5TB.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-560)

  Источник: [H5TB.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-548) · [H5TBpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:106724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106724)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e313e7de1973f7b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106643)

  ---------------------------------------------------------- H5TBwrite_fields_name() перезаписывает одно или несколько field, указанных в `field_names`, данными в `buf` из dataset с именем `dset_name`, прикрепленного к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBwrite_fields_name`](../../docs/core_catalog/bindings/document.lm2#L106643):**

  ```lm2
  document\table\hdf5\H5TBwrite_fields_name(input_loc_id input_dset_name input_field_names input_start input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBwrite_fields_name

  Цель: Записывает field

  </details>

  **Реализация C:** [H5TB.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-401)

  Источник: [H5TB.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-389) · [H5TBpublic.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:106619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106619)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83cc1476aa59ffaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-configuration"></a>
## Создание и изменение записей

Создание задаёт поля и исходные записи таблицы. Добавление, вставка и удаление меняют набор записей; объединение создаёт таблицу из данных двух источников.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name`, `dset_name1`, `dset_name2`, `loc_id1`, `loc_id2`, `dset_name3`, `table_title` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `nrecords`, `start`, `start1`, `start2`, `nfields`, `field_names` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_size`, `dst_offset`, `field_types` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf`, `fill_data`, `chunk_size`, `compress` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/bindings/document.lm2#L106795)

  ------------------------------------------------------------------------- H5TBadd_records_from() добавляет record из dataset с именем dset_name1 в dataset с именем `dset_name2.`. Обе таблицы прикреплены к object, указанному идентификатором loc_id.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBadd_records_from`](../../docs/core_catalog/bindings/document.lm2#L106795):**

  ```lm2
  document\table\hdf5\H5TBadd_records_from(input_loc_id input_dset_name1 input_start1 input_nrecords input_dset_name2 input_start2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBadd_records_from

  Цель: Добавить record из первой таблицы во вторую таблицу.

  </details>

  **Реализация C:** [H5TB.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1463)

  Источник: [H5TB.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1451) · [H5TBpublic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:106776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106776)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4e8afa64ba4396b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBappend_records`](../../docs/core_catalog/bindings/document.lm2#L106902)

  ------------------------------------------------------------------------- H5TBappend_records() добавляет record в конец таблицы с именем `dset_name`, прикрепленной к object, указанному идентификатором `loc_id.`. dataset расширяется для хранения новых record.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Использует offset memory.

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBappend_records`](../../docs/core_catalog/bindings/document.lm2#L106902):**

  ```lm2
  document\table\hdf5\H5TBappend_records(input_loc_id input_dset_name input_nrecords input_type_size input_field_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C. В противном случае его можно получить, вызвав H5TBget_field_info(), если он еще не известен.

  -------------------------------------------------------------------------
  function: H5TBappend_records

  Цель: Добавляет record в таблицу.

  </details>

  **Реализация C:** [H5TB.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-252)

  Источник: [H5TB.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-240) · [H5TBpublic.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:106880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_62f4506d51860708).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/bindings/document.lm2#L106666)

  ------------------------------------------------------------------------- H5TBcombine_tables() объединяет записи из двух dataset с именами dset_name1 и `dset_name2` в новую таблицу с именем dset_name3. Эти таблицы могут находиться в разных файлах, идентифицируемых `loc_id1` и `loc_id2` (идентификаторы получены с помощью H5Fcreate()). Они также могут находиться в одном файле. В этом случае для обоих parameter используется один и тот же идентификатор loc_id1 и `loc_id2.`. Если используются два файла, третья таблица записывается в первый файл.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBcombine_tables`](../../docs/core_catalog/bindings/document.lm2#L106666):**

  ```lm2
  document\table\hdf5\H5TBcombine_tables(input_loc_id1 input_dset_name1 input_loc_id2 input_dset_name2 input_dset_name3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBcombine_tables

  Цель: Объединить record из двух таблиц в третью.

  </details>

  **Реализация C:** [H5TB.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1588)

  Источник: [H5TB.c:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1576) · [H5TBpublic.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-617) · [Адаптер LMX: document.lm2:106648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_075453d797ecb596).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBdelete_record`](../../docs/core_catalog/bindings/document.lm2#L106771)

  ------------------------------------------------------------------------- H5TBdelete_record() удаляет nrecords количество record, начиная с `start`, из середины таблицы `dset_name` ("pulling up"  все record после него).

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBdelete_record`](../../docs/core_catalog/bindings/document.lm2#L106771):**

  ```lm2
  document\table\hdf5\H5TBdelete_record(input_loc_id input_dset_name input_start input_nrecords)
  ```

  <a id="worked-capi_14386abbf30561c6"></a>
  **Пример на LMX · `H5TBdelete_record`**

  Проверим ответ HDF5 после `H5TBdelete_record`.

  ```lm2
  document\table\hdf5\H5HL_DLL_herr_t: status := document\table\hdf5\H5TBdelete_record(loc_id dset_name start nrecords)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5TBdelete_record

  Цель: Удалить record из середины таблицы ("pulling up" все record после нее)

  </details>

  **Реализация C:** [H5TB.c:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1157)

  Источник: [H5TB.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1147) · [H5TBpublic.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:106756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_14386abbf30561c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBinsert_record`](../../docs/core_catalog/bindings/document.lm2#L106849)

  -------------------------------------------------------------------------- H5TBinsert_record() вставляет record в середину таблицы ("pushing down" все record после нее)

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Использует offset memory.

  -------------------------------------------------------------------------

  **Форма вызова [`H5TBinsert_record`](../../docs/core_catalog/bindings/document.lm2#L106849):**

  ```lm2
  document\table\hdf5\H5TBinsert_record(input_loc_id input_dset_name input_start input_nrecords input_dst_size input_dst_offset input_dst_sizes input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_size можно получить с помощью `sizeof`(), если доступна предопределенная structure C, в противном случае используйте H5Tget_size() для составного datatype.

  -------------------------------------------------------------------------
  function: H5TBinsert_record

  Цель: Вставляет record в середину таблицы ("pushing down" все record после нее)

  </details>

  **Реализация C:** [H5TB.c:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1315)

  Источник: [H5TB.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-1303) · [H5TBpublic.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:106828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22f3e9d5099115f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\table\H5TBmake_table`](../../docs/core_catalog/bindings/document.lm2#L106514)

  ------------------------------------------------------------------------- H5TBmake_table() создает и записывает dataset с именем dset_name, прикрепленный к object, указанному идентификатором loc_id.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.
  -------------------------------------------------------------------------

  **Форма вызова [`H5TBmake_table`](../../docs/core_catalog/bindings/document.lm2#L106514):**

  ```lm2
  document\table\hdf5\H5TBmake_table(input_table_title input_loc_id input_dset_name input_nfields input_nrecords input_type_size input_field_names input_field_offset input_field_types input_chunk_size input_fill_data input_compress input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_size можно получить с помощью `sizeof`(), если данные хранятся в предопределенной структуре C.  В противном случае `type_size` следует рассчитывать на основе максимального offset в `field_offset`, размера соответствующего datatype в `field_types` и любых byte заполнения, необходимых после этого field.

  -------------------------------------------------------------------------
  function: H5TBmake_table

  Цель: составить таблицу.

  </details>

  **Реализация C:** [H5TB.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-47)

  Источник: [H5TB.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TB.c&lang=ru#line-38) · [H5TBpublic.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5TBpublic.h&lang=ru#line-130) · [Адаптер LMX: document.lm2:106481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30f69b296f4d21c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md)
