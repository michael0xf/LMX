# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L50922) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datasets"></a>
## Наборы данных

Dataset связывает значения с типом элемента и dataspace. Чтение и запись сопоставляют выборку в файле с областью памяти; chunk-операции работают с отдельными блоками хранения.

### Шкалы измерений

| Аргументы | Назначение и использование |
| --- | --- |
| `did`, `dsid`, `dset_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `op_data`, `visitor`, `visitor_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `dst_buf` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `idx`, `dsid`, `label`, `dim`, `dimname`, `with_new_ref` | Номер измерения, его метка и dataset шкалы. Эти аргументы связывают размерность набора с описывающей её шкалой. |

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L72684) — Присоединить шкалу `dsid` к измерению `idx` набора данных `did`.
- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L72685) — Отсоединить шкалу `dsid` от измерения `idx` набора данных `did`.
- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L72686) — Прочитать метку измерения idx набора did в буфер label.
- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L72687) — Получить число шкал, присоединённых к измерению `idx` набора данных `did`.
- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L72688) — Получить атрибут имени шкалы `did`.
- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L72689) — Проверить, прикреплена ли шкала dsid к измерению idx набора данных did.
- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L72690) — Проверить, является ли `did` шкалой измерения с `class="DIMENSION_SCALE"`.
- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L72691)
- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L72692) — Задать метку label для измерения idx набора did.
- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L72693) — Преобразовать набор данных `dsid` в шкалу измерения с необязательным именем `dimname`.
- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L72694) — По идентификатору объекта проверить, используются ли новые ссылки для шкал измерений.
- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L72732) — Получить данные через callback op и распределить их по буферу dst_buf.
- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L72733) — Установить текущие размеры блочного набора dset_id по массиву size.
- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L72734)

### Доступ к блокам хранения

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id`, `did` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fspace_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `size`, `data_size`, `buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `offset`, `filters`, `filter_mask`, `addr`, `size`, `chk_idx`, `chunk_bytes`, `nchunks` | Координаты или индекс chunk, маска применённых фильтров и его байтовый размер. Axis/extension выбирают ось и величину увеличения набора. |

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L72681) — Добавить данные к набору данных вдоль заданного измерения.
- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L72682)
- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L72683)
- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L72695) — Перебрать все блоки набора данных с блочным хранением.
- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L72709)
- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L72710) — Получить координаты смещения `offset`, маску фильтра `filter_mask`, размер `size` и адрес `addr` блока `index` набора данных `dset_id`.
- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L72711) — Получить маску фильтров, размер и адрес блока набора dset_id по координатам offset.
- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L72712) — Получить число байтов, выделенных в файле под блок данных с заданным смещением в наборе dset_id.
- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L72714) — Получить число блоков набора dset_id, содержащих элементы области fspace_id.
- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L72722) — Открыть существующий набор в области loc_id: файле, группе, наборе, именованном типе или атрибуте.
- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L72723) — Открыть существующий набор по области loc_id и имени name.
- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L72724)
- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L72727) — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L72728) — Прочитать исходный блок набора dset_id по смещению offset в буфер buf.
- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L72739) — Записать исходный блок из буфера buf в набор dset_id по смещению offset.
- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L73644) — Отключить установку автоматической очистки через atexit().

### Чтение и запись значений

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `mem_type_id`, `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `mem_space_id`, `file_space_id`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `operator_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L72704) — Заполнить выбранную область пространства данных `space_id` в памяти значением `fill`.
- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L72721) — Обойти элементы буфера buf, вызывая op один раз для каждого элемента.
- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L72725) — Прочитать набор dset_id из файла в буфер buf.
- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L72726)
- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L72729) — Прочитать count наборов из массива dset_id в соответствующие буферы массива buf.
- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L72730)
- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L72735) — Вычислить объём памяти для выбранных через space_id данных переменной длины с представлением type_id; записать число байтов в size.
- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L72736) — Освободить буферы значений переменной длины.
- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L72737) — Записать набор dset_id или его выбранную часть из буфера buf в файл.
- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L72738)
- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L72740) — Записать count наборов из буферов массива buf в наборы массива dset_id.
- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L72741)

### Создание, размерности и сведения о наборе

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dcpl_id`, `dapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `src_buf`, `dst_buf`, `size`, `dst_buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L72696) — Закрыть доступ к набору данных через `dset_id` и освободить связанные ресурсы.
- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L72697)
- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L72698) — Создать набор данных `name` в расположении `loc_id`, которое может быть файлом, группой, набором данных, именованным типом данных или атрибутом.
- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L72699) — Создать набор данных `name` в расположении `loc_id` с типом `dtype_id`, пространством данных `space_id` и списками свойств создания `dcpl_id` и доступа `dapl_id`.
- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L72700) — Создать набор данных в файле `loc_id`.
- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72701)
- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L72702)
- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L72703) — Проверить, что размер набора данных не меньше `size`, и при необходимости увеличить его.
- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L72705) — Немедленно сбросить на диск все буферы набора данных, сохранив данные в кеше.
- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L72706)
- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L72707) — Собрать выбранные данные из `src_buf` в непрерывный блок и передать callback `op`.
- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L72708) — Получить копию списка свойств доступа, использованного при открытии набора данных `dset_id`.
- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72713) — Получить идентификатор копии списка свойств создания набора dset_id.
- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L72715) — Получить адрес набора dset_id в файле.
- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L72716) — Скопировать описание области данных набора dset_id.
- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L72717)
- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L72718) — Проверить, выделено ли хранилище для набора dset_id.
- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L72719) — Получить число байтов, выделенных в файле под данные набора dset_id.
- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L72720) — Получить идентификатор копии типа данных набора.
- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L72731) — Очистить буферы набора и сразу загрузить в них обновлённые данные с диска.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
