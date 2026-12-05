# Табличные данные

Табличные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\table`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21218) — Прочитать значения заполнения из атрибутов таблицы.
- [`document\table\H5TBAget_title`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21233) — Прочитать заголовок таблицы.
- [`document\table\H5TBdelete_field`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21297) — Удалить поле field_name из таблицы dset_name.
- [`document\table\H5TBget_field_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21326) — Получить сведения о полях набора dset_name объекта loc_id.
- [`document\table\H5TBget_table_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21343) — Получить размеры таблицы dset_name объекта loc_id.
- [`document\table\H5TBinsert_field`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21358) — Вставить поле field_name в таблицу dset_name.
- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21419) — Прочитать поля field_index таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21440) — Прочитать поля field_names таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21460) — Прочитать выбранные записи таблицы dset_name объекта loc_id.
- [`document\table\H5TBread_table`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21479) — Прочитать таблицу dset_name объекта loc_id.

<a id="purpose-writing"></a>
## Запись данных

Перезапись записей сохраняет структуру таблицы и заменяет данные начиная с указанного индекса. Для записи отдельных полей передают их имена или индексы и соответствующее размещение буфера.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `start`, `nrecords`, `nfields`, `field_names`, `field_index` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21537) — Перезаписать записи таблицы dset_name начиная с индекса start, считая с нуля.
- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21496) — Перезаписать поля field_index таблицы dset_name данными из buf.
- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21517) — Перезаписать поля field_names таблицы dset_name данными из buf.

<a id="purpose-configuration"></a>
## Создание и изменение записей

Создание задаёт поля и исходные записи таблицы. Добавление, вставка и удаление меняют набор записей; объединение создаёт таблицу из данных двух источников.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `dset_name`, `dset_name1`, `dset_name2`, `loc_id1`, `loc_id2`, `dset_name3`, `table_title` | Место в файле HDF5, имя таблицы и её заголовок. Суффиксы 1/2/3 различают исходные таблицы и результат объединения. |
| `nrecords`, `start`, `start1`, `start2`, `nfields`, `field_names` | Начальная запись от 0, число записей и выбранные поля. Поля задают списком имён или индексов; position выбирает место вставки нового поля. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_size`, `dst_offset`, `field_types` | Описание записи в памяти: общий размер, байтовые смещения/размеры полей и их типы. Оно связывает последовательность записей в buf с полями таблицы. |
| `buf`, `fill_data`, `chunk_size`, `compress` | Данные записей: read заполняет буфер, write/append получает содержимое. Fill_data задаёт заполнение; chunk_size и compress настраивают хранение создаваемой таблицы. |

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21246) — Добавить записи набора dset_name1 в набор dset_name2.
- [`document\table\H5TBappend_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21263) — Добавить записи в конец таблицы dset_name объекта loc_id.
- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21281) — Объединить записи dset_name1 и dset_name2 в новую таблицу dset_name3.
- [`document\table\H5TBdelete_record`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21311) — Удалить nrecords записей начиная со start, сдвинув следующие записи к началу таблицы.
- [`document\table\H5TBinsert_record`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21376) — Вставить записи в середину таблицы, сдвинув последующие записи к концу.
- [`document\table\H5TBmake_table`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21395) — Создать и записать таблицу dset_name объекта loc_id.

[Все группы операторов](../operators.ru.md)
