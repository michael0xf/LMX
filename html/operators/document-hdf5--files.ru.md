# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L50922) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L72820) — Удалить дочерние файлы из cache внешних файлов; файлы закроются, если их больше никто не удерживает открытыми.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L72821) — Сбросить данные в хранилище и закрыть доступ к файлу file_id.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L72822)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L72823) — Создать файл HDF5 с заданным именем и списками свойств.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72824)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L72826) — Немедленно записать буферы файла в хранилище, сохранив данные в cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L72827)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L72828)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L72829) — Получить идентификатор списка свойств доступа к файлу.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72830)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L72831) — Получить настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L72832) — Получить границу выделенного пространства файла EOA в параметр eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L72833) — Получить копию образа открытого файла.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L72834)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L72835) — Получить размер файла file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L72836) — Получить сведения о свободных областях файла file_id для заданного типа менеджера свободного пространства.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L72837) — Получить объём свободного места в файле в байтах.
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L72838)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L72839) — Получить общие сведения о файле объекта obj_id в структуру file_info типа H5F_info2_t.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L72840) — Определить, открыт ли файл для чтения и записи или только для чтения.
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L72841)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L72842) — Получить долю попаданий в cache метаданных с последнего сброса статистики: hits / (hits + misses).
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L72843) — Получить сведения об образе cache, если он существует.
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L72844) — Получить текущее состояние журналирования кеша метаданных.
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L72845) — Получить сведения о размерах cache метаданных файла через выходные параметры.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L72846) — Получить число повторных чтений метаданных с контрольными суммами для файла file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L72847) — Получить текущий режим согласованности доступа к данным файла file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L72848) — Получить имя файла, которому принадлежит объект obj_id.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L72849) — Получить число идентификаторов открытых объектов файла.
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L72850) — Получить список идентификаторов открытых объектов.
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L72851) — Получить статистику страниц: обращения к данным и метаданным, попадания, промахи, вытеснения и обходы буфера.
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L72852) — Получить указатель на дескриптор файла виртуального файлового драйвера.
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L72853) — Установить границу выделенного пространства файла: EOA = max(EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L72854) — Проверить возможность открыть container_name с параметрами доступа fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L72855)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L72856) — Подключить файл child в области loc и name с параметрами plist; для набора, типа или атрибута используется место его присоединения.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L72857) — Открыть существующий файл HDF5.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L72858)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L72859) — Получить новый идентификатор уже открытого файла file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L72860)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L72861) — Сбросить счётчики статистики попаданий в cache для указанного файла.
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L72862) — Сбросить статистику буферизации страниц файла file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L72863) — Задать настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L72864)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L72865) — Изменить границы допустимых версий формата открытого файла file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L72866) — Настроить cache метаданных файла по config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L72867) — Задать режим атомарности MPI.
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L72868) — Начать запись событий cache метаданных, если ведение журнала разрешено.
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L72869) — Включить для файла file_id запись в режиме SWMR: один записывающий процесс и несколько читающих.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L72870) — Остановить запись событий cache метаданных, если она ведётся.
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L72871) — Отсоединить смонтированный файл HDF5.
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L73645) — Освободить память, выделенную через H5allocate_memory() или средствами HDF5 для вызывающего кода.

### Файловые драйверы

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `filename` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | Объект файлового драйвера и диапазоны физического I/O. Vector-варианты получают параллельные массивы адресов, размеров и буферов с общим count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L72787)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L72788)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L72789)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L72790)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L72791)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L72792) — Запросить возможности VFD по идентификатору до открытия файла.
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L72793)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L72794)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L72795)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L72796)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L72797)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L72798)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L72799)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L72800)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L72801) — Получить число редакций файла onion.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L72802)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L72803)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L72804)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72805)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L72806)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L72807)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72808)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L72809)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L72810)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L72811) — Получить имена физических частей, составляющих логический файл HDF5 при использовании subfiling VFD.
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L72812)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L72813)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L72814)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L72815)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72816)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L72817)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L72818)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L72819)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L72825) — Удалить файл filename с параметрами доступа fapl_id.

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

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L73525)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L73526)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L73527)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L73528)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L73529)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73530)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L73531)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L73532)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L73533)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L73534)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L73535)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L73536)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L73537)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L73545)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L73546)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L73547)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L73548)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L73549)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73550)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L73551)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L73552)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L73553)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L73554)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L73555)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L73556)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L73557)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L73558)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73559)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L73560)

### Передача операций с файлами и деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `src_name`, `dst_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L73561)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L73562)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L73563)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L73564)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L73565)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73566)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L73567)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L73581)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L73582)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L73583)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L73584)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L73585)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73586)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L73587)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L73594)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L73595)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L73596)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L73597)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L73598)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73599)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L73600)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L73603)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L73604)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L73605)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L73606) — Проверить, представляет ли идентификатор объект нативного коннектора VOL.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L73607)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L73608)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73609)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L73610)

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

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L73538) — Закрыть идентификатор коннектора VOL.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L73539) — Закрыть внутреннее состояние библиотеки HDF5.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L73540)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73541)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L73542)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L73543)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73544)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73568)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L73569)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73570)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L73571)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L73572)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L73573) — Получить идентификатор зарегистрированного коннектора VOL для указанного объекта.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L73574) — Получить идентификатор зарегистрированного коннектора VOL по имени.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L73575) — Получить идентификатор зарегистрированного коннектора VOL по числовому значению.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L73576) — Получить имя коннектора VOL, связанного с объектом или файлом, в пределах заданного размера.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L73577)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L73578)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L73579)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L73580)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L73588)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L73589)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L73590)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L73591)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L73592) — Проверить регистрацию коннектора VOL по имени.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L73593) — Проверить регистрацию коннектора VOL по числовому значению.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L73601) — Преобразовать адрес `haddr_t` в токен нативного коннектора VOL.
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L73602) — Преобразовать токен нативного коннектора VOL в адрес `haddr_t`.
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L73611) — Открыть внутренний контекст HDF5.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L73612)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L73613) — Проверить поддержку заданной необязательной операции callback коннектором VOL.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L73614) — Зарегистрировать коннектор виртуального объектного слоя VOL.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L73615) — Зарегистрировать коннектор VOL по имени.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L73616) — Зарегистрировать коннектор VOL по числовому значению.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73617)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L73618)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L73619)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L73620)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L73621)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L73622)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L73623)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L73624)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73625)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L73626)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L73627)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L73628)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L73629)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L73630)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L73631) — Удалить регистрацию коннектора VOL.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L73632)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L73633)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L73634)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L73635) — Обернуть внутренний объект с использованием контекста обёртки и зарегистрировать hid_t результата.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
