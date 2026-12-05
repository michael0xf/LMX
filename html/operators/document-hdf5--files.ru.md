# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-files"></a>
## Файлы и драйверы

Файл открывают или создают, выполняют операции и закрывают. VFD определяет физический доступ к данным, а VOL соединяет интерфейс объектов HDF5 с выбранным способом хранения.

### Открытые файлы и их свойства

- `document\hdf5\H5Fclear_elink_file_cache` — Удалить дочерние файлы из cache внешних файлов; файлы закроются, если их больше никто не удерживает открытыми.
- `document\hdf5\H5Fclose` — Сбросить данные в хранилище и закрыть доступ к файлу file_id.
- `document\hdf5\H5Fclose_async`
- `document\hdf5\H5Fcreate` — Создать файл HDF5 с заданным именем и списками свойств.
- `document\hdf5\H5Fcreate_async`
- `document\hdf5\H5Fflush` — Немедленно записать буферы файла в хранилище, сохранив данные в cache.
- `document\hdf5\H5Fflush_async`
- `document\hdf5\H5Fformat_convert`
- `document\hdf5\H5Fget_access_plist` — Получить идентификатор списка свойств доступа к файлу.
- `document\hdf5\H5Fget_create_plist`
- `document\hdf5\H5Fget_dset_no_attrs_hint` — Получить настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- `document\hdf5\H5Fget_eoa` — Получить границу выделенного пространства файла EOA в параметр eoa.
- `document\hdf5\H5Fget_file_image` — Получить копию образа открытого файла.
- `document\hdf5\H5Fget_fileno`
- `document\hdf5\H5Fget_filesize` — Получить размер файла file_id.
- `document\hdf5\H5Fget_free_sections` — Получить сведения о свободных областях файла file_id для заданного типа менеджера свободного пространства.
- `document\hdf5\H5Fget_freespace` — Получить объём свободного места в файле в байтах.
- `document\hdf5\H5Fget_info1`
- `document\hdf5\H5Fget_info2` — Получить общие сведения о файле объекта obj_id в структуру file_info типа H5F_info2_t.
- `document\hdf5\H5Fget_intent` — Определить, открыт ли файл для чтения и записи или только для чтения.
- `document\hdf5\H5Fget_mdc_config`
- `document\hdf5\H5Fget_mdc_hit_rate` — Получить долю попаданий в cache метаданных с последнего сброса статистики: hits / (hits + misses).
- `document\hdf5\H5Fget_mdc_image_info` — Получить сведения об образе cache, если он существует.
- `document\hdf5\H5Fget_mdc_logging_status` — Получить текущее состояние журналирования кеша метаданных.
- `document\hdf5\H5Fget_mdc_size` — Получить сведения о размерах cache метаданных файла через выходные параметры.
- `document\hdf5\H5Fget_metadata_read_retry_info` — Получить число повторных чтений метаданных с контрольными суммами для файла file_id.
- `document\hdf5\H5Fget_mpi_atomicity` — Получить текущий режим согласованности доступа к данным файла file_id.
- `document\hdf5\H5Fget_name` — Получить имя файла, которому принадлежит объект obj_id.
- `document\hdf5\H5Fget_obj_count` — Получить число идентификаторов открытых объектов файла.
- `document\hdf5\H5Fget_obj_ids` — Получить список идентификаторов открытых объектов.
- `document\hdf5\H5Fget_page_buffering_stats` — Получить статистику страниц: обращения к данным и метаданным, попадания, промахи, вытеснения и обходы буфера.
- `document\hdf5\H5Fget_vfd_handle` — Получить указатель на дескриптор файла виртуального файлового драйвера.
- `document\hdf5\H5Fincrement_filesize` — Установить границу выделенного пространства файла: EOA = max(EOA, EOF) + increment.
- `document\hdf5\H5Fis_accessible` — Проверить возможность открыть container_name с параметрами доступа fapl_id.
- `document\hdf5\H5Fis_hdf5`
- `document\hdf5\H5Fmount` — Подключить файл child в области loc и name с параметрами plist; для набора, типа или атрибута используется место его присоединения.
- `document\hdf5\H5Fopen` — Открыть существующий файл HDF5.
- `document\hdf5\H5Fopen_async`
- `document\hdf5\H5Freopen` — Получить новый идентификатор уже открытого файла file_id.
- `document\hdf5\H5Freopen_async`
- `document\hdf5\H5Freset_mdc_hit_rate_stats` — Сбросить счётчики статистики попаданий в cache для указанного файла.
- `document\hdf5\H5Freset_page_buffering_stats` — Сбросить статистику буферизации страниц файла file_id.
- `document\hdf5\H5Fset_dset_no_attrs_hint` — Задать настройку, указывающую на отсутствие атрибутов у наборов файла file_id.
- `document\hdf5\H5Fset_latest_format`
- `document\hdf5\H5Fset_libver_bounds` — Изменить границы допустимых версий формата открытого файла file_id.
- `document\hdf5\H5Fset_mdc_config` — Настроить cache метаданных файла по config_ptr.
- `document\hdf5\H5Fset_mpi_atomicity` — Задать режим атомарности MPI.
- `document\hdf5\H5Fstart_mdc_logging` — Начать запись событий cache метаданных, если ведение журнала разрешено.
- `document\hdf5\H5Fstart_swmr_write` — Включить для файла file_id запись в режиме SWMR: один записывающий процесс и несколько читающих.
- `document\hdf5\H5Fstop_mdc_logging` — Остановить запись событий cache метаданных, если она ведётся.
- `document\hdf5\H5Funmount` — Отсоединить смонтированный файл HDF5.
- `document\hdf5\H5free_memory` — Освободить память, выделенную через H5allocate_memory() или средствами HDF5 для вызывающего кода.

### Файловые драйверы

- `document\hdf5\H5FDalloc`
- `document\hdf5\H5FDclose`
- `document\hdf5\H5FDcmp`
- `document\hdf5\H5FDctl`
- `document\hdf5\H5FDdelete`
- `document\hdf5\H5FDdriver_query` — Запросить возможности VFD по идентификатору до открытия файла.
- `document\hdf5\H5FDflush`
- `document\hdf5\H5FDfree`
- `document\hdf5\H5FDget_eoa`
- `document\hdf5\H5FDget_eof`
- `document\hdf5\H5FDget_vfd_handle`
- `document\hdf5\H5FDis_driver_registered_by_name`
- `document\hdf5\H5FDis_driver_registered_by_value`
- `document\hdf5\H5FDlock`
- `document\hdf5\H5FDonion_get_revision_count` — Получить число редакций файла onion.
- `document\hdf5\H5FDopen`
- `document\hdf5\H5FDquery`
- `document\hdf5\H5FDread`
- `document\hdf5\H5FDread_from_selection`
- `document\hdf5\H5FDread_selection`
- `document\hdf5\H5FDread_vector`
- `document\hdf5\H5FDread_vector_from_selection`
- `document\hdf5\H5FDregister`
- `document\hdf5\H5FDset_eoa`
- `document\hdf5\H5FDsubfiling_get_file_mapping` — Получить имена физических частей, составляющих логический файл HDF5 при использовании subfiling VFD.
- `document\hdf5\H5FDtruncate`
- `document\hdf5\H5FDunlock`
- `document\hdf5\H5FDunregister`
- `document\hdf5\H5FDwrite`
- `document\hdf5\H5FDwrite_from_selection`
- `document\hdf5\H5FDwrite_selection`
- `document\hdf5\H5FDwrite_vector`
- `document\hdf5\H5FDwrite_vector_from_selection`
- `document\hdf5\H5Fdelete` — Удалить файл filename с параметрами доступа fapl_id.

### Передача операций с данными коннектору

- `document\hdf5\H5VLattr_close`
- `document\hdf5\H5VLattr_create`
- `document\hdf5\H5VLattr_get`
- `document\hdf5\H5VLattr_open`
- `document\hdf5\H5VLattr_optional`
- `document\hdf5\H5VLattr_optional_op`
- `document\hdf5\H5VLattr_read`
- `document\hdf5\H5VLattr_specific`
- `document\hdf5\H5VLattr_write`
- `document\hdf5\H5VLblob_get`
- `document\hdf5\H5VLblob_optional`
- `document\hdf5\H5VLblob_put`
- `document\hdf5\H5VLblob_specific`
- `document\hdf5\H5VLdataset_close`
- `document\hdf5\H5VLdataset_create`
- `document\hdf5\H5VLdataset_get`
- `document\hdf5\H5VLdataset_open`
- `document\hdf5\H5VLdataset_optional`
- `document\hdf5\H5VLdataset_optional_op`
- `document\hdf5\H5VLdataset_read`
- `document\hdf5\H5VLdataset_specific`
- `document\hdf5\H5VLdataset_write`
- `document\hdf5\H5VLdatatype_close`
- `document\hdf5\H5VLdatatype_commit`
- `document\hdf5\H5VLdatatype_get`
- `document\hdf5\H5VLdatatype_open`
- `document\hdf5\H5VLdatatype_optional`
- `document\hdf5\H5VLdatatype_optional_op`
- `document\hdf5\H5VLdatatype_specific`

### Передача операций с файлами и деревом

- `document\hdf5\H5VLfile_close`
- `document\hdf5\H5VLfile_create`
- `document\hdf5\H5VLfile_get`
- `document\hdf5\H5VLfile_open`
- `document\hdf5\H5VLfile_optional`
- `document\hdf5\H5VLfile_optional_op`
- `document\hdf5\H5VLfile_specific`
- `document\hdf5\H5VLgroup_close`
- `document\hdf5\H5VLgroup_create`
- `document\hdf5\H5VLgroup_get`
- `document\hdf5\H5VLgroup_open`
- `document\hdf5\H5VLgroup_optional`
- `document\hdf5\H5VLgroup_optional_op`
- `document\hdf5\H5VLgroup_specific`
- `document\hdf5\H5VLlink_copy`
- `document\hdf5\H5VLlink_create`
- `document\hdf5\H5VLlink_get`
- `document\hdf5\H5VLlink_move`
- `document\hdf5\H5VLlink_optional`
- `document\hdf5\H5VLlink_optional_op`
- `document\hdf5\H5VLlink_specific`
- `document\hdf5\H5VLobject`
- `document\hdf5\H5VLobject_copy`
- `document\hdf5\H5VLobject_get`
- `document\hdf5\H5VLobject_is_native` — Проверить, представляет ли идентификатор объект нативного коннектора VOL.
- `document\hdf5\H5VLobject_open`
- `document\hdf5\H5VLobject_optional`
- `document\hdf5\H5VLobject_optional_op`
- `document\hdf5\H5VLobject_specific`

### Регистрация коннекторов, состояние и запросы

- `document\hdf5\H5VLclose` — Закрыть идентификатор коннектора VOL.
- `document\hdf5\H5VLclose_lib_context` — Закрыть внутреннее состояние библиотеки HDF5.
- `document\hdf5\H5VLcmp_connector_cls`
- `document\hdf5\H5VLcmp_connector_info`
- `document\hdf5\H5VLconnector_info_to_str`
- `document\hdf5\H5VLconnector_str_to_info`
- `document\hdf5\H5VLcopy_connector_info`
- `document\hdf5\H5VLfind_opt_operation`
- `document\hdf5\H5VLfree_connector_info`
- `document\hdf5\H5VLfree_lib_state`
- `document\hdf5\H5VLfree_wrap_ctx`
- `document\hdf5\H5VLget_cap_flags`
- `document\hdf5\H5VLget_connector_id` — Получить идентификатор зарегистрированного коннектора VOL для указанного объекта.
- `document\hdf5\H5VLget_connector_id_by_name` — Получить идентификатор зарегистрированного коннектора VOL по имени.
- `document\hdf5\H5VLget_connector_id_by_value` — Получить идентификатор зарегистрированного коннектора VOL по числовому значению.
- `document\hdf5\H5VLget_connector_name` — Получить имя коннектора VOL, связанного с объектом или файлом, в пределах заданного размера.
- `document\hdf5\H5VLget_file_type`
- `document\hdf5\H5VLget_object`
- `document\hdf5\H5VLget_value`
- `document\hdf5\H5VLget_wrap_ctx`
- `document\hdf5\H5VLinitialize`
- `document\hdf5\H5VLintrospect_get_cap_flags`
- `document\hdf5\H5VLintrospect_get_conn_cls`
- `document\hdf5\H5VLintrospect_opt_query`
- `document\hdf5\H5VLis_connector_registered_by_name` — Проверить регистрацию коннектора VOL по имени.
- `document\hdf5\H5VLis_connector_registered_by_value` — Проверить регистрацию коннектора VOL по числовому значению.
- `document\hdf5\H5VLnative_addr_to_token` — Преобразовать адрес `haddr_t` в токен нативного коннектора VOL.
- `document\hdf5\H5VLnative_token_to_addr` — Преобразовать токен нативного коннектора VOL в адрес `haddr_t`.
- `document\hdf5\H5VLopen_lib_context` — Открыть внутренний контекст HDF5.
- `document\hdf5\H5VLoptional`
- `document\hdf5\H5VLquery_optional` — Проверить поддержку заданной необязательной операции callback коннектором VOL.
- `document\hdf5\H5VLregister_connector` — Зарегистрировать коннектор виртуального объектного слоя VOL.
- `document\hdf5\H5VLregister_connector_by_name` — Зарегистрировать коннектор VOL по имени.
- `document\hdf5\H5VLregister_connector_by_value` — Зарегистрировать коннектор VOL по числовому значению.
- `document\hdf5\H5VLregister_opt_operation`
- `document\hdf5\H5VLrequest_cancel`
- `document\hdf5\H5VLrequest_free`
- `document\hdf5\H5VLrequest_notify`
- `document\hdf5\H5VLrequest_optional`
- `document\hdf5\H5VLrequest_optional_op`
- `document\hdf5\H5VLrequest_specific`
- `document\hdf5\H5VLrequest_wait`
- `document\hdf5\H5VLrestore_lib_state`
- `document\hdf5\H5VLretrieve_lib_state`
- `document\hdf5\H5VLterminate`
- `document\hdf5\H5VLtoken_cmp`
- `document\hdf5\H5VLtoken_from_str`
- `document\hdf5\H5VLtoken_to_str`
- `document\hdf5\H5VLunregister_connector` — Удалить регистрацию коннектора VOL.
- `document\hdf5\H5VLunregister_opt_operation`
- `document\hdf5\H5VLunwrap_object`
- `document\hdf5\H5VLwrap_object`
- `document\hdf5\H5VLwrap_register` — Обернуть внутренний объект с использованием контекста обёртки и зарегистрировать hid_t результата.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
