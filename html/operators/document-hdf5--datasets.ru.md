# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datasets"></a>
## Наборы данных

Dataset связывает значения с типом элемента и dataspace. Чтение и запись сопоставляют выборку в файле с областью памяти; chunk-операции работают с отдельными блоками хранения.

### Шкалы измерений

- `document\hdf5\H5DSattach_scale` — Присоединить шкалу `dsid` к измерению `idx` набора данных `did`.
- `document\hdf5\H5DSdetach_scale` — Отсоединить шкалу `dsid` от измерения `idx` набора данных `did`.
- `document\hdf5\H5DSget_label` — Прочитать метку измерения idx набора did в буфер label.
- `document\hdf5\H5DSget_num_scales` — Получить число шкал, присоединённых к измерению `idx` набора данных `did`.
- `document\hdf5\H5DSget_scale_name` — Получить атрибут имени шкалы `did`.
- `document\hdf5\H5DSis_attached` — Проверить, прикреплена ли шкала dsid к измерению idx набора данных did.
- `document\hdf5\H5DSis_scale` — Проверить, является ли `did` шкалой измерения с `class="DIMENSION_SCALE"`.
- `document\hdf5\H5DSiterate_scales`
- `document\hdf5\H5DSset_label` — Задать метку label для измерения idx набора did.
- `document\hdf5\H5DSset_scale` — Преобразовать набор данных `dsid` в шкалу измерения с необязательным именем `dimname`.
- `document\hdf5\H5DSwith_new_ref` — По идентификатору объекта проверить, используются ли новые ссылки для шкал измерений.
- `document\hdf5\H5Dscatter` — Получить данные через callback op и распределить их по буферу dst_buf.
- `document\hdf5\H5Dset_extent` — Установить текущие размеры блочного набора dset_id по массиву size.
- `document\hdf5\H5Dset_extent_async`

### Доступ к блокам хранения

- `document\hdf5\H5DOappend` — Добавить данные к набору данных вдоль заданного измерения.
- `document\hdf5\H5DOread_chunk`
- `document\hdf5\H5DOwrite_chunk`
- `document\hdf5\H5Dchunk_iter` — Перебрать все блоки набора данных с блочным хранением.
- `document\hdf5\H5Dget_chunk_index_type`
- `document\hdf5\H5Dget_chunk_info` — Получить координаты смещения `offset`, маску фильтра `filter_mask`, размер `size` и адрес `addr` блока `index` набора данных `dset_id`.
- `document\hdf5\H5Dget_chunk_info_by_coord` — Получить маску фильтров, размер и адрес блока набора dset_id по координатам offset.
- `document\hdf5\H5Dget_chunk_storage_size` — Получить число байтов, выделенных в файле под блок данных с заданным смещением в наборе dset_id.
- `document\hdf5\H5Dget_num_chunks` — Получить число блоков набора dset_id, содержащих элементы области fspace_id.
- `document\hdf5\H5Dopen1` — Открыть существующий набор в области loc_id: файле, группе, наборе, именованном типе или атрибуте.
- `document\hdf5\H5Dopen2` — Открыть существующий набор по области loc_id и имени name.
- `document\hdf5\H5Dopen_async`
- `document\hdf5\H5Dread_chunk1` — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- `document\hdf5\H5Dread_chunk2` — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- `document\hdf5\H5Dwrite_chunk` — Записать исходный блок из буфера buf в набор dset_id по смещению offset.
- `document\hdf5\H5dont_atexit` — Отключить установку автоматической очистки через atexit().

### Чтение и запись значений

- `document\hdf5\H5Dfill` — Заполнить выбранную область пространства данных `space_id` в памяти значением `fill`.
- `document\hdf5\H5Diterate` — Обойти элементы буфера buf, вызывая op один раз для каждого элемента.
- `document\hdf5\H5Dread` — Прочитать набор dset_id из файла в буфер buf.
- `document\hdf5\H5Dread_async`
- `document\hdf5\H5Dread_multi` — Прочитать count наборов из массива dset_id в соответствующие буферы массива buf.
- `document\hdf5\H5Dread_multi_async`
- `document\hdf5\H5Dvlen_get_buf_size` — Вычислить объём памяти для выбранных через space_id данных переменной длины с представлением type_id; записать число байтов в size.
- `document\hdf5\H5Dvlen_reclaim` — Освободить буферы значений переменной длины.
- `document\hdf5\H5Dwrite` — Записать набор dset_id или его выбранную часть из буфера buf в файл.
- `document\hdf5\H5Dwrite_async`
- `document\hdf5\H5Dwrite_multi` — Записать count наборов из буферов массива buf в наборы массива dset_id.
- `document\hdf5\H5Dwrite_multi_async`

### Создание, размерности и сведения о наборе

- `document\hdf5\H5Dclose` — Закрыть доступ к набору данных через `dset_id` и освободить связанные ресурсы.
- `document\hdf5\H5Dclose_async`
- `document\hdf5\H5Dcreate1` — Создать набор данных `name` в расположении `loc_id`, которое может быть файлом, группой, набором данных, именованным типом данных или атрибутом.
- `document\hdf5\H5Dcreate2` — Создать набор данных `name` в расположении `loc_id` с типом `dtype_id`, пространством данных `space_id` и списками свойств создания `dcpl_id` и доступа `dapl_id`.
- `document\hdf5\H5Dcreate_anon` — Создать набор данных в файле `loc_id`.
- `document\hdf5\H5Dcreate_async`
- `document\hdf5\H5Ddebug`
- `document\hdf5\H5Dextend` — Проверить, что размер набора данных не меньше `size`, и при необходимости увеличить его.
- `document\hdf5\H5Dflush` — Немедленно сбросить на диск все буферы набора данных, сохранив данные в кеше.
- `document\hdf5\H5Dformat_convert`
- `document\hdf5\H5Dgather` — Собрать выбранные данные из `src_buf` в непрерывный блок и передать callback `op`.
- `document\hdf5\H5Dget_access_plist` — Получить копию списка свойств доступа, использованного при открытии набора данных `dset_id`.
- `document\hdf5\H5Dget_create_plist` — Получить идентификатор копии списка свойств создания набора dset_id.
- `document\hdf5\H5Dget_offset` — Получить адрес набора dset_id в файле.
- `document\hdf5\H5Dget_space` — Скопировать описание области данных набора dset_id.
- `document\hdf5\H5Dget_space_async`
- `document\hdf5\H5Dget_space_status` — Проверить, выделено ли хранилище для набора dset_id.
- `document\hdf5\H5Dget_storage_size` — Получить число байтов, выделенных в файле под данные набора dset_id.
- `document\hdf5\H5Dget_type` — Получить идентификатор копии типа данных набора.
- `document\hdf5\H5Drefresh` — Очистить буферы набора и сразу загрузить в них обновлённые данные с диска.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
