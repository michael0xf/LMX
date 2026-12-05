# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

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

- `document\hdf5\H5Sclose` — Освободить описание области данных.
- `document\hdf5\H5Scombine_hyperslab` — Объединить текущую выборку space_id с прямоугольными блоками start, stride, count и block; вернуть новое описание области.
- `document\hdf5\H5Scombine_select` — Объединить прямоугольные выборки space1_id и space2_id заданной операцией и вернуть новое описание области.
- `document\hdf5\H5Scopy` — Создать точную копию области данных space_id.
- `document\hdf5\H5Screate` — Создать область данных заданного класса.
- `document\hdf5\H5Screate_simple` — Создать простую область данных и вернуть её идентификатор.
- `document\hdf5\H5Sdecode` — Декодировать двоичное описание пространства данных и вернуть новый дескриптор объекта.
- `document\hdf5\H5Sencode1`
- `document\hdf5\H5Sencode2` — Закодировать описание пространства данных в двоичный буфер.
- `document\hdf5\H5Sextent_copy` — Скопировать форму и размеры области из src_id в dst_id.
- `document\hdf5\H5Sextent_equal` — Проверить равенство форм и размеров областей space1_id и space2_id.
- `document\hdf5\H5Sget_regular_hyperslab` — Получить start, stride, count и block регулярной прямоугольной выборки spaceid.
- `document\hdf5\H5Sget_select_bounds` — Получить координаты ограничивающего параллелепипеда текущей выборки.
- `document\hdf5\H5Sget_select_elem_npoints` — Получить число выбранных отдельных точек для последующего получения их списка.
- `document\hdf5\H5Sget_select_elem_pointlist` — Получить список выбранных точек области space_id.
- `document\hdf5\H5Sget_select_hyper_blocklist` — Получить список выбранных прямоугольных блоков.
- `document\hdf5\H5Sget_select_hyper_nblocks` — Получить число выбранных прямоугольных блоков.
- `document\hdf5\H5Sget_select_npoints` — Получить число элементов текущей выборки области данных.
- `document\hdf5\H5Sget_select_type` — Получить вид текущей выборки области space_id.
- `document\hdf5\H5Sget_simple_extent_dims` — Получить текущие и максимальные размеры измерений space_id в dims и maxdims.
- `document\hdf5\H5Sget_simple_extent_ndims` — Получить число измерений области данных.
- `document\hdf5\H5Sget_simple_extent_npoints` — Получить число элементов области space_id.
- `document\hdf5\H5Sget_simple_extent_type` — Получить класс области данных space_id.
- `document\hdf5\H5Sis_regular_hyperslab` — Проверить, является ли прямоугольная выборка spaceid регулярной.
- `document\hdf5\H5Sis_simple` — Проверить, является ли область данных простой.
- `document\hdf5\H5Smodify_select` — Изменить прямоугольную выборку space1_id операцией op со второй выборкой space2_id.
- `document\hdf5\H5Soffset_simple` — Задать смещение простой области данных space_id.
- `document\hdf5\H5Ssel_iter_close` — Закрыть итератор выборки sel_iter_id и освободить его состояние.
- `document\hdf5\H5Ssel_iter_create` — Создать итератор выборки на первом выбранном элементе области данных.
- `document\hdf5\H5Ssel_iter_get_seq_list` — Получить последовательность пар смещение—длина для выбранных элементов в порядке итератора sel_iter_id.
- `document\hdf5\H5Ssel_iter_reset` — Вернуть итератор выборки в начальное состояние для повторного обхода.
- `document\hdf5\H5Sselect_adjust` — Сдвинуть выборку на заданное логическое смещение внутри области данных.
- `document\hdf5\H5Sselect_all` — Выбрать всю область данных dspace_id.
- `document\hdf5\H5Sselect_copy` — Скопировать выборку со смещением из src_id в dst_id.
- `document\hdf5\H5Sselect_elements` — Выбрать отдельные элементы массива в области space_id.
- `document\hdf5\H5Sselect_hyperslab` — Добавить прямоугольную область к текущей выборке space_id.
- `document\hdf5\H5Sselect_intersect_block` — Проверить пересечение выборки space_id с блоком от start до end.
- `document\hdf5\H5Sselect_none` — Очистить выборку space_id, оставив ноль выбранных элементов.
- `document\hdf5\H5Sselect_project_intersection` — Вычислить пересечение двух выборок и спроецировать его в третью выборку.
- `document\hdf5\H5Sselect_shape_same` — Проверить совпадение числа измерений и формы двух выборок.
- `document\hdf5\H5Sselect_valid` — Проверить, помещается ли выборка space_id в области данных с учётом текущего смещения.
- `document\hdf5\H5Sset_extent_none` — Установить класс H5S_NULL и удалить сведения о размерах области данных.
- `document\hdf5\H5Sset_extent_simple` — Задать новые размеры существующей области данных.
- `document\hdf5\H5set_free_list_limits` — Задать ограничения размеров списков свободной памяти всех видов.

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

- `document\hdf5\H5Aclose` — Закрыть доступ к атрибуту через `attr_id` и освободить идентификатор.
- `document\hdf5\H5Aclose_async`
- `document\hdf5\H5Acreate1`
- `document\hdf5\H5Acreate2` — Создать атрибут `attr_name` у объекта `loc_id`.
- `document\hdf5\H5Acreate_async`
- `document\hdf5\H5Acreate_by_name` — Создать атрибут `attr_name` у объекта, заданного через `loc_id` и `obj_name`.
- `document\hdf5\H5Acreate_by_name_async`
- `document\hdf5\H5Adelete` — Удалить атрибут `attr_name` из файла, набора данных, группы или именованного типа данных.
- `document\hdf5\H5Adelete_by_idx` — Удалить атрибут объекта по его позиции в индексе.
- `document\hdf5\H5Adelete_by_name` — Удалить атрибут `attr_name` у объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aexists` — Проверить наличие атрибута `attr_name` у объекта `obj_id`.
- `document\hdf5\H5Aexists_async`
- `document\hdf5\H5Aexists_by_name` — Проверить наличие атрибута `attr_name` у объекта.
- `document\hdf5\H5Aexists_by_name_async`
- `document\hdf5\H5Aget_create_plist` — Получить идентификатор списка свойств создания атрибута `attr_id`.
- `document\hdf5\H5Aget_info` — Получить сведения об атрибуте по идентификатору `attr_id`.
- `document\hdf5\H5Aget_info_by_idx` — Получить сведения об атрибуте объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aget_info_by_name` — Получить сведения об атрибуте `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aget_name` — Получить имя атрибута `attr_id`.
- `document\hdf5\H5Aget_name_by_idx` — Получить имя атрибута объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aget_num_attrs` — Получить число атрибутов объекта `loc_id`.
- `document\hdf5\H5Aget_space` — Получить копию пространства данных атрибута.
- `document\hdf5\H5Aget_storage_size` — Получить объём хранения, необходимый атрибуту `attr_id`.
- `document\hdf5\H5Aget_type` — Получить копию типа данных атрибута.
- `document\hdf5\H5Aiterate1`
- `document\hdf5\H5Aiterate2`
- `document\hdf5\H5Aiterate_by_name`
- `document\hdf5\H5Aopen` — Открыть существующий атрибут `attr_name` объекта `obj_id`.
- `document\hdf5\H5Aopen_async`
- `document\hdf5\H5Aopen_by_idx` — Открыть существующий атрибут объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aopen_by_idx_async`
- `document\hdf5\H5Aopen_by_name` — Открыть существующий атрибут `attr_name` объекта, заданного расположением `loc_id` и именем `obj_name`.
- `document\hdf5\H5Aopen_by_name_async`
- `document\hdf5\H5Aopen_idx` — Открыть атрибут объекта `loc_id`.
- `document\hdf5\H5Aopen_name` — Открыть атрибут `name` объекта `loc_id`.
- `document\hdf5\H5Aread` — Прочитать атрибут `attr_id`.
- `document\hdf5\H5Aread_async`
- `document\hdf5\H5Arename` — Изменить имя атрибута в расположении `loc_id`.
- `document\hdf5\H5Arename_async`
- `document\hdf5\H5Arename_by_name` — Изменить имя атрибута объекта, заданного через `loc_id` и `obj_name`.
- `document\hdf5\H5Arename_by_name_async`
- `document\hdf5\H5Awrite` — Записать атрибут `attr_id`.
- `document\hdf5\H5Awrite_async`
- `document\hdf5\H5allocate_memory` — Выделить буфер указанного размера, который впоследствии сможет освободить HDF5.
- `document\hdf5\H5atclose` — Зарегистрировать callback, вызываемый при завершении работы HDF5.

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

Плагины расширяют фильтры и другие механизмы HDF5. Список путей задаёт порядок поиска, а маска загрузки определяет разрешённые категории плагинов.

- `document\hdf5\H5PLappend` — Добавить путь поиска плагинов в конец списка.
- `document\hdf5\H5PLget` — Получить путь поиска плагинов по индексу.
- `document\hdf5\H5PLget_loading_state` — Получить маску разрешённых типов плагинов, например фильтров и драйверов VOL.
- `document\hdf5\H5PLget_plugin_info`
- `document\hdf5\H5PLget_plugin_type`
- `document\hdf5\H5PLinsert` — Вставить путь поиска плагинов по индексу, сдвинув последующие пути.
- `document\hdf5\H5PLprepend` — Добавить путь поиска плагинов в начало списка.
- `document\hdf5\H5PLremove` — Удалить путь поиска плагинов по индексу и сдвинуть последующие пути.
- `document\hdf5\H5PLreplace` — Заменить путь поиска плагинов по индексу.
- `document\hdf5\H5PLset_loading_state` — Разрешить или запретить загрузку отдельных типов плагинов.
- `document\hdf5\H5PLsize` — Получить число путей поиска плагинов.
- `document\hdf5\H5Zfilter_avail` — Проверить доступность фильтра приложению.
- `document\hdf5\H5Zget_filter_info` — Получить сведения о фильтре.
- `document\hdf5\H5Zregister`
- `document\hdf5\H5Zunregister` — Удалить регистрацию фильтра.

<a id="purpose-identifiers"></a>
## Идентификаторы и управление ресурсами

Идентификатор обозначает открытый объект и его категорию. Счётчики ссылок управляют временем жизни; общие средства библиотеки также настраивают память и читают сведения о сборке.

- `document\hdf5\H5Iclear_type` — Удалить все идентификаторы заданного типа type.
- `document\hdf5\H5Idec_ref` — Уменьшить счётчик ссылок объекта id.
- `document\hdf5\H5Idec_type_ref` — Уменьшить счётчик ссылок типа идентификаторов.
- `document\hdf5\H5Idestroy_type` — Удалить тип идентификаторов вместе со всеми идентификаторами этого типа.
- `document\hdf5\H5Iget_file_id` — Получить идентификатор файла объекта id.
- `document\hdf5\H5Iget_name` — Получить имя объекта id.
- `document\hdf5\H5Iget_ref` — Получить счётчик ссылок объекта id.
- `document\hdf5\H5Iget_type` — Получить тип объекта id.
- `document\hdf5\H5Iget_type_ref` — Получить счётчик ссылок типа идентификаторов.
- `document\hdf5\H5Iinc_ref` — Увеличить счётчик ссылок объекта id.
- `document\hdf5\H5Iinc_type_ref` — Увеличить счётчик ссылок типа идентификаторов.
- `document\hdf5\H5Iis_valid` — Проверить действительность идентификатора id.
- `document\hdf5\H5Iiterate` — Вызвать callback op для каждого идентификатора типа type.
- `document\hdf5\H5Inmembers` — Получить число идентификаторов типа type.
- `document\hdf5\H5Iobject_verify` — Проверить принадлежность id типу type и вернуть указатель на соответствующую память.
- `document\hdf5\H5Iregister` — Создать идентификатор объекта.
- `document\hdf5\H5Iregister_future` — Создать идентификатор будущего объекта.
- `document\hdf5\H5Iregister_type1` — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- `document\hdf5\H5Iregister_type2` — Выделить место для нового типа идентификаторов и вернуть его идентификатор.
- `document\hdf5\H5Iremove_verify` — Удалить идентификатор после проверки его принадлежности типу type.
- `document\hdf5\H5Isearch` — Найти среди идентификаторов заданного типа объект, удовлетворяющий условию func.
- `document\hdf5\H5Itype_exists` — Проверить, зарегистрирован ли тип идентификаторов type.
- `document\hdf5\H5Mclose` — Закрыть отображение map_id и освободить его ресурсы.
- `document\hdf5\H5Mclose_async`
- `document\hdf5\H5Mcreate` — Создать отображение для хранения пар ключ—значение.
- `document\hdf5\H5Mcreate_anon` — Создать безымянное отображение для хранения пар ключ—значение.
- `document\hdf5\H5Mcreate_async`
- `document\hdf5\H5Mdelete` — Удалить пару по ключу из map_id; ключ типа key_mem_type_id при необходимости преобразуется к типу ключей отображения.
- `document\hdf5\H5Mexists` — Проверить наличие ключа в отображении map_id.
- `document\hdf5\H5Mget` — Получить значение ключа key из map_id; типы буферов ключа и значения задаются key_mem_type_id и val_mem_type_id.
- `document\hdf5\H5Mget_access_plist` — Получить идентификатор копии списка свойств доступа к map_id.
- `document\hdf5\H5Mget_async`
- `document\hdf5\H5Mget_count` — Получить число пар ключ—значение в map_id.
- `document\hdf5\H5Mget_create_plist` — Получить идентификатор копии списка свойств создания map_id.
- `document\hdf5\H5Mget_key_type` — Получить идентификатор типа ключей отображения map_id в файловом представлении.
- `document\hdf5\H5Mget_val_type` — Получить идентификатор типа значений отображения map_id в файловом представлении.
- `document\hdf5\H5Miterate` — Обойти пары ключ—значение отображения map_id, вызывая op для каждой пары.
- `document\hdf5\H5Miterate_by_name` — Обойти пары ключ—значение именованного отображения, вызывая op для каждой пары.
- `document\hdf5\H5Mopen` — Открыть отображение name в области loc_id.
- `document\hdf5\H5Mopen_async`
- `document\hdf5\H5Mput` — Добавить пару ключ—значение в map_id или заменить значение существующего ключа.
- `document\hdf5\H5Mput_async`
- `document\hdf5\H5check_version` — Проверить совпадение версии HDF5, использованной при компиляции, с версией подключённой библиотеки.
- `document\hdf5\H5close` — Записать данные на диск, закрыть открытые объекты HDF5 и освободить занятую память.
- `document\hdf5\H5is_library_terminating` — Проверить, завершается ли работа HDF5.
- `document\hdf5\H5is_library_threadsafe` — Проверить, собрана ли HDF5 с поддержкой безопасной работы из нескольких потоков.

<a id="purpose-errors"></a>
## Диагностика и асинхронные события

Стек ошибок хранит подробности неудачных операций. Event set собирает асинхронные действия и позволяет дождаться их завершения, отменить их или получить сведения об ошибках.

- `document\hdf5\H5EScancel` — Попытаться отменить операции набора событий es_id.
- `document\hdf5\H5ESclose` — Закрыть доступ к набору событий es_id.
- `document\hdf5\H5EScreate` — Создать набор событий и вернуть его идентификатор.
- `document\hdf5\H5ESfree_err_info` — Освободить массив структур `H5ES_err_info_t`.
- `document\hdf5\H5ESget_count` — Получить число событий в наборе es_id.
- `document\hdf5\H5ESget_err_count` — Получить число неуспешных операций в наборе событий es_id.
- `document\hdf5\H5ESget_err_info` — Получить сведения о неуспешных операциях набора событий es_id.
- `document\hdf5\H5ESget_err_status` — Проверить наличие неуспешных операций в наборе событий es_id.
- `document\hdf5\H5ESget_op_counter` — Получить накопленное число операций с момента создания набора событий es_id.
- `document\hdf5\H5ESget_requests`
- `document\hdf5\H5ESinsert_request`
- `document\hdf5\H5ESregister_complete_func` — Зарегистрировать callback завершения операции в наборе событий.
- `document\hdf5\H5ESregister_insert_func` — Зарегистрировать callback добавления операции в набор событий.
- `document\hdf5\H5ESwait` — Ожидать завершения операций набора событий es_id с заданным ограничением времени.
- `document\hdf5\H5Eappend_stack` — Добавить сообщения стека ошибок src_stack_id в стек dst_stack_id.
- `document\hdf5\H5Eauto_is_v2` — Определить, какой тип использует автоматический обработчик ошибок: H5E_auto2_t или H5E_auto1_t.
- `document\hdf5\H5Eclear1`
- `document\hdf5\H5Eclear2` — Очистить стек ошибок err_stack; H5E_DEFAULT выбирает стек текущего потока.
- `document\hdf5\H5Eclose_msg` — Закрыть идентификатор сообщения об ошибке основного или дополнительного уровня.
- `document\hdf5\H5Eclose_stack` — Закрыть стек stack_id и освободить его ресурсы. H5E_DEFAULT закрыть нельзя.
- `document\hdf5\H5Ecreate_msg` — Добавить сообщение в класс ошибок клиентской библиотеки или приложения.
- `document\hdf5\H5Ecreate_stack` — Создать пустой стек ошибок и вернуть его идентификатор.
- `document\hdf5\H5Eget_auto1`
- `document\hdf5\H5Eget_auto2` — Получить автоматический обработчик стека estack_id и передаваемые ему client_data.
- `document\hdf5\H5Eget_class_name` — Получить имя класса ошибок по его идентификатору.
- `document\hdf5\H5Eget_current_stack` — Скопировать текущий стек ошибок и вернуть идентификатор копии.
- `document\hdf5\H5Eget_major`
- `document\hdf5\H5Eget_minor`
- `document\hdf5\H5Eget_msg` — Получить текст сообщения об ошибке, его длину и тип.
- `document\hdf5\H5Eget_num` — Получить число записей в стеке error_stack_id, включая основные и дополнительные сообщения и описания.
- `document\hdf5\H5Eis_paused` — Проверить, приостановлено ли добавление ошибок в стандартный стек или стек приложения.
- `document\hdf5\H5Epause_stack` — Приостановить добавление ошибок в стек.
- `document\hdf5\H5Epop` — Удалить count записей с вершины стека ошибок err_stack.
- `document\hdf5\H5Eprint1`
- `document\hdf5\H5Eprint2` — Напечатать стек ошибок err_stack в поток stream.
- `document\hdf5\H5Epush1`
- `document\hdf5\H5Epush2`
- `document\hdf5\H5Eregister_class` — Зарегистрировать класс ошибок клиентской библиотеки или приложения для совместной обработки с ошибками HDF5.
- `document\hdf5\H5Eresume_stack` — Возобновить добавление ошибок в стек.
- `document\hdf5\H5Eset_auto1`
- `document\hdf5\H5Eset_auto2` — Включить или отключить автоматическую печать ошибок стека estack_id.
- `document\hdf5\H5Eset_current_stack` — Заменить текущий стек копией err_stack_id и закрыть исходный стек err_stack_id.
- `document\hdf5\H5Eunregister_class` — Удалить класс ошибок class_id.
- `document\hdf5\H5Ewalk1`
- `document\hdf5\H5Ewalk2` — Обойти стек ошибок err_stack текущего потока, вызывая func для каждой ошибки.

[Все группы операторов](../operators.ru.md)
