# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L45841) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-files"></a>
## Файлы и драйверы

Файл открывают или создают, выполняют операции и закрывают. VFD определяет физический доступ к данным, а VOL соединяет интерфейс объектов HDF5 с выбранным способом хранения.

### Открытые файлы и их свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id`, `obj_id`, `loc_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `filename`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `flags`, `scope`, `file_info`, `config_ptr`, `intent`, `buf_ptr`, `buf_len` | Режим открытия/flush, сведения о файле и настройки cache. Буфер образа файла передают вместе с длиной. |

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L55869) — Удалить дочерние файлы из cache внешних файлов; файлы закроются, если их больше никто не удерживает открытыми.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L55874) — Сбросить данные в хранилище и закрыть доступ к файлу file_id.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L47294)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L48490) — Создать файл HDF5 с заданным именем и списками свойств.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L46868)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L49140) — Немедленно записать буферы файла в хранилище, сохранив данные в cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L46778)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L55859)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L55879) — Получить идентификатор списка свойств доступа к файлу.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L55884)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L50246) — Получить настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L50180) — Получить границу выделенного пространства файла EOA в параметр eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53257) — Получить копию образа открытого файла.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L50191)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L50257) — Получить размер файла file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L49649) — Получить сведения о свободных областях файла file_id для заданного типа менеджера свободного пространства.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L55889) — Получить объём свободного места в файле в байтах.
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L50413)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L50418) — Получить общие сведения о файле объекта obj_id в структуру file_info типа H5F_info2_t.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L50235) — Определить, открыт ли файл для чтения и записи или только для чтения.
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50164)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L50213) — Получить долю попаданий в cache метаданных с последнего сброса статистики: hits / (hits + misses).
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L52618) — Получить сведения об образе cache, если он существует.
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L52630) — Получить текущее состояние журналирования кеша метаданных.
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L52403) — Получить сведения о размерах cache метаданных файла через выходные параметры.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L50224) — Получить число повторных чтений метаданных с контрольными суммами для файла file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L50202) — Получить текущий режим согласованности доступа к данным файла file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53310) — Получить имя файла, которому принадлежит объект obj_id.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L54570) — Получить число идентификаторов открытых объектов файла.
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L54915) — Получить список идентификаторов открытых объектов.
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L49041) — Получить статистику страниц: обращения к данным и метаданным, попадания, промахи, вытеснения и обходы буфера.
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L53775) — Получить указатель на дескриптор файла виртуального файлового драйвера.
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L54340) — Установить границу выделенного пространства файла: EOA = max(EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L47683) — Проверить возможность открыть container_name с параметрами доступа fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L55356)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L51589) — Подключить файл child в области loc и name с параметрами plist; для набора, типа или атрибута используется место его присоединения.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L48460) — Открыть существующий файл HDF5.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L46850)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L55894) — Получить новый идентификатор уже открытого файла file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L47299)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L55899) — Сбросить счётчики статистики попаданий в cache для указанного файла.
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L55904) — Сбросить статистику буферизации страниц файла file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L48586) — Задать настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L48575)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L49611) — Изменить границы допустимых версий формата открытого файла file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50169) — Настроить cache метаданных файла по config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L48564) — Задать режим атомарности MPI.
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L55909) — Начать запись событий cache метаданных, если ведение журнала разрешено.
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L55914) — Включить для файла file_id запись в режиме SWMR: один записывающий процесс и несколько читающих.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L55919) — Остановить запись событий cache метаданных, если она ведётся.
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L50333) — Отсоединить смонтированный файл HDF5.
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L55419) — Освободить память, выделенную через H5allocate_memory() или средствами HDF5 для вызывающего кода.

### Файловые драйверы

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `filename` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | Объект файлового драйвера и диапазоны физического I/O. Vector-варианты получают параллельные массивы адресов, размеров и буферов с общим count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L46215)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L55341)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L55320)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L48430)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L47705)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L49835) — Запросить возможности VFD по идентификатору до открытия файла.
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L47756)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L46201)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L46159)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L46164)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L48154)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L55309)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L45883)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L46147)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L48166) — Получить число редакций файла onion.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L48519)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L55331)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L46231)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46298)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L46321)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L48345)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46326)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L55252)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L46349)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L52606) — Получить имена физических частей, составляющих логический файл HDF5 при использовании subfiling VFD.
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L47761)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L55346)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L55676)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L46236)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46303)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L46331)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L48350)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L46336)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L47694) — Удалить файл filename с параметрами доступа fapl_id.

### Передача операций с данными коннектору

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `attr_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `dtype_id`, `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id`, `mem_space_id`, `file_space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `plist_id`, `dapl_id`, `lcpl_id`, `aapl_id`, `dcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `req`, `obj`, `args`, `loc_params`, `dset`, `attr`, `dt` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L47806)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L46393)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L48086)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L46429)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L48091)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47458)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L47874)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L46551)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L47879)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L47968)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L47995)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L47777)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L48000)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L47819)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L46535)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L48044)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L46445)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L48096)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47474)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L55038)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L48101)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L55043)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L47832)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L46412)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L48058)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L46477)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L48106)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47623)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L48111)

### Передача операций с файлами и деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `src_name`, `dst_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L47845)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L48476)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L48072)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L48505)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L48116)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47490)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L48121)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L47858)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L46633)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L48126)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L46461)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L48131)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47506)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L48136)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L46368)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L46614)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L46556)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L46373)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L46561)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47011)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L46566)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L56124)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L46498)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L46571)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L50429) — Проверить, представляет ли идентификатор объект нативного коннектора VOL.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L46596)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L46576)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L47016)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L46581)

### Регистрация коннекторов, состояние и запросы

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `status`, `timeout` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `obj`, `req`, `args` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |
| `subcls`, `token`, `info`, `state`, `wrap_ctx`, `op_name`, `context`, `token_str` | Сведения/состояние коннектора, контекст обёртки и токен объекта. Cap_flags описывает возможности; op_name/op_val регистрируют или находят дополнительную операцию. |

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L55635) — Закрыть идентификатор коннектора VOL.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L55284) — Закрыть внутреннее состояние библиотеки HDF5.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L48287)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L47982)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L48190)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L48260)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52486)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46118)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L49720)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55529)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L47743)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L49698)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L56119) — Получить идентификатор зарегистрированного коннектора VOL для указанного объекта.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L55429) — Получить идентификатор зарегистрированного коннектора VOL по имени.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L45868) — Получить идентификатор зарегистрированного коннектора VOL по числовому значению.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53274) — Получить имя коннектора VOL, связанного с объектом или файлом, в пределах заданного размера.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L48299)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L47716)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L49709)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L48202)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L55656)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L48178)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L47937)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L47792)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L55434) — Проверить регистрацию коннектора VOL по имени.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L45873) — Проверить регистрацию коннектора VOL по числовому значению.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L54419) — Преобразовать адрес `haddr_t` в токен нативного коннектора VOL.
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L49499) — Преобразовать токен нативного коннектора VOL в адрес `haddr_t`.
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L55289) — Открыть внутренний контекст HDF5.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L48141)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L49335) — Проверить поддержку заданной необязательной операции callback коннектором VOL.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L47661) — Зарегистрировать коннектор виртуального объектного слоя VOL.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L47672) — Зарегистрировать коннектор VOL по имени.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L45950) — Зарегистрировать коннектор VOL по числовому значению.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46123)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L48248)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L47732)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L48014)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L48226)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L48231)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L48236)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L48364)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55534)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L55539)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L55640)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L47923)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L46279)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L46265)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L55645) — Удалить регистрацию коннектора VOL.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L46049)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L47721)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L46250)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L46175) — Обернуть внутренний объект с использованием контекста обёртки и зарегистрировать hid_t результата.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
