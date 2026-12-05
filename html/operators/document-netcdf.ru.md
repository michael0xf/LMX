# Многомерные научные данные

Многомерные научные данные — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L83783) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L93103) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `parent_ncid`, `grp_ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `path`, `full_name`, `grp_name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `dirs`, `pathlen`, `sep`, `lenp`, `numgrps`, `ncids`, `new_ncid`, `grpid` | Места для идентификаторов групп и их числа или длины полного имени; path/dirs-помощники разбирают компоненты пути с заданным разделителем. |

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L108402)
- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L108418)
- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L108419)
- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L108420)
- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L108421)
- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L108422)
- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L108435)
- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L108481)
- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/document.lm2#L108501)
- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L108631)
- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L108632)
- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L108633)
- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L108634)
- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L108635)
- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L108636)
- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L108637)
- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L108644)
- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L108683)
- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L108684)
- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L108685) — Заменить текущую внутреннюю последовательность путей заданной последовательностью каталогов.
- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L108784)
- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L108821) — Добавить каталог в конец списка путей поиска плагинов.
- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L108822) — Очистить содержимое объекта `NCPluginList`.
- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L108823) — Разобрать строку с завершающим NUL в последовательность каталогов пути.
- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L108824) — Разобрать строку с явной длиной в последовательность каталогов пути.
- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L108825) — Добавить каталог в начало списка путей поиска плагинов.
- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L108826)
- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L108827)
- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L108828)
- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L108829) — Задать глобальный список каталогов поиска плагинов строкой с разделителем «;».
- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L108830) — Объединить вектор каталогов в строку с разделителями.
- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L109221)
- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L109778)

<a id="purpose-dimensions"></a>
## Измерения и размеры

Измерение задаёт имя и длину одной оси. Переменная использует список идентификаторов измерений; неограниченное измерение допускает увеличение длины при записи.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | Измерение и его длина; переменная получает массив dimids из ndims элементов. Include_parents включает измерения родительских групп в запрос. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L108415)
- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108440)
- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L108448)
- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L108454)
- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108479)
- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L108620)
- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L108621)
- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L108622)
- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L108623)
- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L108624)
- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L108649)
- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L108650)
- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L108667)
- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L108783)
- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L108838)
- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/document.lm2#L108839)
- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L108840)
- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L108841)
- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L108931)
- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L109200)
- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L109201)
- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L109202)
- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L109203)
- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L109225)
- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L109228)
- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L109749)

<a id="purpose-storage"></a>
## Хранилище, фильтры и cache

Выравнивание, chunk cache и фильтры настраивают хранение и доступ. Параметры файла и параметры отдельной переменной действуют в разных областях.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Ёмкость и число элементов chunk cache, политика вытеснения, выравнивание или фильтр с массивом параметров. Inq получает текущие настройки, set/def задаёт новые. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Места для текущих параметров выравнивания, режим открытия и получаемый ID файла; mem описывает источник в памяти, info — дополнительные параметры параллельного открытия. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L108395)
- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L108469)
- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L108506)
- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108522)
- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L108523)
- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L108608)
- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L108628)
- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L108680)
- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L108786)
- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L108787)
- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L108788)
- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L108792)
- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L108794)
- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L108809)
- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L108814)
- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L108815)

<a id="purpose-support"></a>
## Вспомогательные списки, строки и данные

Вспомогательные массивы, списки и описания полей обслуживают составные данные netCDF. Файловые помощники читают и сохраняют байтовые блоки; их буферы имеют отдельное время жизни.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename`, `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypeid` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vs`, `l`, `pos`, `elem`, `index`, `content`, `contents`, `memory` | Вспомогательный список/диапазон, индекс элемента и хранимые данные. Для байтового содержимого передают длину; typed-data helpers дополнительно получают тип и число элементов. |

- [`document\netcdf\nc_advise`](../../docs/core_catalog/bindings/document.lm2#L108467)
- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L108807)
- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L108812)
- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L108831)
- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L108835)
- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L109780)
- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L109781)
- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/document.lm2#L109782)
- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L109783)
- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/document.lm2#L109784)
- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L109785)
- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/document.lm2#L109786)
- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/document.lm2#L109787)
- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/document.lm2#L109788)
- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/document.lm2#L109789)
- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/document.lm2#L109790)
- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/document.lm2#L109791)
- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/document.lm2#L109792)
- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/document.lm2#L109793)
- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/document.lm2#L109794)
- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/document.lm2#L109795)
- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L109796)
- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/document.lm2#L109797)
- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/document.lm2#L109798)
- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L109799)
- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L109800)
- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/document.lm2#L109801)

[Все группы операторов](../operators.ru.md)
