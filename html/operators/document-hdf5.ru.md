# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L45841) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Файлы и драйверы](document-hdf5--files.ru.md) | 197 |
| [Группы, ссылки и объекты](document-hdf5--groups-links.ru.md) | 197 |
| [Типы данных](document-hdf5--datatypes.ru.md) | 81 |
| [Наборы данных](document-hdf5--datasets.ru.md) | 62 |
| [Параметры доступа и хранения](document-hdf5--properties.ru.md) | 284 |

## Содержание

- [Области данных и выбор элементов](#purpose-dataspaces)
- [Атрибуты](#purpose-attributes)
- [Подключение фильтров и расширений](#purpose-plugins)
- [Идентификаторы и управление ресурсами](#purpose-identifiers)
- [Диагностика и асинхронные события](#purpose-errors)

<a id="purpose-dataspaces"></a>
## Области данных и выбор элементов

Dataspace описывает размерности и выбранные элементы, отдельно от самих значений. Сначала задают размер, затем при необходимости выбирают точки или hyperslab; число всех элементов и размер выборки различаются.

| Аргументы | Назначение и использование |
| --- | --- |
| `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `space_id`, `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `sel_iter_id`, `maxdims`, `numpoints`, `startpoint`, `startblock`, `numblocks`, `coord`, `nseq` | Максимальные размерности, координаты точек или диапазон блоков. Итератор выборки возвращает последовательности смещений/длин; maxseq/maxelmts ограничивают один шаг. |
| `start`, `op`, `stride`, `count`, `block` | Start, stride, count и block задают начало, шаг, число блоков и их размер по каждой оси. Op выбирает замену, объединение или пересечение с существующей выборкой. |
| `spaceid`, `buf`, `space1_id`, `space2_id`, `src_id`, `dst_id`, `nalloc`, `offset` | Dataspace или два пространства для сравнения/копирования. Buf/nalloc используется для сериализации описания, elmt_size задаёт размер элемента итератора в байтах. |

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L56333) — Освободить описание области данных.
- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L49572) — Объединить текущую выборку space_id с прямоугольными блоками start, stride, count и block; вернуть новое описание области.
- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L49524) — Объединить прямоугольные выборки space1_id и space2_id заданной операцией и вернуть новое описание области.
- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L56338) — Создать точную копию области данных space_id.
- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/document.lm2#L55221) — Создать область данных заданного класса.
- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L45926) — Создать простую область данных и вернуть её идентификатор.
- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L55237) — Декодировать двоичное описание пространства данных и вернуть новый дескриптор объекта.
- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L52792)
- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L52202) — Закодировать описание пространства данных в двоичный буфер.
- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L55747) — Скопировать форму и размеры области из src_id в dst_id.
- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L56318) — Проверить равенство форм и размеров областей space1_id и space2_id.
- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L48988) — Получить start, stride, count и block регулярной прямоугольной выборки spaceid.
- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L49013) — Получить координаты ограничивающего параллелепипеда текущей выборки.
- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L56373) — Получить число выбранных отдельных точек для последующего получения их списка.
- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L54514) — Получить список выбранных точек области space_id.
- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L54501) — Получить список выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L56378) — Получить число выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L56383) — Получить число элементов текущей выборки области данных.
- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L56388) — Получить вид текущей выборки области space_id.
- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L49001) — Получить текущие и максимальные размеры измерений space_id в dims и maxdims.
- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L56343) — Получить число измерений области данных.
- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L56348) — Получить число элементов области space_id.
- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L56353) — Получить класс области данных space_id.
- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L56393) — Проверить, является ли прямоугольная выборка spaceid регулярной.
- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L56358) — Проверить, является ли область данных простой.
- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L49529) — Изменить прямоугольную выборку space1_id операцией op со второй выборкой space2_id.
- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L50866) — Задать смещение простой области данных space_id.
- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L56296) — Закрыть итератор выборки sel_iter_id и освободить его состояние.
- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L54276) — Создать итератор выборки на первом выбранном элементе области данных.
- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L54233) — Получить последовательность пар смещение—длина для выбранных элементов в порядке итератора sel_iter_id.
- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L56307) — Вернуть итератор выборки в начальное состояние для повторного обхода.
- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L50877) — Сдвинуть выборку на заданное логическое смещение внутри области данных.
- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L56398) — Выбрать всю область данных dspace_id.
- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L55752) — Скопировать выборку со смещением из src_id в dst_id.
- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L49662) — Выбрать отдельные элементы массива в области space_id.
- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L49577) — Добавить прямоугольную область к текущей выборке space_id.
- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L52987) — Проверить пересечение выборки space_id с блоком от start до end.
- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L56403) — Очистить выборку space_id, оставив ноль выбранных элементов.
- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L56431) — Вычислить пересечение двух выборок и спроецировать его в третью выборку.
- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L56323) — Проверить совпадение числа измерений и формы двух выборок.
- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L56408) — Проверить, помещается ли выборка space_id в области данных с учётом текущего смещения.
- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L56363) — Установить класс H5S_NULL и удалить сведения о размерах области данных.
- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L48764) — Задать новые размеры существующей области данных.
- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L45913) — Задать ограничения размеров списков свободной памяти всех видов.

<a id="example-capi_ca1d117fae20616d"></a>
### Пример: `document\hdf5\H5Sget_simple_extent_npoints`

Подсчёт всех точек простого двумерного dataspace размером 2 × 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\hdf5\hdf5\prepared\H5Sget_simple_extent_npoints(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_space_id` | Корректный `hid_t`, возвращённый успешным `H5Screate_simple` с `rank = 2`, `dims = [2,3]` и `maxdims = NULL`. |

Условия примера:

- Пример владеет идентификатором пространства данных и закрывает его через `H5Sclose` после запроса. Файл HDF5 не требуется.

В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L62)

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут прикрепляет небольшое типизированное значение к объекту HDF5. Для чтения или записи его открывают по имени либо индексу, затем закрывают полученный идентификатор.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `attr_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name`, `old_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `lapl_id`, `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func`, `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `buf`, `idx`, `ainfo`, `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L55560) — Закрыть доступ к атрибуту через `attr_id` и освободить идентификатор.
- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L47261)
- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L51618)
- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L52244) — Создать атрибут `attr_name` у объекта `loc_id`.
- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L46743)
- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L52042) — Создать атрибут `attr_name` у объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L46800)
- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L50290) — Удалить атрибут `attr_name` из файла, набора данных, группы или именованного типа данных.
- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51859) — Удалить атрибут объекта по его позиции в индексе.
- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L52189) — Удалить атрибут `attr_name` у объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L50391) — Проверить наличие атрибута `attr_name` у объекта `obj_id`.
- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L47141)
- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L52215) — Проверить наличие атрибута `attr_name` у объекта.
- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L46908)
- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L55565) — Получить идентификатор списка свойств создания атрибута `attr_id`.
- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L49687) — Получить сведения об атрибуте по идентификатору `attr_id`.
- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51929) — Получить сведения об атрибуте объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L52274) — Получить сведения об атрибуте `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L54077) — Получить имя атрибута `attr_id`.
- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51311) — Получить имя атрибута объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L56021) — Получить число атрибутов объекта `loc_id`.
- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L55570) — Получить копию пространства данных атрибута.
- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L55575) — Получить объём хранения, необходимый атрибуту `attr_id`.
- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L55580) — Получить копию типа данных атрибута.
- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L52360)
- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L49400)
- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L51055)
- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L53179) — Открыть существующий атрибут `attr_name` объекта `obj_id`.
- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L47607)
- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51946) — Открыть существующий атрибут объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L46688)
- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L51371) — Открыть существующий атрибут `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L47402)
- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L54592) — Открыть атрибут объекта `loc_id`.
- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L50323) — Открыть атрибут `name` объекта `loc_id`.
- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/document.lm2#L53722) — Прочитать атрибут `attr_id`.
- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L46817)
- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/document.lm2#L52744) — Изменить имя атрибута в расположении `loc_id`.
- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L47125)
- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L52288) — Изменить имя атрибута объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L46926)
- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L53727) — Записать атрибут `attr_id`.
- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L46833)
- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L55007) — Выделить буфер указанного размера, который впоследствии сможет освободить HDF5.
- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/document.lm2#L45973) — Зарегистрировать callback, вызываемый при завершении работы HDF5.

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

Плагины расширяют фильтры и другие механизмы HDF5. Список путей задаёт порядок поиска, а маска загрузки определяет разрешённые категории плагинов.

| Аргументы | Назначение и использование |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | Путь и позиция в списке поиска плагинов; маска разрешает категории загрузки. Filter/cls задаёт фильтр или его описание, config_flags сообщает его возможности. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L55503) — Добавить путь поиска плагинов в конец списка.
- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/document.lm2#L55115) — Получить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L55454) — Получить маску разрешённых типов плагинов, например фильтров и драйверов VOL.
- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L55145)
- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L55150)
- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L48442) — Вставить путь поиска плагинов по индексу, сдвинув последующие пути.
- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L55508) — Добавить путь поиска плагинов в начало списка.
- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L56638) — Удалить путь поиска плагинов по индексу и сдвинуть последующие пути.
- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L48447) — Заменить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L56670) — Разрешить или запретить загрузку отдельных типов плагинов.
- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L55444) — Получить число путей поиска плагинов.
- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L45893) — Проверить доступность фильтра приложению.
- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L45938) — Получить сведения о фильтре.
- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L55262)
- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L45898) — Удалить регистрацию фильтра.

<a id="purpose-identifiers"></a>
## Идентификаторы и управление ресурсами

Идентификатор обозначает открытый объект и его категорию. Счётчики ссылок управляют временем жизни; общие средства библиотеки также настраивают память и читают сведения о сборке.

| Аргументы | Назначение и использование |
| --- | --- |
| `map_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `key_mem_type_id`, `val_mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dxpl_id`, `lcpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `type`, `id`, `key`, `value`, `key_type_id`, `val_type_id`, `object`, `free_func` | Идентификатор и его категория либо ключ/значение HDF5 map. Регистрация связывает object с категорией и free_func; force управляет принудительной очисткой группы идентификаторов. |

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L46000) — Удалить все идентификаторы заданного типа type.
- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L55954) — Уменьшить счётчик ссылок объекта id.
- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L55196) — Уменьшить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L55201) — Удалить тип идентификаторов вместе со всеми идентификаторами этого типа.
- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L55959) — Получить идентификатор файла объекта id.
- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53269) — Получить имя объекта id.
- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L55964) — Получить счётчик ссылок объекта id.
- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L55969) — Получить тип объекта id.
- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L55206) — Получить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L55974) — Увеличить счётчик ссылок объекта id.
- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L55211) — Увеличить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L55979) — Проверить действительность идентификатора id.
- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L46037) — Вызвать callback op для каждого идентификатора типа type.
- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L46060) — Получить число идентификаторов типа type.
- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L49113) — Проверить принадлежность id типу type и вернуть указатель на соответствующую память.
- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L46071) — Создать идентификатор объекта.
- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L46105) — Создать идентификатор будущего объекта.
- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L55078) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L55090) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L49118) — Удалить идентификатор после проверки его принадлежности типу type.
- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L46025) — Найти среди идентификаторов заданного типа объект, удовлетворяющий условию func.
- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L55216) — Проверить, зарегистрирован ли тип идентификаторов type.
- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L56084) — Закрыть отображение map_id и освободить его ресурсы.
- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L47327)
- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L51185) — Создать отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L56047) — Создать безымянное отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L46972)
- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L53559) — Удалить пару по ключу из map_id; ключ типа key_mem_type_id при необходимости преобразуется к типу ключей отображения.
- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L53609) — Проверить наличие ключа в отображении map_id.
- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/document.lm2#L53639) — Получить значение ключа key из map_id; типы буферов ключа и значения задаются key_mem_type_id и val_mem_type_id.
- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L56089) — Получить идентификатор копии списка свойств доступа к map_id.
- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L47161)
- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L53167) — Получить число пар ключ—значение в map_id.
- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L56094) — Получить идентификатор копии списка свойств создания map_id.
- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L56099) — Получить идентификатор типа ключей отображения map_id в файловом представлении.
- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L56104) — Получить идентификатор типа значений отображения map_id в файловом представлении.
- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L51356) — Обойти пары ключ—значение отображения map_id, вызывая op для каждой пары.
- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L51259) — Обойти пары ключ—значение именованного отображения, вызывая op для каждой пары.
- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L53131) — Открыть отображение name в области loc_id.
- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L47575)
- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/document.lm2#L53644) — Добавить пару ключ—значение в map_id или заменить значение существующего ключа.
- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L47166)
- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/document.lm2#L56650) — Проверить совпадение версии HDF5, использованной при компиляции, с версией подключённой библиотеки.
- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/document.lm2#L55155) — Записать данные на диск, закрыть открытые объекты HDF5 и освободить занятую память.
- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L55377) — Проверить, завершается ли работа HDF5.
- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L55387) — Проверить, собрана ли HDF5 с поддержкой безопасной работы из нескольких потоков.

<a id="purpose-errors"></a>
## Диагностика и асинхронные события

Стек ошибок хранит подробности неудачных операций. Event set собирает асинхронные действия и позволяет дождаться их завершения, отменить их или получить сведения об ошибках.

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `func`, `client_data`, `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `err_stack`, `stack_id`, `msg`, `estack_id`, `direction`, `size`, `maj`, `min` | Стек ошибок, направление его обхода и сообщение с major/minor-кодами. Stream задаёт вывод диагностики, file/line — место возникновения. |
| `es_id`, `err_occurred`, `request`, `requests`, `timeout`, `num_in_progress`, `num_not_canceled` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L52522) — Попытаться отменить операции набора событий es_id.
- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L55802) — Закрыть доступ к набору событий es_id.
- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L55125) — Создать набор событий и вернуть его идентификатор.
- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L55019) — Освободить массив структур `H5ES_err_info_t`.
- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L49901) — Получить число событий в наборе es_id.
- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L49934) — Получить число неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L54064) — Получить сведения о неуспешных операциях набора событий es_id.
- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L49923) — Проверить наличие неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L49912) — Получить накопленное число операций с момента создания набора событий es_id.
- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L49450)
- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L53763)
- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L48887) — Зарегистрировать callback завершения операции в наборе событий.
- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L48892) — Зарегистрировать callback добавления операции в набор событий.
- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L54433) — Ожидать завершения операций набора событий es_id с заданным ограничением времени.
- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L53505) — Добавить сообщения стека ошибок src_stack_id в стек dst_stack_id.
- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L49879) — Определить, какой тип использует автоматический обработчик ошибок: H5E_auto2_t или H5E_auto1_t.
- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L55130)
- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L55772) — Очистить стек ошибок err_stack; H5E_DEFAULT выбирает стек текущего потока.
- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L55762) — Закрыть идентификатор сообщения об ошибке основного или дополнительного уровня.
- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L56441) — Закрыть стек stack_id и освободить его ресурсы. H5E_DEFAULT закрыть нельзя.
- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L49463) — Добавить сообщение в класс ошибок клиентской библиотеки или приложения.
- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L55135) — Создать пустой стек ошибок и вернуть его идентификатор.
- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L55367)
- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52534) — Получить автоматический обработчик стека estack_id и передаваемые ему client_data.
- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53192) — Получить имя класса ошибок по его идентификатору.
- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L55140) — Скопировать текущий стек ошибок и вернуть идентификатор копии.
- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L45847)
- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L45857)
- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L53042) — Получить текст сообщения об ошибке, его длину и тип.
- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L55792) — Получить число записей в стеке error_stack_id, включая основные и дополнительные сообщения и описания.
- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L50888) — Проверить, приостановлено ли добавление ошибок в стандартный стек или стек приложения.
- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L56446) — Приостановить добавление ошибок в стек.
- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/document.lm2#L53949) — Удалить count записей с вершины стека ошибок err_stack.
- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L55549)
- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L49890) — Напечатать стек ошибок err_stack в поток stream.
- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L46667)
- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/document.lm2#L51404)
- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L55274) — Зарегистрировать класс ошибок клиентской библиотеки или приложения для совместной обработки с ошибками HDF5.
- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L56451) — Возобновить добавление ошибок в стек.
- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L45962)
- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L48904) — Включить или отключить автоматическую печать ошибок стека estack_id.
- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L55782) — Заменить текущий стек копией err_stack_id и закрыть исходный стек err_stack_id.
- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L55615) — Удалить класс ошибок class_id.
- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L46013)
- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L49349) — Обойти стек ошибок err_stack текущего потока, вызывая func для каждой ошибки.

[Все группы операторов](../operators.ru.md)
