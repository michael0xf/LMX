# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20642) — Освободить описание области данных.
- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20654) — Объединить текущую выборку space_id с прямоугольными блоками start, stride, count и block; вернуть новое описание области.
- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20671) — Объединить прямоугольные выборки space1_id и space2_id заданной операцией и вернуть новое описание области.
- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20685) — Создать точную копию области данных space_id.
- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20697) — Создать область данных заданного класса.
- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20709) — Создать простую область данных и вернуть её идентификатор.
- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20723) — Декодировать двоичное описание пространства данных и вернуть новый дескриптор объекта.
- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20735)
- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20749) — Закодировать описание пространства данных в двоичный буфер.
- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20764) — Скопировать форму и размеры области из src_id в dst_id.
- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20777) — Проверить равенство форм и размеров областей space1_id и space2_id.
- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20790) — Получить start, stride, count и block регулярной прямоугольной выборки spaceid.
- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20806) — Получить координаты ограничивающего параллелепипеда текущей выборки.
- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20820) — Получить число выбранных отдельных точек для последующего получения их списка.
- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20832) — Получить список выбранных точек области space_id.
- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20847) — Получить список выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20862) — Получить число выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20874) — Получить число элементов текущей выборки области данных.
- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20886) — Получить вид текущей выборки области space_id.
- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20898) — Получить текущие и максимальные размеры измерений space_id в dims и maxdims.
- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20912) — Получить число измерений области данных.
- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20924) — Получить число элементов области space_id.
- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20936) — Получить класс области данных space_id.
- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20948) — Проверить, является ли прямоугольная выборка spaceid регулярной.
- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20960) — Проверить, является ли область данных простой.
- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20972) — Изменить прямоугольную выборку space1_id операцией op со второй выборкой space2_id.
- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20986) — Задать смещение простой области данных space_id.
- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20999) — Закрыть итератор выборки sel_iter_id и освободить его состояние.
- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21011) — Создать итератор выборки на первом выбранном элементе области данных.
- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21025) — Получить последовательность пар смещение—длина для выбранных элементов в порядке итератора sel_iter_id.
- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21043) — Вернуть итератор выборки в начальное состояние для повторного обхода.
- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21056) — Сдвинуть выборку на заданное логическое смещение внутри области данных.
- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21069) — Выбрать всю область данных dspace_id.
- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21081) — Скопировать выборку со смещением из src_id в dst_id.
- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21094) — Выбрать отдельные элементы массива в области space_id.
- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21109) — Добавить прямоугольную область к текущей выборке space_id.
- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21126) — Проверить пересечение выборки space_id с блоком от start до end.
- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21140) — Очистить выборку space_id, оставив ноль выбранных элементов.
- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21152) — Вычислить пересечение двух выборок и спроецировать его в третью выборку.
- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21166) — Проверить совпадение числа измерений и формы двух выборок.
- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21179) — Проверить, помещается ли выборка space_id в области данных с учётом текущего смещения.
- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21191) — Установить класс H5S_NULL и удалить сведения о размерах области данных.
- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21203) — Задать новые размеры существующей области данных.
- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24565) — Задать ограничения размеров списков свободной памяти всех видов.

<a id="example-capi_ca1d117fae20616d"></a>
### Пример: `document\hdf5\H5Sget_simple_extent_npoints`

Подсчёт всех точек простого двумерного dataspace размером 2 × 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_hdf5\capi_ca1d117fae20616d(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_space_id` | Корректный `hid_t`, возвращённый успешным `H5Screate_simple` с `rank = 2`, `dims = [2,3]` и `maxdims = NULL`. |

Условия примера:

- Пример владеет идентификатором пространства данных и закрывает его через `H5Sclose` после запроса. Файл HDF5 не требуется.

В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx#L61)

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

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9432) — Закрыть доступ к атрибуту через `attr_id` и освободить идентификатор.
- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9444)
- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9460)
- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9476) — Создать атрибут `attr_name` у объекта `loc_id`.
- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9493)
- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9514) — Создать атрибут `attr_name` у объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9533)
- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9556) — Удалить атрибут `attr_name` из файла, набора данных, группы или именованного типа данных.
- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9569) — Удалить атрибут объекта по его позиции в индексе.
- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9586) — Удалить атрибут `attr_name` у объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9601) — Проверить наличие атрибута `attr_name` у объекта `obj_id`.
- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9614)
- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9632) — Проверить наличие атрибута `attr_name` у объекта.
- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9647)
- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9667) — Получить идентификатор списка свойств создания атрибута `attr_id`.
- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9679) — Получить сведения об атрибуте по идентификатору `attr_id`.
- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9692) — Получить сведения об атрибуте объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9710) — Получить сведения об атрибуте `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9726) — Получить имя атрибута `attr_id`.
- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9740) — Получить имя атрибута объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9759) — Получить число атрибутов объекта `loc_id`.
- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9771) — Получить копию пространства данных атрибута.
- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9783) — Получить объём хранения, необходимый атрибуту `attr_id`.
- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9795) — Получить копию типа данных атрибута.
- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9807)
- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9822)
- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9839)
- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9858) — Открыть существующий атрибут `attr_name` объекта `obj_id`.
- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9872)
- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9890) — Открыть существующий атрибут объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9908)
- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9930) — Открыть существующий атрибут `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9946)
- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9966) — Открыть атрибут объекта `loc_id`.
- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9979) — Открыть атрибут `name` объекта `loc_id`.
- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L9992) — Прочитать атрибут `attr_id`.
- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10006)
- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10024) — Изменить имя атрибута в расположении `loc_id`.
- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10038)
- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10056) — Изменить имя атрибута объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10072)
- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10092) — Записать атрибут `attr_id`.
- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L10106)
- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24403) — Выделить буфер указанного размера, который впоследствии сможет освободить HDF5.
- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24416) — Зарегистрировать callback, вызываемый при завершении работы HDF5.

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

Плагины расширяют фильтры и другие механизмы HDF5. Список путей задаёт порядок поиска, а маска загрузки определяет разрешённые категории плагинов.

| Аргументы | Назначение и использование |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | Путь и позиция в списке поиска плагинов; маска разрешает категории загрузки. Filter/cls задаёт фильтр или его описание, config_flags сообщает его возможности. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16257) — Добавить путь поиска плагинов в конец списка.
- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16269) — Получить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16283) — Получить маску разрешённых типов плагинов, например фильтров и драйверов VOL.
- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16295)
- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16306)
- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16317) — Вставить путь поиска плагинов по индексу, сдвинув последующие пути.
- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16330) — Добавить путь поиска плагинов в начало списка.
- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16342) — Удалить путь поиска плагинов по индексу и сдвинуть последующие пути.
- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16354) — Заменить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16367) — Разрешить или запретить загрузку отдельных типов плагинов.
- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16379) — Получить число путей поиска плагинов.
- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24354) — Проверить доступность фильтра приложению.
- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24366) — Получить сведения о фильтре.
- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24379)
- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24391) — Удалить регистрацию фильтра.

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

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13503) — Удалить все идентификаторы заданного типа type.
- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13516) — Уменьшить счётчик ссылок объекта id.
- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13528) — Уменьшить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13540) — Удалить тип идентификаторов вместе со всеми идентификаторами этого типа.
- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13552) — Получить идентификатор файла объекта id.
- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13564) — Получить имя объекта id.
- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13578) — Получить счётчик ссылок объекта id.
- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13590) — Получить тип объекта id.
- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13602) — Получить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13614) — Увеличить счётчик ссылок объекта id.
- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13626) — Увеличить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13638) — Проверить действительность идентификатора id.
- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13650) — Вызвать callback op для каждого идентификатора типа type.
- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13664) — Получить число идентификаторов типа type.
- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13677) — Проверить принадлежность id типу type и вернуть указатель на соответствующую память.
- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13690) — Создать идентификатор объекта.
- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13703) — Создать идентификатор будущего объекта.
- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13718) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13732) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13745) — Удалить идентификатор после проверки его принадлежности типу type.
- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13758) — Найти среди идентификаторов заданного типа объект, удовлетворяющий условию func.
- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13772) — Проверить, зарегистрирован ли тип идентификаторов type.
- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15207) — Закрыть отображение map_id и освободить его ресурсы.
- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15219)
- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15235) — Создать отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15253) — Создать безымянное отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15269)
- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15291) — Удалить пару по ключу из map_id; ключ типа key_mem_type_id при необходимости преобразуется к типу ключей отображения.
- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15306) — Проверить наличие ключа в отображении map_id.
- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15322) — Получить значение ключа key из map_id; типы буферов ключа и значения задаются key_mem_type_id и val_mem_type_id.
- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15339) — Получить идентификатор копии списка свойств доступа к map_id.
- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15351)
- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15372) — Получить число пар ключ—значение в map_id.
- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15386) — Получить идентификатор копии списка свойств создания map_id.
- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15398) — Получить идентификатор типа ключей отображения map_id в файловом представлении.
- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15410) — Получить идентификатор типа значений отображения map_id в файловом представлении.
- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15422) — Обойти пары ключ—значение отображения map_id, вызывая op для каждой пары.
- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15439) — Обойти пары ключ—значение именованного отображения, вызывая op для каждой пары.
- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15458) — Открыть отображение name в области loc_id.
- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15472)
- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15490) — Добавить пару ключ—значение в map_id или заменить значение существующего ключа.
- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15507)
- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24429) — Проверить совпадение версии HDF5, использованной при компиляции, с версией подключённой библиотеки.
- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24443) — Записать данные на диск, закрыть открытые объекты HDF5 и освободить занятую память.
- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24517) — Проверить, завершается ли работа HDF5.
- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24529) — Проверить, собрана ли HDF5 с поддержкой безопасной работы из нескольких потоков.

<a id="purpose-errors"></a>
## Диагностика и асинхронные события

Стек ошибок хранит подробности неудачных операций. Event set собирает асинхронные действия и позволяет дождаться их завершения, отменить их или получить сведения об ошибках.

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `func`, `client_data`, `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `err_stack`, `stack_id`, `msg`, `estack_id`, `direction`, `size`, `maj`, `min` | Стек ошибок, направление его обхода и сообщение с major/minor-кодами. Stream задаёт вывод диагностики, file/line — место возникновения. |
| `es_id`, `err_occurred`, `request`, `requests`, `timeout`, `num_in_progress`, `num_not_canceled` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11055) — Попытаться отменить операции набора событий es_id.
- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11069) — Закрыть доступ к набору событий es_id.
- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11081) — Создать набор событий и вернуть его идентификатор.
- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11092) — Освободить массив структур `H5ES_err_info_t`.
- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11105) — Получить число событий в наборе es_id.
- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11118) — Получить число неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11131) — Получить сведения о неуспешных операциях набора событий es_id.
- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11146) — Проверить наличие неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11159) — Получить накопленное число операций с момента создания набора событий es_id.
- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11172)
- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11189)
- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11203) — Зарегистрировать callback завершения операции в наборе событий.
- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11217) — Зарегистрировать callback добавления операции в набор событий.
- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11231) — Ожидать завершения операций набора событий es_id с заданным ограничением времени.
- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11246) — Добавить сообщения стека ошибок src_stack_id в стек dst_stack_id.
- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11260) — Определить, какой тип использует автоматический обработчик ошибок: H5E_auto2_t или H5E_auto1_t.
- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11273)
- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11284) — Очистить стек ошибок err_stack; H5E_DEFAULT выбирает стек текущего потока.
- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11296) — Закрыть идентификатор сообщения об ошибке основного или дополнительного уровня.
- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11308) — Закрыть стек stack_id и освободить его ресурсы. H5E_DEFAULT закрыть нельзя.
- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11320) — Добавить сообщение в класс ошибок клиентской библиотеки или приложения.
- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11334) — Создать пустой стек ошибок и вернуть его идентификатор.
- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11345)
- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11358) — Получить автоматический обработчик стека estack_id и передаваемые ему client_data.
- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11372) — Получить имя класса ошибок по его идентификатору.
- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11386) — Скопировать текущий стек ошибок и вернуть идентификатор копии.
- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11397)
- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11409)
- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11421) — Получить текст сообщения об ошибке, его длину и тип.
- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11436) — Получить число записей в стеке error_stack_id, включая основные и дополнительные сообщения и описания.
- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11448) — Проверить, приостановлено ли добавление ошибок в стандартный стек или стек приложения.
- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11461) — Приостановить добавление ошибок в стек.
- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11473) — Удалить count записей с вершины стека ошибок err_stack.
- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11486)
- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11498) — Напечатать стек ошибок err_stack в поток stream.
- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11511)
- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11528)
- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11548) — Зарегистрировать класс ошибок клиентской библиотеки или приложения для совместной обработки с ошибками HDF5.
- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11562) — Возобновить добавление ошибок в стек.
- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11574)
- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11587) — Включить или отключить автоматическую печать ошибок стека estack_id.
- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11601) — Заменить текущий стек копией err_stack_id и закрыть исходный стек err_stack_id.
- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11613) — Удалить класс ошибок class_id.
- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11625)
- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11639) — Обойти стек ошибок err_stack текущего потока, вызывая func для каждой ошибки.

[Все группы операторов](../operators.ru.md)
