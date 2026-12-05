# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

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

Форма данных и выбор элементов, точек или блоков для операций.

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1353) — Освободить описание области данных.
- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1354) — Объединить текущую выборку space_id с прямоугольными блоками start, stride, count и block; вернуть новое описание области.
- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1355) — Объединить прямоугольные выборки space1_id и space2_id заданной операцией и вернуть новое описание области.
- [`document\hdf5\H5Scopy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1356) — Создать точную копию области данных space_id.
- [`document\hdf5\H5Screate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1357) — Создать область данных заданного класса.
- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1358) — Создать простую область данных и вернуть её идентификатор.
- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1359) — Декодировать двоичное описание пространства данных и вернуть новый дескриптор объекта.
- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1361)
- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1362) — Закодировать описание пространства данных в двоичный буфер.
- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1363) — Скопировать форму и размеры области из src_id в dst_id.
- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1364) — Проверить равенство форм и размеров областей space1_id и space2_id.
- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1365) — Получить start, stride, count и block регулярной прямоугольной выборки spaceid.
- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1366) — Получить координаты ограничивающего параллелепипеда текущей выборки.
- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1367) — Получить число выбранных отдельных точек для последующего получения их списка.
- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1368) — Получить список выбранных точек области space_id.
- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1369) — Получить список выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1370) — Получить число выбранных прямоугольных блоков.
- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1371) — Получить число элементов текущей выборки области данных.
- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1372) — Получить вид текущей выборки области space_id.
- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1373) — Получить текущие и максимальные размеры измерений space_id в dims и maxdims.
- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1374) — Получить число измерений области данных.
- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1375) — Получить число элементов области space_id.
- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1376) — Получить класс области данных space_id.
- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1377) — Проверить, является ли прямоугольная выборка spaceid регулярной.
- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1378) — Проверить, является ли область данных простой.
- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1379) — Изменить прямоугольную выборку space1_id операцией op со второй выборкой space2_id.
- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1380) — Задать смещение простой области данных space_id.
- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1381) — Закрыть итератор выборки sel_iter_id и освободить его состояние.
- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1382) — Создать итератор выборки на первом выбранном элементе области данных.
- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1383) — Получить последовательность пар смещение—длина для выбранных элементов в порядке итератора sel_iter_id.
- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1384) — Вернуть итератор выборки в начальное состояние для повторного обхода.
- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1385) — Сдвинуть выборку на заданное логическое смещение внутри области данных.
- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1386) — Выбрать всю область данных dspace_id.
- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1387) — Скопировать выборку со смещением из src_id в dst_id.
- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1388) — Выбрать отдельные элементы массива в области space_id.
- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1389) — Добавить прямоугольную область к текущей выборке space_id.
- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1390) — Проверить пересечение выборки space_id с блоком от start до end.
- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1391) — Очистить выборку space_id, оставив ноль выбранных элементов.
- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1392) — Вычислить пересечение двух выборок и спроецировать его в третью выборку.
- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1393) — Проверить совпадение числа измерений и формы двух выборок.
- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1394) — Проверить, помещается ли выборка space_id в области данных с учётом текущего смещения.
- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1395) — Установить класс H5S_NULL и удалить сведения о размерах области данных.
- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1396) — Задать новые размеры существующей области данных.
- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1656) — Задать ограничения размеров списков свободной памяти всех видов.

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

[Пример и проверка результата](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx)

<a id="purpose-attributes"></a>
## Атрибуты

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L442) — Закрыть доступ к атрибуту через `attr_id` и освободить идентификатор.
- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L443)
- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L446)
- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L447) — Создать атрибут `attr_name` у объекта `loc_id`.
- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L448)
- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L450) — Создать атрибут `attr_name` у объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L451)
- [`document\hdf5\H5Adelete`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L453) — Удалить атрибут `attr_name` из файла, набора данных, группы или именованного типа данных.
- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L454) — Удалить атрибут объекта по его позиции в индексе.
- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L455) — Удалить атрибут `attr_name` у объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aexists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L456) — Проверить наличие атрибута `attr_name` у объекта `obj_id`.
- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L457)
- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L459) — Проверить наличие атрибута `attr_name` у объекта.
- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L460)
- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L462) — Получить идентификатор списка свойств создания атрибута `attr_id`.
- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L463) — Получить сведения об атрибуте по идентификатору `attr_id`.
- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L464) — Получить сведения об атрибуте объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L465) — Получить сведения об атрибуте `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L466) — Получить имя атрибута `attr_id`.
- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L467) — Получить имя атрибута объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L468) — Получить число атрибутов объекта `loc_id`.
- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L469) — Получить копию пространства данных атрибута.
- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L470) — Получить объём хранения, необходимый атрибуту `attr_id`.
- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L471) — Получить копию типа данных атрибута.
- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L473)
- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L474)
- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L475)
- [`document\hdf5\H5Aopen`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L476) — Открыть существующий атрибут `attr_name` объекта `obj_id`.
- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L477)
- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L479) — Открыть существующий атрибут объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L480)
- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L482) — Открыть существующий атрибут `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L483)
- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L485) — Открыть атрибут объекта `loc_id`.
- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L486) — Открыть атрибут `name` объекта `loc_id`.
- [`document\hdf5\H5Aread`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L487) — Прочитать атрибут `attr_id`.
- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L488)
- [`document\hdf5\H5Arename`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L490) — Изменить имя атрибута в расположении `loc_id`.
- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L491)
- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L493) — Изменить имя атрибута объекта, заданного через `loc_id` и `obj_name`.
- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L494)
- [`document\hdf5\H5Awrite`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L496) — Записать атрибут `attr_id`.
- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L497)
- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1642) — Выделить буфер указанного размера, который впоследствии сможет освободить HDF5.
- [`document\hdf5\H5atclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1643) — Зарегистрировать callback, вызываемый при завершении работы HDF5.

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1015) — Добавить путь поиска плагинов в конец списка.
- [`document\hdf5\H5PLget`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1016) — Получить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1017) — Получить маску разрешённых типов плагинов, например фильтров и драйверов VOL.
- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1018)
- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1019)
- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1020) — Вставить путь поиска плагинов по индексу, сдвинув последующие пути.
- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1021) — Добавить путь поиска плагинов в начало списка.
- [`document\hdf5\H5PLremove`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1022) — Удалить путь поиска плагинов по индексу и сдвинуть последующие пути.
- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1023) — Заменить путь поиска плагинов по индексу.
- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1024) — Разрешить или запретить загрузку отдельных типов плагинов.
- [`document\hdf5\H5PLsize`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1025) — Получить число путей поиска плагинов.
- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1630) — Проверить доступность фильтра приложению.
- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1631) — Получить сведения о фильтре.
- [`document\hdf5\H5Zregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1632)
- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1633) — Удалить регистрацию фильтра.

<a id="purpose-identifiers"></a>
## Идентификаторы и управление ресурсами

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L789) — Удалить все идентификаторы заданного типа type.
- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L790) — Уменьшить счётчик ссылок объекта id.
- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L791) — Уменьшить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L792) — Удалить тип идентификаторов вместе со всеми идентификаторами этого типа.
- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L793) — Получить идентификатор файла объекта id.
- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L794) — Получить имя объекта id.
- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L795) — Получить счётчик ссылок объекта id.
- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L796) — Получить тип объекта id.
- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L797) — Получить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L798) — Увеличить счётчик ссылок объекта id.
- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L799) — Увеличить счётчик ссылок типа идентификаторов.
- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L800) — Проверить действительность идентификатора id.
- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L801) — Вызвать callback op для каждого идентификатора типа type.
- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L802) — Получить число идентификаторов типа type.
- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L803) — Проверить принадлежность id типу type и вернуть указатель на соответствующую память.
- [`document\hdf5\H5Iregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L804) — Создать идентификатор объекта.
- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L805) — Создать идентификатор будущего объекта.
- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L807) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L808) — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L809) — Удалить идентификатор после проверки его принадлежности типу type.
- [`document\hdf5\H5Isearch`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L810) — Найти среди идентификаторов заданного типа объект, удовлетворяющий условию func.
- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L811) — Проверить, зарегистрирован ли тип идентификаторов type.
- [`document\hdf5\H5Mclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L927) — Закрыть отображение map_id и освободить его ресурсы.
- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L928)
- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L930) — Создать отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L931) — Создать безымянное отображение для хранения пар ключ—значение.
- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L932)
- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L934) — Удалить пару по ключу из map_id; ключ типа key_mem_type_id при необходимости преобразуется к типу ключей отображения.
- [`document\hdf5\H5Mexists`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L935) — Проверить наличие ключа в отображении map_id.
- [`document\hdf5\H5Mget`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L936) — Получить значение ключа key из map_id; типы буферов ключа и значения задаются key_mem_type_id и val_mem_type_id.
- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L937) — Получить идентификатор копии списка свойств доступа к map_id.
- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L938)
- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L940) — Получить число пар ключ—значение в map_id.
- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L941) — Получить идентификатор копии списка свойств создания map_id.
- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L942) — Получить идентификатор типа ключей отображения map_id в файловом представлении.
- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L943) — Получить идентификатор типа значений отображения map_id в файловом представлении.
- [`document\hdf5\H5Miterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L944) — Обойти пары ключ—значение отображения map_id, вызывая op для каждой пары.
- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L945) — Обойти пары ключ—значение именованного отображения, вызывая op для каждой пары.
- [`document\hdf5\H5Mopen`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L946) — Открыть отображение name в области loc_id.
- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L947)
- [`document\hdf5\H5Mput`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L949) — Добавить пару ключ—значение в map_id или заменить значение существующего ключа.
- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L950)
- [`document\hdf5\H5check_version`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1645) — Проверить совпадение версии HDF5, использованной при компиляции, с версией подключённой библиотеки.
- [`document\hdf5\H5close`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1646) — Записать данные на диск, закрыть открытые объекты HDF5 и освободить занятую память.
- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1652) — Проверить, завершается ли работа HDF5.
- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1653) — Проверить, собрана ли HDF5 с поддержкой безопасной работы из нескольких потоков.

<a id="purpose-errors"></a>
## Диагностика и асинхронные события

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L580) — Попытаться отменить операции набора событий es_id.
- [`document\hdf5\H5ESclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L581) — Закрыть доступ к набору событий es_id.
- [`document\hdf5\H5EScreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L582) — Создать набор событий и вернуть его идентификатор.
- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L583) — Освободить массив структур `H5ES_err_info_t`.
- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L584) — Получить число событий в наборе es_id.
- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L585) — Получить число неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L586) — Получить сведения о неуспешных операциях набора событий es_id.
- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L587) — Проверить наличие неуспешных операций в наборе событий es_id.
- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L588) — Получить накопленное число операций с момента создания набора событий es_id.
- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L589)
- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L590)
- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L591) — Зарегистрировать callback завершения операции в наборе событий.
- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L592) — Зарегистрировать callback добавления операции в набор событий.
- [`document\hdf5\H5ESwait`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L593) — Ожидать завершения операций набора событий es_id с заданным ограничением времени.
- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L598) — Добавить сообщения стека ошибок src_stack_id в стек dst_stack_id.
- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L599) — Определить, какой тип использует автоматический обработчик ошибок: H5E_auto2_t или H5E_auto1_t.
- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L601)
- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L602) — Очистить стек ошибок err_stack; H5E_DEFAULT выбирает стек текущего потока.
- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L603) — Закрыть идентификатор сообщения об ошибке основного или дополнительного уровня.
- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L604) — Закрыть стек stack_id и освободить его ресурсы. H5E_DEFAULT закрыть нельзя.
- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L605) — Добавить сообщение в класс ошибок клиентской библиотеки или приложения.
- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L606) — Создать пустой стек ошибок и вернуть его идентификатор.
- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L608)
- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L609) — Получить автоматический обработчик стека estack_id и передаваемые ему client_data.
- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L610) — Получить имя класса ошибок по его идентификатору.
- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L611) — Скопировать текущий стек ошибок и вернуть идентификатор копии.
- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L612)
- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L613)
- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L614) — Получить текст сообщения об ошибке, его длину и тип.
- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L615) — Получить число записей в стеке error_stack_id, включая основные и дополнительные сообщения и описания.
- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L616) — Проверить, приостановлено ли добавление ошибок в стандартный стек или стек приложения.
- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L617) — Приостановить добавление ошибок в стек.
- [`document\hdf5\H5Epop`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L618) — Удалить count записей с вершины стека ошибок err_stack.
- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L620)
- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L621) — Напечатать стек ошибок err_stack в поток stream.
- [`document\hdf5\H5Epush1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L623)
- [`document\hdf5\H5Epush2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L624)
- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L628) — Зарегистрировать класс ошибок клиентской библиотеки или приложения для совместной обработки с ошибками HDF5.
- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L629) — Возобновить добавление ошибок в стек.
- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L631)
- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L632) — Включить или отключить автоматическую печать ошибок стека estack_id.
- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L633) — Заменить текущий стек копией err_stack_id и закрыть исходный стек err_stack_id.
- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L634) — Удалить класс ошибок class_id.
- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L636)
- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L637) — Обойти стек ошибок err_stack текущего потока, вызывая func для каждой ошибки.

[Все группы операторов](../operators.ru.md)
