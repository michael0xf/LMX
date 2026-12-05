# Табличные данные

Табличные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Группа: `document\table`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

## Содержание

- [Чтение и разбор таблицы](#purpose-reading)
- [Запись таблицы](#purpose-writing)
- [Параметры разбора и ресурсы](#purpose-configuration)

<a id="purpose-reading"></a>
## Чтение и разбор таблицы

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1397) — Прочитать значения заполнения из атрибутов таблицы.
- [`document\table\H5TBAget_title`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1398) — Прочитать заголовок таблицы.
- [`document\table\H5TBdelete_field`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1402) — Удалить поле field_name из таблицы dset_name.
- [`document\table\H5TBget_field_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1404) — Получить сведения о полях набора dset_name объекта loc_id.
- [`document\table\H5TBget_table_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1405) — Получить размеры таблицы dset_name объекта loc_id.
- [`document\table\H5TBinsert_field`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1406) — Вставить поле field_name в таблицу dset_name.
- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1409) — Прочитать поля field_index таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1410) — Прочитать поля field_names таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1411) — Прочитать выбранные записи таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_table`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1412) — Прочитать таблицу dset_name объекта loc_id.
- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1413) — Перезаписать поля field_index таблицы dset_name данными из buf.
- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1414) — Перезаписать поля field_names таблицы dset_name данными из buf.

<a id="purpose-writing"></a>
## Запись таблицы

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1415) — Перезаписать записи таблицы dset_name начиная с индекса start, считая с нуля.

<a id="purpose-configuration"></a>
## Параметры разбора и ресурсы

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1399) — Добавить записи набора dset_name1 в набор dset_name2.
- [`document\table\H5TBappend_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1400) — Добавить записи в конец таблицы dset_name объекта loc_id.
- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1401) — Объединить записи dset_name1 и dset_name2 в новую таблицу dset_name3.
- [`document\table\H5TBdelete_record`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1403) — Удалить nrecords записей начиная со start, сдвинув следующие записи к началу таблицы.
- [`document\table\H5TBinsert_record`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1407) — Вставить записи в середину таблицы, сдвинув последующие записи к концу.
- [`document\table\H5TBmake_table`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1408) — Создать и записать таблицу dset_name объекта loc_id.

[Все группы операторов](../operators.ru.md)
