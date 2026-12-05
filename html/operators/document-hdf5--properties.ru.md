# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-properties"></a>
## Параметры доступа и хранения

Property list настраивает создание, доступ и передачу данных. Выбирают нужный класс списка, задают параметры и передают его соответствующей операции; chunk, фильтры и cache относятся к разным аспектам хранения.

### Последовательные таблицы записей

- `document\hdf5\H5PTappend` — Добавить пакеты в конец таблицы пакетов.
- `document\hdf5\H5PTclose` — Закрыть открытую таблицу пакетов.
- `document\hdf5\H5PTcreate` — Создать таблицу пакетов фиксированной или переменной длины.
- `document\hdf5\H5PTcreate_fl`
- `document\hdf5\H5PTcreate_index` — Сбросить индекс таблицы пакетов на первый пакет.
- `document\hdf5\H5PTfree_vlen_buff` — Освободить память, выделенную при чтении пакетов переменной длины.
- `document\hdf5\H5PTget_dataset` — Получить набор данных, на котором основана таблица пакетов.
- `document\hdf5\H5PTget_index` — Получить текущий индекс записи в таблице пакетов.
- `document\hdf5\H5PTget_next` — Прочитать пакеты из таблицы начиная с текущего индекса.
- `document\hdf5\H5PTget_num_packets` — Получить число пакетов в таблице.
- `document\hdf5\H5PTget_type` — Получить тип данных, на котором основана таблица пакетов.
- `document\hdf5\H5PTis_valid` — Проверить, указывает ли идентификатор на таблицу пакетов.
- `document\hdf5\H5PTis_varlen` — Определить, содержит ли таблица пакеты переменной или фиксированной длины.
- `document\hdf5\H5PTopen` — Открыть существующую таблицу пакетов dset_name в файле или группе loc_id.
- `document\hdf5\H5PTread_packets` — Прочитать указанное число пакетов из таблицы пакетов.
- `document\hdf5\H5PTset_index` — Задать индекс таблицы пакетов.

### Выбор драйвера и параллельный доступ

- `document\hdf5\H5Pget_driver` — Получить идентификатор низкоуровневого файлового драйвера из списка свойств plist_id.
- `document\hdf5\H5Pget_driver_config_str` — Получить строковое представление конфигурации файлового драйвера.
- `document\hdf5\H5Pget_driver_info` — Получить указатель на параметры низкоуровневого файлового драйвера из plist_id.
- `document\hdf5\H5Pget_dxpl_mpio` — Получить режим передачи данных из dxpl_id.
- `document\hdf5\H5Pget_elink_fapl`
- `document\hdf5\H5Pget_fapl_core` — Получить свойства драйвера H5FD_CORE, заданные через H5Pset_fapl_core.
- `document\hdf5\H5Pget_fapl_direct` — Получить выравнивание памяти, размер блока файловой системы и размер буфера копирования драйвера H5FD_DIRECT.
- `document\hdf5\H5Pget_fapl_family` — Получить список свойств доступа для драйвера семейства файлов.
- `document\hdf5\H5Pget_fapl_hdfs` — Получить свойства драйвера H5FD_HDFS.
- `document\hdf5\H5Pget_fapl_ioc` — Получить свойства драйвера H5FD_IOC из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_mirror` — Получить свойства драйвера H5FD_MIRROR.
- `document\hdf5\H5Pget_fapl_mpio` — Получить сведения о коммуникаторе MPI IO.
- `document\hdf5\H5Pget_fapl_multi` — Получить параметры многофайлового доступа.
- `document\hdf5\H5Pget_fapl_onion` — Получить параметры драйвера onion в структуру H5FD_onion_fapl_info_t.
- `document\hdf5\H5Pget_fapl_ros3` — Получить свойства драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_ros3_block_caching` — Получить параметры cache блоков ввода-вывода H5FD_ROS3 из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_ros3_endpoint` — Получить URL конечной точки драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_ros3_token` — Получить токен сеанса или безопасности H5FD_ROS3 из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_splitter` — Получить параметры драйвера splitter из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_fapl_subfiling` — Получить свойства драйвера H5FD_SUBFILING.
- `document\hdf5\H5Pget_mpio_actual_chunk_opt_mode` — Получить фактически использованный способ оптимизации блоков при запросе коллективного ввода-вывода.
- `document\hdf5\H5Pget_mpio_actual_io_mode` — Получить фактический вид ввода-вывода для области, выбранной текущим процессом.
- `document\hdf5\H5Pget_mpio_no_collective_cause` — Получить причины выбора неколлективного ввода-вывода.
- `document\hdf5\H5Pset_driver` — Выбрать файловый драйвер driver_id и необязательные параметры driver_info для plist_id.
- `document\hdf5\H5Pset_driver_by_name` — Выбрать файловый драйвер по имени driver_name и необязательной строке параметров driver_config.
- `document\hdf5\H5Pset_driver_by_value` — Выбрать файловый драйвер по значению driver_value и необязательной строке параметров driver_config.
- `document\hdf5\H5Pset_dxpl_mpio` — Задать режим передачи xfer_mode в dxpl_id.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt` — Выбрать совместный ввод-вывод связанных блоков или отдельную обработку нескольких блоков.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num` — Задать числовой порог использования совместного ввода-вывода связанных блоков.
- `document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio` — Задать порог коллективного ввода-вывода по доле процессов, совместно обращающихся к блочному набору.
- `document\hdf5\H5Pset_dxpl_mpio_collective_opt` — Задать режим opt_mode для операций ввода-вывода с dxpl_id.
- `document\hdf5\H5Pset_elink_fapl` — Задать fapl_id для доступа к файлу назначения внешней ссылки с параметрами lapl_id.
- `document\hdf5\H5Pset_fapl_core` — Выбрать драйвер H5FD_CORE в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_direct` — Выбрать драйвер прямого ввода-вывода H5FD_DIRECT в fapl_id.
- `document\hdf5\H5Pset_fapl_family` — Выбрать драйвер семейства файлов в fapl_id.
- `document\hdf5\H5Pset_fapl_hdfs` — Выбрать драйвер H5FD_HDFS в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_ioc` — Выбрать драйвер H5FD_IOC в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_log`
- `document\hdf5\H5Pset_fapl_mirror` — Выбрать драйвер H5FD_MIRROR в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_mpio` — Сохранить коммуникатор MPI comm и параметры info в fapl_id.
- `document\hdf5\H5Pset_fapl_multi` — Выбрать многофайловый драйвер в fapl_id.
- `document\hdf5\H5Pset_fapl_onion` — Задать структуру H5FD_onion_fapl_info_t для драйвера onion.
- `document\hdf5\H5Pset_fapl_ros3` — Настроить список свойств доступа к файлу на использование драйвера H5FD_ROS3.
- `document\hdf5\H5Pset_fapl_ros3_block_caching` — Настроить cache драйвера H5FD_ROS3 для уменьшения числа запросов к S3.
- `document\hdf5\H5Pset_fapl_ros3_endpoint` — Задать адрес конечной точки драйвера H5FD_ROS3.
- `document\hdf5\H5Pset_fapl_ros3_token` — Задать токен сеанса или безопасности драйвера H5FD_ROS3.
- `document\hdf5\H5Pset_fapl_sec2` — Выбрать драйвер H5FD_SEC2 в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_split` — Настроить многофайловый драйвер на раздельное хранение данных и метаданных.
- `document\hdf5\H5Pset_fapl_splitter` — Выбрать драйвер splitter в fapl_id.
- `document\hdf5\H5Pset_fapl_stdio` — Выбрать драйвер stdio, использующий стандартный потоковый ввод-вывод.
- `document\hdf5\H5Pset_fapl_subfiling` — Выбрать драйвер H5FD_SUBFILING в параметрах доступа к файлу.
- `document\hdf5\H5Pset_fapl_windows` — Выбрать стандартный драйвер ввода-вывода HDF5 для Windows.

### Размещение, блоки и фильтры

- `document\hdf5\H5Pall_filters_avail` — Проверить доступность всех фильтров из списка свойств создания набора или группы plist_id.
- `document\hdf5\H5Pfill_value_defined` — Проверить, задано ли значение заполнения в списке свойств создания набора plist.
- `document\hdf5\H5Pget_alloc_time` — Получить момент выделения хранилища для данных набора.
- `document\hdf5\H5Pget_chunk` — Получить размеры блоков набора с блочным размещением.
- `document\hdf5\H5Pget_chunk_cache` — Получить число слотов хеш-таблицы cache блоков, предел объёма в байтах и политику вытеснения.
- `document\hdf5\H5Pget_chunk_opts` — Получить настройку обработки граничных блоков из plist_id.
- `document\hdf5\H5Pget_external` — Получить сведения о внешнем файле.
- `document\hdf5\H5Pget_external_count` — Получить число внешних файлов набора.
- `document\hdf5\H5Pget_fill_time` — Получить момент записи значений заполнения в набор.
- `document\hdf5\H5Pget_fill_value` — Получить значение заполнения набора из plist_id.
- `document\hdf5\H5Pget_filter1`
- `document\hdf5\H5Pget_filter2` — Получить сведения о фильтре по его номеру в цепочке фильтров.
- `document\hdf5\H5Pget_filter_by_id1`
- `document\hdf5\H5Pget_filter_by_id2` — Получить сведения о фильтре filter_id.
- `document\hdf5\H5Pget_layout` — Получить способ размещения данных набора.
- `document\hdf5\H5Pget_nfilters` — Получить число фильтров в цепочке plist_id.
- `document\hdf5\H5Pget_virtual_count` — Получить число отображений виртуального набора dcpl_id.
- `document\hdf5\H5Pget_virtual_dsetname` — Получить имя исходного набора для отображения index виртуального набора dcpl_id.
- `document\hdf5\H5Pget_virtual_filename` — Получить имя исходного файла для отображения index виртуального набора dcpl_id.
- `document\hdf5\H5Pget_virtual_prefix` — Получить префикс путей исходных файлов виртуального набора.
- `document\hdf5\H5Pget_virtual_printf_gap` — Получить допустимое число пропусков файлов или наборов в последовательности имён printf при определении размера неограниченного виртуального набора.
- `document\hdf5\H5Pget_virtual_spatial_tree` — Получить признак использования пространственного дерева из dcpl_id.
- `document\hdf5\H5Pget_virtual_srcspace` — Получить описание выбранной области исходного набора для отображения index виртуального набора dcpl_id.
- `document\hdf5\H5Pget_virtual_view` — Получить флаг представления виртуального набора из dapl_id.
- `document\hdf5\H5Pget_virtual_vspace` — Получить описание выбранной области виртуального набора для отображения index в dcpl_id.
- `document\hdf5\H5Pmodify_filter` — Изменить фильтр в цепочке списка свойств создания набора или группы plist_id.
- `document\hdf5\H5Premove_filter` — Удалить фильтр из цепочки списка свойств создания набора или группы plist_id.
- `document\hdf5\H5Pset_alloc_time` — Задать момент выделения хранилища для данных набора.
- `document\hdf5\H5Pset_chunk` — Задать размеры блоков набора с блочным размещением.
- `document\hdf5\H5Pset_chunk_cache` — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для доступа к набору.
- `document\hdf5\H5Pset_chunk_opts` — Задать настройку граничных блоков в dcpl_id.
- `document\hdf5\H5Pset_deflate` — Добавить сжатие deflate с уровнем level в параметры создания набора или группы plist_id.
- `document\hdf5\H5Pset_external` — Добавить внешний файл в список внешних файлов.
- `document\hdf5\H5Pset_fill_time` — Задать момент записи значений заполнения в набор.
- `document\hdf5\H5Pset_fill_value` — Задать значение заполнения набора; value интерпретируется как type_id.
- `document\hdf5\H5Pset_filter`
- `document\hdf5\H5Pset_filter_callback`
- `document\hdf5\H5Pset_fletcher32` — Добавить фильтр контрольной суммы Fletcher32 в plist_id.
- `document\hdf5\H5Pset_layout` — Выбрать способ размещения данных набора.
- `document\hdf5\H5Pset_scaleoffset` — Добавить фильтр scale-offset к набору.
- `document\hdf5\H5Pset_shuffle` — Добавить фильтр перестановки байтов shuffle в plist_id.
- `document\hdf5\H5Pset_szip`
- `document\hdf5\H5Pset_virtual` — Сопоставить элементы виртуального набора vspace_id элементам исходного набора src_space_id.
- `document\hdf5\H5Pset_virtual_prefix` — Задать префикс путей исходных файлов виртуального набора.
- `document\hdf5\H5Pset_virtual_printf_gap` — Задать предел gap_size пропущенных файлов или наборов с именами printf, после которого поиск источников виртуального набора прекращается.
- `document\hdf5\H5Pset_virtual_spatial_tree` — Задать использование пространственного дерева в dcpl_id.
- `document\hdf5\H5Pset_virtual_view` — Задать представление виртуального набора флагом view в dapl_id.

### Cache и буферизация

- `document\hdf5\H5Pget_alignment` — Получить параметры выравнивания из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_all_coll_metadata_ops` — Получить режим коллективного чтения метаданных из plist_id в is_collective.
- `document\hdf5\H5Pget_buffer` — Получить параметры буферов, заданные через H5Pset_buffer.
- `document\hdf5\H5Pget_cache` — Получить пределы числа элементов и байтов cache блоков данных и его политику вытеснения.
- `document\hdf5\H5Pget_coll_metadata_write` — Получить режим коллективной записи метаданных в is_collective.
- `document\hdf5\H5Pget_elink_file_cache_size` — Получить допустимое число открытых файлов в cache внешних ссылок.
- `document\hdf5\H5Pget_file_space_page_size` — Получить размер страницы файлового пространства в fsp_size.
- `document\hdf5\H5Pget_meta_block_size` — Получить текущий размер блока метаданных.
- `document\hdf5\H5Pget_metadata_read_attempts` — Получить число попыток чтения метаданных из plist_id.
- `document\hdf5\H5Pget_page_buffer_size` — Получить предельный размер буфера страниц и минимальные доли для метаданных и исходных данных.
- `document\hdf5\H5Pget_sieve_buf_size` — Получить максимальный размер буфера выборочного ввода-вывода данных.
- `document\hdf5\H5Pset_alignment` — Задать выравнивание файловых объектов размером от threshold байтов по адресам, кратным alignment.
- `document\hdf5\H5Pset_all_coll_metadata_ops` — Задать режим коллективного чтения метаданных в plist_id.
- `document\hdf5\H5Pset_buffer` — Задать буфер преобразования типов и вспомогательный буфер.
- `document\hdf5\H5Pset_cache` — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для наборов файла.
- `document\hdf5\H5Pset_coll_metadata_write` — Выбрать коллективную запись метаданных значением 1 или независимую значением 0.
- `document\hdf5\H5Pset_elink_file_cache_size` — Задать число файлов, удерживаемых открытыми в cache внешних ссылок.
- `document\hdf5\H5Pset_file_space_page_size` — Задать размер страницы файлового пространства fsp_size для размещения и буферизации страниц.
- `document\hdf5\H5Pset_meta_block_size` — Задать минимальный размер выделяемого блока метаданных при использовании их объединения драйвером VFL.
- `document\hdf5\H5Pset_metadata_read_attempts` — Задать число попыток чтения метаданных с контрольными суммами для файла в режиме SWMR.
- `document\hdf5\H5Pset_page_buffer_size` — Задать максимальный размер буфера страниц buf_size в байтах.
- `document\hdf5\H5Pset_sieve_buf_size` — Задать максимальный размер буфера выборочного ввода-вывода данных в байтах.

### Создание объектов и разрешение имён

- `document\hdf5\H5Pget_attr_creation_order` — Получить настройки отслеживания и индексирования порядка создания атрибутов.
- `document\hdf5\H5Pget_attr_phase_change` — Получить пороговые значения выбора способа хранения атрибутов.
- `document\hdf5\H5Pget_char_encoding` — Получить кодировку имён ссылок или атрибутов, создаваемых с plist_id.
- `document\hdf5\H5Pget_copy_object` — Получить параметры plist_id, применяемые при копировании объекта.
- `document\hdf5\H5Pget_create_intermediate_group` — Проверить, разрешено ли создавать недостающие промежуточные группы на пути нового или перемещаемого объекта.
- `document\hdf5\H5Pget_dset_no_attrs_hint` — Получить настройку отсутствия атрибутов набора из dcpl_id.
- `document\hdf5\H5Pget_efile_prefix` — Получить префикс пути поиска внешних файлов набора с внешним хранилищем.
- `document\hdf5\H5Pget_elink_acc_flags` — Получить флаги доступа для открытия файла назначения внешней ссылки.
- `document\hdf5\H5Pget_elink_cb` — Получить пользовательский callback обхода внешних ссылок.
- `document\hdf5\H5Pget_elink_prefix` — Получить префикс путей внешних ссылок.
- `document\hdf5\H5Pget_est_link_info` — Получить ожидаемое число ссылок в группе и среднюю длину их имён из plist_id.
- `document\hdf5\H5Pget_link_creation_order` — Проверить, отслеживается и индексируется ли порядок создания ссылок группы.
- `document\hdf5\H5Pget_link_phase_change` — Получить пороги перехода между компактным и плотным хранением ссылок группы.
- `document\hdf5\H5Pget_nlinks` — Получить предел переходов по мягким и пользовательским ссылкам, после которого обход прекращается как циклический.
- `document\hdf5\H5Pget_object_flush_cb` — Получить пользовательский callback сброса объекта из fapl_id.
- `document\hdf5\H5Pset_attr_creation_order` — Задать отслеживание и индексирование порядка создания атрибутов.
- `document\hdf5\H5Pset_attr_phase_change` — Задать пороги выбора способа хранения атрибутов.
- `document\hdf5\H5Pset_char_encoding` — Задать кодировку имён ссылок и атрибутов, создаваемых с plist_id.
- `document\hdf5\H5Pset_copy_object` — Задать параметры копирования объекта в plist_id.
- `document\hdf5\H5Pset_create_intermediate_group`
- `document\hdf5\H5Pset_dset_no_attrs_hint` — Задать настройку отсутствия атрибутов набора в dcpl_id.
- `document\hdf5\H5Pset_efile_prefix` — Задать префикс поиска файлов данных набора с внешним хранилищем.
- `document\hdf5\H5Pset_elink_acc_flags` — Задать флаги доступа при открытии файла назначения внешней ссылки.
- `document\hdf5\H5Pset_elink_cb` — Задать пользовательский callback обхода внешних ссылок в lapl_id.
- `document\hdf5\H5Pset_elink_prefix` — Задать префикс путей внешних ссылок.
- `document\hdf5\H5Pset_est_link_info` — Задать ожидаемое число ссылок группы и среднюю длину их имён в plist_id.
- `document\hdf5\H5Pset_link_creation_order` — Задать отслеживание и индексирование порядка создания ссылок группы.
- `document\hdf5\H5Pset_link_phase_change` — Задать пороги перехода между компактным и плотным хранением ссылок группы.
- `document\hdf5\H5Pset_nlinks` — Задать предел переходов по мягким и пользовательским ссылкам до прекращения обхода как циклического.
- `document\hdf5\H5Pset_object_flush_cb` — Задать callback, вызываемый при сбросе объекта в файл.

### Параметры файла и его служебных структур

- `document\hdf5\H5Pget_btree_ratios` — Получить коэффициенты разделения B-дерева из списка свойств передачи данных.
- `document\hdf5\H5Pget_core_write_tracking` — Получить параметры отслеживания записи драйвером core VFD.
- `document\hdf5\H5Pget_family_offset` — Получить смещение offset из fapl_id для низкоуровневого доступа к выбранному файлу семейства.
- `document\hdf5\H5Pget_fclose_degree` — Получить режим закрытия файла degree из fapl_id.
- `document\hdf5\H5Pget_file_image` — Получить копию образа, назначенного драйверу как начальное содержимое файла.
- `document\hdf5\H5Pget_file_image_callbacks` — Получить callback для работы с образами файлов, открытых с fapl_id.
- `document\hdf5\H5Pget_file_locking` — Получить параметры блокировки файлов из fapl_id.
- `document\hdf5\H5Pget_file_space`
- `document\hdf5\H5Pget_file_space_strategy` — Получить стратегию управления файловым пространством, сохранение сведений о свободных областях и пороговый размер.
- `document\hdf5\H5Pget_istore_k` — Получить половину порядка B-дерева индексированного хранилища.
- `document\hdf5\H5Pget_libver_bounds` — Получить нижнюю и верхнюю границы версий, определяющие допустимые форматы создаваемых объектов.
- `document\hdf5\H5Pget_local_heap_size_hint` — Получить ожидаемый размер локальной кучи группы из plist_id.
- `document\hdf5\H5Pget_multi_type` — Получить настройку типа данных из fapl_id.
- `document\hdf5\H5Pget_relax_file_integrity_checks` — Получить флаги ослабленных проверок целостности файла из plist_id.
- `document\hdf5\H5Pget_shared_mesg_index` — Получить типы сообщений и минимальный размер для индекса общих сообщений заголовков index_num.
- `document\hdf5\H5Pget_shared_mesg_nindexes` — Получить число индексов общих сообщений заголовков объектов из plist_id.
- `document\hdf5\H5Pget_shared_mesg_phase_change` — Получить пороги выбора способа хранения индексов общих сообщений заголовков.
- `document\hdf5\H5Pget_sizes` — Получить размеры смещений и длин, используемых в файле HDF5.
- `document\hdf5\H5Pget_small_data_block_size` — Получить размер блока для небольших данных.
- `document\hdf5\H5Pget_sym_k` — Получить половину порядка B-дерева таблицы символов и половину размера её листового узла.
- `document\hdf5\H5Pget_userblock` — Получить размер пользовательского блока из параметров создания файла.
- `document\hdf5\H5Pset_btree_ratios` — Задать коэффициенты разделения B-дерева в параметрах передачи данных.
- `document\hdf5\H5Pset_core_write_tracking` — Настроить отслеживание записи для драйвера памяти H5FD_CORE.
- `document\hdf5\H5Pset_family_offset` — Задать смещение файла семейства в fapl_id для получения низкоуровневого файлового дескриптора.
- `document\hdf5\H5Pset_fclose_degree` — Задать режим закрытия файла degree в fapl_id.
- `document\hdf5\H5Pset_file_image` — Передать образ, используемый как начальное содержимое файла.
- `document\hdf5\H5Pset_file_image_callbacks`
- `document\hdf5\H5Pset_file_locking` — Задать флаги блокировки файлов вместо настроек по умолчанию.
- `document\hdf5\H5Pset_file_space`
- `document\hdf5\H5Pset_file_space_strategy` — Задать стратегию файлового пространства, сохранение сведений о свободных областях и порог их размера в plist_id.
- `document\hdf5\H5Pset_istore_k` — Задать параметр размера B-деревьев, индексирующих блочные наборы.
- `document\hdf5\H5Pset_libver_bounds`
- `document\hdf5\H5Pset_local_heap_size_hint`
- `document\hdf5\H5Pset_multi_type` — Задать свойство типа данных в fapl_id.
- `document\hdf5\H5Pset_relax_file_integrity_checks` — Ослабить проверки целостности, которые могут отклонять некоторые корректные файлы.
- `document\hdf5\H5Pset_shared_mesg_index` — Задать типы и минимальный размер сообщений в индексе общих сообщений заголовков объектов.
- `document\hdf5\H5Pset_shared_mesg_nindexes` — Задать число индексов общих сообщений заголовков объектов.
- `document\hdf5\H5Pset_shared_mesg_phase_change` — Задать пороги выбора способа хранения индексов общих сообщений заголовков.
- `document\hdf5\H5Pset_sizes` — Задать размеры смещений и длин, используемых для адресации объектов файла HDF5.
- `document\hdf5\H5Pset_small_data_block_size` — Резервировать блоки size байтов для непрерывного хранения данных небольших наборов.
- `document\hdf5\H5Pset_sym_k` — Задать параметры размеров узлов таблицы символов.
- `document\hdf5\H5Pset_userblock` — Задать размер пользовательского блока в параметрах создания файла.

### Преобразование и передача данных

- `document\hdf5\H5Pget_actual_selection_io_mode` — Получить виды ввода-вывода, фактически выполненные последней операцией с plist_id.
- `document\hdf5\H5Pget_append_flush` — Получить параметры сброса данных при добавлении элементов из dapl_id.
- `document\hdf5\H5Pget_data_transform` — Получить выражение преобразования данных, заданное через H5Pset_data_transform в plist_id.
- `document\hdf5\H5Pget_edc_check` — Проверить, включено ли обнаружение ошибок при чтении данных с параметрами plist.
- `document\hdf5\H5Pget_hyper_vector_size` — Получить число векторов ввода-вывода, накапливаемых в памяти перед чтением или записью.
- `document\hdf5\H5Pget_io_threads` — Получить признак разрешения потоков ввода-вывода из plist_id.
- `document\hdf5\H5Pget_modify_write_buf` — Получить разрешение изменять буфер записи из plist_id.
- `document\hdf5\H5Pget_no_selection_io_cause` — Определить, использовала ли предыдущая операция ввод-вывод по выбранной области или векторам.
- `document\hdf5\H5Pget_preserve`
- `document\hdf5\H5Pget_selection_io` — Получить режим ввода-вывода выбранной области из plist_id.
- `document\hdf5\H5Pget_type_conv_cb` — Получить пользовательский callback преобразования типов из dxpl_id.
- `document\hdf5\H5Pget_vlen_mem_manager` — Получить параметры менеджера памяти значений переменной длины.
- `document\hdf5\H5Pset_append_flush` — Настроить действия при сбросе добавленных данных для наборов с параметрами dapl_id.
- `document\hdf5\H5Pset_data_transform` — Задать преобразование данных при чтении и записи.
- `document\hdf5\H5Pset_edc_check` — Включить или отключить обнаружение ошибок при чтении с параметрами plist.
- `document\hdf5\H5Pset_hyper_vector_size` — Задать число векторов ввода-вывода, накапливаемых перед чтением или записью.
- `document\hdf5\H5Pset_io_threads` — Разрешить или запретить внутреннюю многопоточность для ускорения ввода-вывода.
- `document\hdf5\H5Pset_modify_write_buf` — Разрешить или запретить изменение буферов записи, переданных операциям с plist_id.
- `document\hdf5\H5Pset_preserve`
- `document\hdf5\H5Pset_selection_io` — Задать режим ввода-вывода выбранной области selection_io_mode в plist_id.
- `document\hdf5\H5Pset_type_conv_cb`
- `document\hdf5\H5Pset_vlen_mem_manager` — Задать менеджер памяти для выделения значений переменной длины в H5Dread и освобождения в H5Dvlen_reclaim.

### Параметры коннектора и поиска типов

- `document\hdf5\H5Padd_merge_committed_dtype_path` — Добавить путь к сохранённому типу в список рекомендуемых путей параметров копирования объекта plist_id.
- `document\hdf5\H5Pfree_merge_committed_dtype_paths` — Очистить рекомендуемые пути сохранённых типов в параметрах копирования объекта plist_id.
- `document\hdf5\H5Pget_mcdt_search_cb` — Получить callback поиска совместимых сохранённых типов и пользовательские данные из plist_id.
- `document\hdf5\H5Pget_vol_cap_flags`
- `document\hdf5\H5Pget_vol_id` — Получить идентификатор коннектора VOL из plist_id.
- `document\hdf5\H5Pget_vol_info` — Получить копию параметров коннектора VOL из plist_id.
- `document\hdf5\H5Pset_mcdt_search_cb` — Задать callback func, вызываемый перед поиском совместимого сохранённого типа в целевом файле.
- `document\hdf5\H5Pset_vol` — Выбрать коннектор VOL new_vol_id и необязательные параметры new_vol_info для plist_id.

### Классы, списки и остальные параметры

- `document\hdf5\H5Pclose` — Закрыть доступ к списку свойств.
- `document\hdf5\H5Pclose_class` — Удалить класс списков свойств.
- `document\hdf5\H5Pcopy` — Скопировать существующий список свойств.
- `document\hdf5\H5Pcopy_prop` — Скопировать свойство из одного списка или класса в другой.
- `document\hdf5\H5Pcreate` — Создать список свойств как экземпляр заданного класса.
- `document\hdf5\H5Pcreate_class` — Зарегистрировать новый класс списков свойств.
- `document\hdf5\H5Pdecode` — Декодировать список свойств из двоичного буфера и вернуть новый идентификатор списка.
- `document\hdf5\H5Pencode1`
- `document\hdf5\H5Pencode2` — Закодировать список plist_id в буфер buf с форматом файла, заданным fapl_id.
- `document\hdf5\H5Pequal` — Проверить равенство двух списков или классов свойств.
- `document\hdf5\H5Pexist` — Проверить наличие свойства в списке или классе.
- `document\hdf5\H5Pget` — Получить копию значения свойства списка.
- `document\hdf5\H5Pget_class` — Получить идентификатор класса списка свойств plist_id.
- `document\hdf5\H5Pget_class_name` — Получить имя класса списков свойств.
- `document\hdf5\H5Pget_class_parent` — Получить идентификатор родительского класса свойств.
- `document\hdf5\H5Pget_evict_on_close` — Получить настройку удаления объекта HDF5 из cache метаданных при закрытии.
- `document\hdf5\H5Pget_gc_references` — Получить настройку сборки неиспользуемых ссылок из списка свойств доступа к файлу.
- `document\hdf5\H5Pget_map_iterate_hints` — Задать подсказки для обхода отображения.
- `document\hdf5\H5Pget_mdc_config` — Получить текущие начальные настройки кеша метаданных из заданного списка свойств доступа к файлу.
- `document\hdf5\H5Pget_mdc_image_config` — Получить параметры образа cache метаданных из plist_id в config_ptr.
- `document\hdf5\H5Pget_mdc_log_options` — Получить параметры журналирования кеша метаданных.
- `document\hdf5\H5Pget_mpi_params` — Получить коммуникатор MPI и параметры info из fapl_id.
- `document\hdf5\H5Pget_nprops` — Получить число свойств в списке или классе.
- `document\hdf5\H5Pget_obj_track_times` — Проверить, записываются ли временные метки объекта.
- `document\hdf5\H5Pget_size` — Получить размер значения свойства в байтах.
- `document\hdf5\H5Pget_version`
- `document\hdf5\H5Pinsert1` — Создать свойство в списке свойств.
- `document\hdf5\H5Pinsert2`
- `document\hdf5\H5Pisa_class` — Проверить принадлежность списка plist_id классу pclass_id.
- `document\hdf5\H5Piterate` — Обойти свойства списка или класса id, выполняя заданную операцию для каждого свойства.
- `document\hdf5\H5Pregister1`
- `document\hdf5\H5Pregister2`
- `document\hdf5\H5Premove` — Удалить свойство из списка.
- `document\hdf5\H5Pset` — Задать новое значение свойства списка.
- `document\hdf5\H5Pset_dataset_io_hyperslab_selection` — Задать выбор прямоугольных областей для H5Dread или H5Dwrite при использовании H5S_PLIST вместо области данных файла.
- `document\hdf5\H5Pset_evict_on_close` — Настроить удаление из кеша метаданных закрытого объекта.
- `document\hdf5\H5Pset_gc_references` — Задать сборку неиспользуемых ссылок файла.
- `document\hdf5\H5Pset_map_iterate_hints` — Настроить предварительную загрузку ключей при обходе H5Miterate.
- `document\hdf5\H5Pset_mdc_config` — Задать начальную конфигурацию cache метаданных.
- `document\hdf5\H5Pset_mdc_image_config` — Задать параметры образа cache метаданных из config_ptr в plist_id.
- `document\hdf5\H5Pset_mdc_log_options` — Задать параметры журнала cache метаданных.
- `document\hdf5\H5Pset_mpi_params` — Задать коммуникатор MPI и параметры info в fapl_id.
- `document\hdf5\H5Pset_nbit` — Добавить фильтр N-Bit в параметры создания набора plist_id.
- `document\hdf5\H5Pset_obj_track_times` — Задать сохранение временных меток объекта в plist_id.
- `document\hdf5\H5Punregister` — Удалить свойство из класса списков свойств.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
