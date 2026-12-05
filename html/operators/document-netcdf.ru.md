# Многомерные научные данные

Многомерные научные данные — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md)

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.lm3) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Открытие, создание и завершение](document-netcdf--files.ru.md) | 58 |
| [Типы и составные значения](document-netcdf--types.ru.md) | 58 |
| [Описание переменных](document-netcdf--variables.ru.md) | 71 |
| [Атрибуты](document-netcdf--attributes.ru.md) | 86 |
| [Чтение переменных — 1](document-netcdf--read-01.ru.md) | 300 |
| [Чтение переменных — 2](document-netcdf--read-02.ru.md) | 151 |
| [Запись переменных — 1](document-netcdf--write-01.ru.md) | 300 |
| [Запись переменных — 2](document-netcdf--write-02.ru.md) | 228 |
| [Параллельные операции и запросы](document-netcdf--parallel.ru.md) | 53 |

## Содержание

- [Группы и имена](#purpose-groups)
- [Измерения и размеры](#purpose-dimensions)
- [Хранилище, фильтры и cache](#purpose-storage)
- [Вспомогательные списки, строки и данные](#purpose-support)

<a id="purpose-groups"></a>
## Группы и имена

Группа связывает имена с переменными, измерениями и вложенными группами. Идентификаторы используют в последующих запросах; полное имя и имя относительно родителя различаются.

- `document\netcdf\NC_NOTNC4_def_grp`
- `document\netcdf\NC_NOTNC4_inq_grp_full_ncid`
- `document\netcdf\NC_NOTNC4_inq_grp_parent`
- `document\netcdf\NC_NOTNC4_inq_grpname`
- `document\netcdf\NC_NOTNC4_inq_grpname_full`
- `document\netcdf\NC_NOTNC4_inq_grps`
- `document\netcdf\NC_NOTNC4_rename_grp`
- `document\netcdf\nc_def_grp`
- `document\netcdf\nc_filter_path_query`
- `document\netcdf\nc_inq_grp_full_ncid`
- `document\netcdf\nc_inq_grp_ncid`
- `document\netcdf\nc_inq_grp_parent`
- `document\netcdf\nc_inq_grpname`
- `document\netcdf\nc_inq_grpname_full`
- `document\netcdf\nc_inq_grpname_len`
- `document\netcdf\nc_inq_grps`
- `document\netcdf\nc_inq_path`
- `document\netcdf\nc_plugin_path_get`
- `document\netcdf\nc_plugin_path_ndirs`
- `document\netcdf\nc_plugin_path_set` — Заменить текущую внутреннюю последовательность путей заданной последовательностью каталогов.
- `document\netcdf\nc_rename_grp`
- `document\netcdf\ncaux_plugin_path_append` — Добавить каталог в конец списка путей поиска плагинов.
- `document\netcdf\ncaux_plugin_path_clear` — Очистить содержимое объекта `NCPluginList`.
- `document\netcdf\ncaux_plugin_path_parse` — Разобрать строку с завершающим NUL в последовательность каталогов пути.
- `document\netcdf\ncaux_plugin_path_parsen` — Разобрать строку с явной длиной в последовательность каталогов пути.
- `document\netcdf\ncaux_plugin_path_prepend` — Добавить каталог в начало списка путей поиска плагинов.
- `document\netcdf\ncaux_plugin_path_reclaim`
- `document\netcdf\ncaux_plugin_path_stringget`
- `document\netcdf\ncaux_plugin_path_stringlen`
- `document\netcdf\ncaux_plugin_path_stringset` — Задать глобальный список каталогов поиска плагинов строкой с разделителем «;».
- `document\netcdf\ncaux_plugin_path_tostring` — Объединить вектор каталогов в строку с разделителями.
- `document\netcdf\ncmpi_inq_path`
- `document\netcdf\ncvarrename`

<a id="purpose-dimensions"></a>
## Измерения и размеры

Измерение задаёт имя и длину одной оси. Переменная использует список идентификаторов измерений; неограниченное измерение допускает увеличение длины при записи.

- `document\netcdf\NC_NOTNC4_inq_dimids`
- `document\netcdf\NC_RO_def_dim`
- `document\netcdf\NC_RO_rename_dim`
- `document\netcdf\cdl_hdr_inq_dim`
- `document\netcdf\nc_def_dim`
- `document\netcdf\nc_inq_dim`
- `document\netcdf\nc_inq_dimid`
- `document\netcdf\nc_inq_dimids`
- `document\netcdf\nc_inq_dimlen`
- `document\netcdf\nc_inq_dimname`
- `document\netcdf\nc_inq_unlimdim`
- `document\netcdf\nc_inq_unlimdims`
- `document\netcdf\nc_inq_vardimid`
- `document\netcdf\nc_rename_dim`
- `document\netcdf\ncdimdef`
- `document\netcdf\ncdimid`
- `document\netcdf\ncdiminq`
- `document\netcdf\ncdimrename`
- `document\netcdf\ncmpi_def_dim`
- `document\netcdf\ncmpi_inq_dim`
- `document\netcdf\ncmpi_inq_dimid`
- `document\netcdf\ncmpi_inq_dimlen`
- `document\netcdf\ncmpi_inq_dimname`
- `document\netcdf\ncmpi_inq_unlimdim`
- `document\netcdf\ncmpi_inq_vardimid`
- `document\netcdf\ncmpi_rename_dim`

<a id="purpose-storage"></a>
## Хранилище, фильтры и cache

Выравнивание, chunk cache и фильтры настраивают хранение и доступ. Параметры файла и параметры отдельной переменной действуют в разных областях.

- `document\netcdf\NC_NOOP_inq_filter_avail`
- `document\netcdf\nc_close_memio`
- `document\netcdf\nc_get_alignment`
- `document\netcdf\nc_get_chunk_cache`
- `document\netcdf\nc_get_meta_block_size`
- `document\netcdf\nc_inq_base_pe`
- `document\netcdf\nc_inq_filter_avail`
- `document\netcdf\nc_open_memio`
- `document\netcdf\nc_set_alignment`
- `document\netcdf\nc_set_base_pe`
- `document\netcdf\nc_set_chunk_cache`
- `document\netcdf\nc_set_meta_block_size`
- `document\netcdf\nc_show_metadata`
- `document\netcdf\ncaux_class_alignment`
- `document\netcdf\ncaux_h5filterspec_fix8`
- `document\netcdf\ncaux_h5filterspec_free`

<a id="purpose-support"></a>
## Вспомогательные списки, строки и данные

Вспомогательные массивы, списки и описания полей обслуживают составные данные netCDF. Файловые помощники читают и сохраняют байтовые блоки; их буферы имеют отдельное время жизни.

- `document\netcdf\nc_advise`
- `document\netcdf\ncaux_add_field`
- `document\netcdf\ncaux_dump_data`
- `document\netcdf\ncaux_readfile`
- `document\netcdf\ncaux_writefile`
- `document\netcdf\vlistexpand`
- `document\netcdf\vlistfirst`
- `document\netcdf\vlistfree`
- `document\netcdf\vlistfreeall`
- `document\netcdf\vlistget`
- `document\netcdf\vlistinsert`
- `document\netcdf\vlistnew`
- `document\netcdf\vlistpush`
- `document\netcdf\vlistremove`
- `document\netcdf\vsappend`
- `document\netcdf\vsappendn`
- `document\netcdf\vsclone`
- `document\netcdf\vsexpand`
- `document\netcdf\vsextract`
- `document\netcdf\vsfree`
- `document\netcdf\vsgetp`
- `document\netcdf\vsinsertn`
- `document\netcdf\vsnew`
- `document\netcdf\vsremoven`
- `document\netcdf\vssetalloc`
- `document\netcdf\vssetcontents`
- `document\netcdf\vssetlength`

[Все группы операторов](../operators.ru.md)
