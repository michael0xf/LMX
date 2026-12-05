# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

<a id="purpose-datasets"></a>
## Наборы данных

Создание наборов данных, чтение и запись их элементов и управление размещением.

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L499) — Добавить данные к набору данных вдоль заданного измерения.
- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L500)
- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L501)
- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L503) — Присоединить шкалу `dsid` к измерению `idx` набора данных `did`.
- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L504) — Отсоединить шкалу `dsid` от измерения `idx` набора данных `did`.
- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L505) — Прочитать метку измерения idx набора did в буфер label.
- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L506) — Получить число шкал, присоединённых к измерению `idx` набора данных `did`.
- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L507) — Получить атрибут имени шкалы `did`.
- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L508) — Проверить, прикреплена ли шкала dsid к измерению idx набора данных did.
- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L509) — Проверить, является ли `did` шкалой измерения с `class="DIMENSION_SCALE"`.
- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L510)
- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L511) — Задать метку label для измерения idx набора did.
- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L512) — Преобразовать набор данных `dsid` в шкалу измерения с необязательным именем `dimname`.
- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L513) — По идентификатору объекта проверить, используются ли новые ссылки для шкал измерений.
- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L519) — Перебрать все блоки набора данных с блочным хранением.
- [`document\hdf5\H5Dclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L520) — Закрыть доступ к набору данных через `dset_id` и освободить связанные ресурсы.
- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L521)
- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L524) — Создать набор данных `name` в расположении `loc_id`, которое может быть файлом, группой, набором данных, именованным типом данных или атрибутом.
- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L525) — Создать набор данных `name` в расположении `loc_id` с типом `dtype_id`, пространством данных `space_id` и списками свойств создания `dcpl_id` и доступа `dapl_id`.
- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L526) — Создать набор данных в файле `loc_id`.
- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L527)
- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L529)
- [`document\hdf5\H5Dextend`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L530) — Проверить, что размер набора данных не меньше `size`, и при необходимости увеличить его.
- [`document\hdf5\H5Dfill`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L531) — Заполнить выбранную область пространства данных `space_id` в памяти значением `fill`.
- [`document\hdf5\H5Dflush`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L532) — Немедленно сбросить на диск все буферы набора данных, сохранив данные в кеше.
- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L533)
- [`document\hdf5\H5Dgather`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L534) — Собрать выбранные данные из `src_buf` в непрерывный блок и передать callback `op`.
- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L535) — Получить копию списка свойств доступа, использованного при открытии набора данных `dset_id`.
- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L536)
- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L537) — Получить координаты смещения `offset`, маску фильтра `filter_mask`, размер `size` и адрес `addr` блока `index` набора данных `dset_id`.
- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L538) — Получить маску фильтров, размер и адрес блока набора dset_id по координатам offset.
- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L539) — Получить число байтов, выделенных в файле под блок данных с заданным смещением в наборе dset_id.
- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L540) — Получить идентификатор копии списка свойств создания набора dset_id.
- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L541) — Получить число блоков набора dset_id, содержащих элементы области fspace_id.
- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L542) — Получить адрес набора dset_id в файле.
- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L543) — Скопировать описание области данных набора dset_id.
- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L544)
- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L546) — Проверить, выделено ли хранилище для набора dset_id.
- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L547) — Получить число байтов, выделенных в файле под данные набора dset_id.
- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L548) — Получить идентификатор копии типа данных набора.
- [`document\hdf5\H5Diterate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L549) — Обойти элементы буфера buf, вызывая op один раз для каждого элемента.
- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L551) — Открыть существующий набор в области loc_id: файле, группе, наборе, именованном типе или атрибуте.
- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L552) — Открыть существующий набор по области loc_id и имени name.
- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L553)
- [`document\hdf5\H5Dread`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L555) — Прочитать набор dset_id из файла в буфер buf.
- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L556)
- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L559) — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L560) — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L561) — Прочитать count наборов из массива dset_id в соответствующие буферы массива buf.
- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L562)
- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L564) — Очистить буферы набора и сразу загрузить в них обновлённые данные с диска.
- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L565) — Получить данные через callback op и распределить их по буферу dst_buf.
- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L566) — Установить текущие размеры блочного набора dset_id по массиву size.
- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L567)
- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L569) — Вычислить объём памяти для выбранных через space_id данных переменной длины с представлением type_id; записать число байтов в size.
- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L570) — Освободить буферы значений переменной длины.
- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L571) — Записать набор dset_id или его выбранную часть из буфера buf в файл.
- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L572)
- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L574) — Записать исходный блок из буфера buf в набор dset_id по смещению offset.
- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L575) — Записать count наборов из буферов массива buf в наборы массива dset_id.
- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L576)
- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1647) — Отключить установку автоматической очистки через atexit().

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
