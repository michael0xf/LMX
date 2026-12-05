# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12153) — Удалить дочерние файлы из cache внешних файлов; файлы закроются, если их больше никто не удерживает открытыми.
- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12165) — Сбросить данные в хранилище и закрыть доступ к файлу file_id.
- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12177)
- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12193) — Создать файл HDF5 с заданным именем и списками свойств.
- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12208)
- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12240) — Немедленно записать буферы файла в хранилище, сохранив данные в cache.
- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12253)
- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12270)
- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12282) — Получить идентификатор списка свойств доступа к файлу.
- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12294)
- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12306) — Получить настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12319) — Получить границу выделенного пространства файла EOA в параметр eoa.
- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12332) — Получить копию образа открытого файла.
- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12346)
- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12359) — Получить размер файла file_id.
- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12372) — Получить сведения о свободных областях файла file_id для заданного типа менеджера свободного пространства.
- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12387) — Получить объём свободного места в файле в байтах.
- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12399)
- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12412) — Получить общие сведения о файле объекта obj_id в структуру file_info типа H5F_info2_t.
- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12425) — Определить, открыт ли файл для чтения и записи или только для чтения.
- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12438)
- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12451) — Получить долю попаданий в cache метаданных с последнего сброса статистики: hits / (hits + misses).
- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12464) — Получить сведения об образе cache, если он существует.
- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12478) — Получить текущее состояние журналирования кеша метаданных.
- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12492) — Получить сведения о размерах cache метаданных файла через выходные параметры.
- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12508) — Получить число повторных чтений метаданных с контрольными суммами для файла file_id.
- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12521) — Получить текущий режим согласованности доступа к данным файла file_id.
- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12534) — Получить имя файла, которому принадлежит объект obj_id.
- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12548) — Получить число идентификаторов открытых объектов файла.
- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12561) — Получить список идентификаторов открытых объектов.
- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12576) — Получить статистику страниц: обращения к данным и метаданным, попадания, промахи, вытеснения и обходы буфера.
- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12593) — Получить указатель на дескриптор файла виртуального файлового драйвера.
- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12607) — Установить границу выделенного пространства файла: EOA = max(EOA, EOF) + increment.
- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12620) — Проверить возможность открыть container_name с параметрами доступа fapl_id.
- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12633)
- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12645) — Подключить файл child в области loc и name с параметрами plist; для набора, типа или атрибута используется место его присоединения.
- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12660) — Открыть существующий файл HDF5.
- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12674)
- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12692) — Получить новый идентификатор уже открытого файла file_id.
- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12704)
- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12720) — Сбросить счётчики статистики попаданий в cache для указанного файла.
- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12732) — Сбросить статистику буферизации страниц файла file_id.
- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12744) — Задать настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12757)
- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12770) — Изменить границы допустимых версий формата открытого файла file_id.
- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12784) — Настроить cache метаданных файла по config_ptr.
- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12797) — Задать режим атомарности MPI.
- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12810) — Начать запись событий cache метаданных, если ведение журнала разрешено.
- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12822) — Включить для файла file_id запись в режиме SWMR: один записывающий процесс и несколько читающих.
- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12834) — Остановить запись событий cache метаданных, если она ведётся.
- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12846) — Отсоединить смонтированный файл HDF5.
- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24465) — Освободить память, выделенную через H5allocate_memory() или средствами HDF5 для вызывающего кода.

### Файловые драйверы

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `filename` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | Объект файлового драйвера и диапазоны физического I/O. Vector-варианты получают параллельные массивы адресов, размеров и буферов с общим count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11654)
- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11669)
- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11681)
- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11694)
- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11710)
- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11723) — Запросить возможности VFD по идентификатору до открытия файла.
- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11736)
- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11750)
- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11766)
- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11779)
- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11792)
- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11806)
- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11818)
- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11830)
- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11843) — Получить число редакций файла onion.
- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11857)
- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11872)
- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11885)
- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11902)
- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11922)
- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11942)
- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11960)
- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11980)
- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L11992)
- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12006) — Получить имена физических частей, составляющих логический файл HDF5 при использовании subfiling VFD.
- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12020)
- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12034)
- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12046)
- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12058)
- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12075)
- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12095)
- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12115)
- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12133)
- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12227) — Удалить файл filename с параметрами доступа fapl_id.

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

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22637)
- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22652)
- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22673)
- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22689)
- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22707)
- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22723)
- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22741)
- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22758)
- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22775)
- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22792)
- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22809)
- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22824)
- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22841)
- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22951)
- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22966)
- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22988)
- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23004)
- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23022)
- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23038)
- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23056)
- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23076)
- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23092)
- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23112)
- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23127)
- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23148)
- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23164)
- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23182)
- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23198)
- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23216)

### Передача операций с файлами и деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `src_name`, `dst_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23232)
- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23247)
- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23264)
- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23280)
- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23296)
- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23312)
- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23330)
- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23515)
- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23530)
- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23550)
- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23566)
- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23584)
- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23600)
- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23618)
- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23716)
- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23736)
- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23755)
- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23772)
- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23792)
- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23809)
- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23829)
- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23874)
- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23886)
- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23908)
- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23925) — Проверить, представляет ли идентификатор объект нативного коннектора VOL.
- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23938)
- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23955)
- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23972)
- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23992)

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

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22856) — Закрыть идентификатор коннектора VOL.
- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22868) — Закрыть внутреннее состояние библиотеки HDF5.
- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22880)
- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22894)
- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22909)
- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22923)
- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22937)
- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23346)
- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23360)
- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23373)
- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23385)
- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23398)
- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23411) — Получить идентификатор зарегистрированного коннектора VOL для указанного объекта.
- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23423) — Получить идентификатор зарегистрированного коннектора VOL по имени.
- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23435) — Получить идентификатор зарегистрированного коннектора VOL по числовому значению.
- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23447) — Получить имя коннектора VOL, связанного с объектом или файлом, в пределах заданного размера.
- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23461)
- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23475)
- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23488)
- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23501)
- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23634)
- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23647)
- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23661)
- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23676)
- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23692) — Проверить регистрацию коннектора VOL по имени.
- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23704) — Проверить регистрацию коннектора VOL по числовому значению.
- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23846) — Преобразовать адрес `haddr_t` в токен нативного коннектора VOL.
- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L23860) — Преобразовать токен нативного коннектора VOL в адрес `haddr_t`.
- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24009) — Открыть внутренний контекст HDF5.
- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24021)
- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24037) — Проверить поддержку заданной необязательной операции callback коннектором VOL.
- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24052) — Зарегистрировать коннектор виртуального объектного слоя VOL.
- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24065) — Зарегистрировать коннектор VOL по имени.
- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24078) — Зарегистрировать коннектор VOL по числовому значению.
- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24091)
- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24105)
- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24119)
- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24132)
- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24147)
- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24161)
- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24175)
- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24189)
- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24204)
- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24216)
- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24228)
- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24240)
- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24256)
- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24272)
- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24288) — Удалить регистрацию коннектора VOL.
- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24300)
- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24313)
- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24326)
- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24341) — Обернуть внутренний объект с использованием контекста обёртки и зарегистрировать hid_t результата.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
