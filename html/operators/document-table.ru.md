# Табличные данные

Табличные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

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

- `document\table\H5TBAget_fill` — Прочитать значения заполнения из атрибутов таблицы.
- `document\table\H5TBAget_title` — Прочитать заголовок таблицы.
- `document\table\H5TBdelete_field` — Удалить поле field_name из таблицы dset_name.
- `document\table\H5TBget_field_info` — Получить сведения о полях набора dset_name объекта loc_id.
- `document\table\H5TBget_table_info` — Получить размеры таблицы dset_name объекта loc_id.
- `document\table\H5TBinsert_field` — Вставить поле field_name в таблицу dset_name.
- `document\table\H5TBread_fields_index` — Прочитать поля field_index таблицы dset_name объекта loc_id.
- `document\table\H5TBread_fields_name` — Прочитать поля field_names таблицы dset_name объекта loc_id.
- `document\table\H5TBread_records` — Прочитать выбранные записи таблицы dset_name объекта loc_id.
- `document\table\H5TBread_table` — Прочитать таблицу dset_name объекта loc_id.

<a id="purpose-writing"></a>
## Запись данных

Перезапись записей сохраняет структуру таблицы и заменяет данные начиная с указанного индекса. Для записи отдельных полей передают их имена или индексы и соответствующее размещение буфера.

- `document\table\H5TBwrite_records` — Перезаписать записи таблицы dset_name начиная с индекса start, считая с нуля.
- `document\table\H5TBwrite_fields_index` — Перезаписать поля field_index таблицы dset_name данными из buf.
- `document\table\H5TBwrite_fields_name` — Перезаписать поля field_names таблицы dset_name данными из buf.

<a id="purpose-configuration"></a>
## Создание и изменение записей

Создание задаёт поля и исходные записи таблицы. Добавление, вставка и удаление меняют набор записей; объединение создаёт таблицу из данных двух источников.

- `document\table\H5TBadd_records_from` — Добавить записи набора dset_name1 в набор dset_name2.
- `document\table\H5TBappend_records` — Добавить записи в конец таблицы dset_name объекта loc_id.
- `document\table\H5TBcombine_tables` — Объединить записи dset_name1 и dset_name2 в новую таблицу dset_name3.
- `document\table\H5TBdelete_record` — Удалить nrecords записей начиная со start, сдвинув следующие записи к началу таблицы.
- `document\table\H5TBinsert_record` — Вставить записи в середину таблицы, сдвинув последующие записи к концу.
- `document\table\H5TBmake_table` — Создать и записать таблицу dset_name объекта loc_id.

[Все группы операторов](../operators.ru.md)
