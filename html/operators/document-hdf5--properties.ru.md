# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L50922) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-properties"></a>
## Параметры доступа и хранения

Property list настраивает создание, доступ и передачу данных. Выбирают нужный класс списка, задают параметры и передают его соответствующей операции; chunk, фильтры и cache относятся к разным аспектам хранения.

### Последовательные таблицы записей

| Аргументы | Назначение и использование |
| --- | --- |
| `table_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `table_id`, `nrecords`, `data`, `pt_index`, `chunk_size`, `start`, `buff`, `bufflen` | Packet table, начальная запись и число записей для передачи. Буфер содержит записи, chunk_size и compression настраивают хранение при создании. |

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L73093) — Добавить пакеты в конец таблицы пакетов.
- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L73094) — Закрыть открытую таблицу пакетов.
- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L73095) — Создать таблицу пакетов фиксированной или переменной длины.
- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L73096)
- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L73097) — Сбросить индекс таблицы пакетов на первый пакет.
- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L73098) — Освободить память, выделенную при чтении пакетов переменной длины.
- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L73099) — Получить набор данных, на котором основана таблица пакетов.
- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L73100) — Получить текущий индекс записи в таблице пакетов.
- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L73101) — Прочитать пакеты из таблицы начиная с текущего индекса.
- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L73102) — Получить число пакетов в таблице.
- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L73103) — Получить тип данных, на котором основана таблица пакетов.
- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L73104) — Проверить, указывает ли идентификатор на таблицу пакетов.
- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L73105) — Определить, содержит ли таблица пакеты переменной или фиксированной длины.
- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L73106) — Открыть существующую таблицу пакетов dset_name в файле или группе loc_id.
- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L73107) — Прочитать указанное число пакетов из таблицы пакетов.
- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L73108) — Задать индекс таблицы пакетов.

### Выбор драйвера и параллельный доступ

| Аргументы | Назначение и использование |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI-коммуникатор/Info, режим I/O и настройки файлового драйвера. Get-варианты возвращают настройку через соответствующий результат, set-варианты получают её. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L73147) — Получить идентификатор низкоуровневого файлового драйвера из списка свойств plist_id.
- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L73148) — Получить строковое представление конфигурации файлового драйвера.
- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L73149) — Получить указатель на параметры низкоуровневого файлового драйвера из plist_id.
- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L73151) — Получить режим передачи данных из dxpl_id.
- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L73156)
- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L73164) — Получить свойства драйвера H5FD_CORE, заданные через H5Pset_fapl_core.
- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L73165) — Получить выравнивание памяти, размер блока файловой системы и размер буфера копирования драйвера H5FD_DIRECT.
- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L73166) — Получить список свойств доступа для драйвера семейства файлов.
- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L73167) — Получить свойства драйвера H5FD_HDFS.
- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L73168) — Получить свойства драйвера H5FD_IOC из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L73169) — Получить свойства драйвера H5FD_MIRROR.
- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L73170) — Получить сведения о коммуникаторе MPI IO.
- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L73171) — Получить параметры многофайлового доступа.
- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L73172) — Получить параметры драйвера onion в структуру H5FD_onion_fapl_info_t.
- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L73173) — Получить свойства драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L73174) — Получить параметры cache блоков ввода-вывода H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L73175) — Получить URL конечной точки драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L73176) — Получить токен сеанса или безопасности H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L73177) — Получить параметры драйвера splitter из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L73178) — Получить свойства драйвера H5FD_SUBFILING.
- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L73210) — Получить фактически использованный способ оптимизации блоков при запросе коллективного ввода-вывода.
- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L73211) — Получить фактический вид ввода-вывода для области, выбранной текущим процессом.
- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L73212) — Получить причины выбора неколлективного ввода-вывода.
- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L73278) — Выбрать файловый драйвер driver_id и необязательные параметры driver_info для plist_id.
- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L73279) — Выбрать файловый драйвер по имени driver_name и необязательной строке параметров driver_config.
- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L73280) — Выбрать файловый драйвер по значению driver_value и необязательной строке параметров driver_config.
- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L73282) — Задать режим передачи xfer_mode в dxpl_id.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L73283) — Выбрать совместный ввод-вывод связанных блоков или отдельную обработку нескольких блоков.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L73284) — Задать числовой порог использования совместного ввода-вывода связанных блоков.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L73285) — Задать порог коллективного ввода-вывода по доле процессов, совместно обращающихся к блочному набору.
- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L73286) — Задать режим opt_mode для операций ввода-вывода с dxpl_id.
- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L73291) — Задать fapl_id для доступа к файлу назначения внешней ссылки с параметрами lapl_id.
- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L73298) — Выбрать драйвер H5FD_CORE в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L73299) — Выбрать драйвер прямого ввода-вывода H5FD_DIRECT в fapl_id.
- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L73300) — Выбрать драйвер семейства файлов в fapl_id.
- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L73301) — Выбрать драйвер H5FD_HDFS в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L73302) — Выбрать драйвер H5FD_IOC в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L73303)
- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L73304) — Выбрать драйвер H5FD_MIRROR в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L73305) — Сохранить коммуникатор MPI comm и параметры info в fapl_id.
- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L73306) — Выбрать многофайловый драйвер в fapl_id.
- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L73307) — Задать структуру H5FD_onion_fapl_info_t для драйвера onion.
- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L73308) — Настроить список свойств доступа к файлу на использование драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L73309) — Настроить cache драйвера H5FD_ROS3 для уменьшения числа запросов к S3.
- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L73310) — Задать адрес конечной точки драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L73311) — Задать токен сеанса или безопасности драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L73312) — Выбрать драйвер H5FD_SEC2 в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L73313) — Настроить многофайловый драйвер на раздельное хранение данных и метаданных.
- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L73314) — Выбрать драйвер splitter в fapl_id.
- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L73315) — Выбрать драйвер stdio, использующий стандартный потоковый ввод-вывод.
- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L73316) — Выбрать драйвер H5FD_SUBFILING в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L73317) — Выбрать стандартный драйвер ввода-вывода HDF5 для Windows.

### Размещение, блоки и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Размеры chunk, фильтр и массив его параметров, уровень сжатия и режим заполнения/выделения. Значение fill передают с type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L73110) — Проверить доступность всех фильтров из списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L73122) — Проверить, задано ли значение заполнения в списке свойств создания набора plist.
- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L73128) — Получить момент выделения хранилища для данных набора.
- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L73136) — Получить размеры блоков набора с блочным размещением.
- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L73137) — Получить число слотов хеш-таблицы cache блоков, предел объёма в байтах и политику вытеснения.
- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L73138) — Получить настройку обработки граничных блоков из plist_id.
- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L73161) — Получить сведения о внешнем файле.
- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L73162) — Получить число внешних файлов набора.
- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L73186) — Получить момент записи значений заполнения в набор.
- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L73187) — Получить значение заполнения набора из plist_id.
- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L73188)
- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L73189) — Получить сведения о фильтре по его номеру в цепочке фильтров.
- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L73190)
- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L73191) — Получить сведения о фильтре filter_id.
- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L73196) — Получить способ размещения данных набора.
- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L73214) — Получить число фильтров в цепочке plist_id.
- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L73235) — Получить число отображений виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L73236) — Получить имя исходного набора для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L73237) — Получить имя исходного файла для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L73238) — Получить префикс путей исходных файлов виртуального набора.
- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L73239) — Получить допустимое число пропусков файлов или наборов в последовательности имён printf при определении размера неограниченного виртуального набора.
- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L73240) — Получить признак использования пространственного дерева из dcpl_id.
- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L73241) — Получить описание выбранной области исходного набора для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L73242) — Получить флаг представления виртуального набора из dapl_id.
- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L73243) — Получить описание выбранной области виртуального набора для отображения index в dcpl_id.
- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L73252) — Изменить фильтр в цепочке списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L73256) — Удалить фильтр из цепочки списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L73260) — Задать момент выделения хранилища для данных набора.
- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L73268) — Задать размеры блоков набора с блочным размещением.
- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L73269) — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для доступа к набору.
- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L73270) — Задать настройку граничных блоков в dcpl_id.
- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L73277) — Добавить сжатие deflate с уровнем level в параметры создания набора или группы plist_id.
- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L73296) — Добавить внешний файл в список внешних файлов.
- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L73325) — Задать момент записи значений заполнения в набор.
- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L73326) — Задать значение заполнения набора; value интерпретируется как type_id.
- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L73327)
- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L73328)
- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L73329) — Добавить фильтр контрольной суммы Fletcher32 в plist_id.
- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L73334) — Выбрать способ размещения данных набора.
- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L73356) — Добавить фильтр scale-offset к набору.
- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L73361) — Добавить фильтр перестановки байтов shuffle в plist_id.
- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L73366)
- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L73369) — Сопоставить элементы виртуального набора vspace_id элементам исходного набора src_space_id.
- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L73370) — Задать префикс путей исходных файлов виртуального набора.
- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L73371) — Задать предел gap_size пропущенных файлов или наборов с именами printf, после которого поиск источников виртуального набора прекращается.
- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L73372) — Задать использование пространственного дерева в dcpl_id.
- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L73373) — Задать представление виртуального набора флагом view в dapl_id.

### Cache и буферизация

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Ёмкость cache/буфера, число хеш-слотов и политика вытеснения; threshold/alignment задают выравнивание, tconv/bkg — рабочую память преобразования типов. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L73126) — Получить параметры выравнивания из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L73127) — Получить режим коллективного чтения метаданных из plist_id в is_collective.
- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L73133) — Получить параметры буферов, заданные через H5Pset_buffer.
- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L73134) — Получить пределы числа элементов и байтов cache блоков данных и его политику вытеснения.
- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L73142) — Получить режим коллективной записи метаданных в is_collective.
- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L73157) — Получить допустимое число открытых файлов в cache внешних ссылок.
- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L73184) — Получить размер страницы файлового пространства в fsp_size.
- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L73206) — Получить текущий размер блока метаданных.
- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L73207) — Получить число попыток чтения метаданных из plist_id.
- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L73220) — Получить предельный размер буфера страниц и минимальные доли для метаданных и исходных данных.
- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L73227) — Получить максимальный размер буфера выборочного ввода-вывода данных.
- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L73258) — Задать выравнивание файловых объектов размером от threshold байтов по адресам, кратным alignment.
- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L73259) — Задать режим коллективного чтения метаданных в plist_id.
- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L73265) — Задать буфер преобразования типов и вспомогательный буфер.
- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L73266) — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для наборов файла.
- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L73271) — Выбрать коллективную запись метаданных значением 1 или независимую значением 0.
- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L73292) — Задать число файлов, удерживаемых открытыми в cache внешних ссылок.
- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L73323) — Задать размер страницы файлового пространства fsp_size для размещения и буферизации страниц.
- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L73344) — Задать минимальный размер выделяемого блока метаданных при использовании их объединения драйвером VFL.
- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L73345) — Задать число попыток чтения метаданных с контрольными суммами для файла в режиме SWMR.
- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L73353) — Задать максимальный размер буфера страниц buf_size в байтах.
- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L73362) — Задать максимальный размер буфера выборочного ввода-вывода данных в байтах.

### Создание объектов и разрешение имён

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Порядок создания, переход между компактным/плотным хранением, кодировка имён и правила разрешения ссылок/копирования. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L73130) — Получить настройки отслеживания и индексирования порядка создания атрибутов.
- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73131) — Получить пороговые значения выбора способа хранения атрибутов.
- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L73135) — Получить кодировку имён ссылок или атрибутов, создаваемых с plist_id.
- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L73143) — Получить параметры plist_id, применяемые при копировании объекта.
- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L73145) — Проверить, разрешено ли создавать недостающие промежуточные группы на пути нового или перемещаемого объекта.
- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L73150) — Получить настройку отсутствия атрибутов набора из dcpl_id.
- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L73153) — Получить префикс пути поиска внешних файлов набора с внешним хранилищем.
- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L73154) — Получить флаги доступа для открытия файла назначения внешней ссылки.
- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L73155) — Получить пользовательский callback обхода внешних ссылок.
- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L73158) — Получить префикс путей внешних ссылок.
- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L73159) — Получить ожидаемое число ссылок в группе и среднюю длину их имён из plist_id.
- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L73198) — Проверить, отслеживается и индексируется ли порядок создания ссылок группы.
- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73199) — Получить пороги перехода между компактным и плотным хранением ссылок группы.
- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L73215) — Получить предел переходов по мягким и пользовательским ссылкам, после которого обход прекращается как циклический.
- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L73219) — Получить пользовательский callback сброса объекта из fapl_id.
- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L73262) — Задать отслеживание и индексирование порядка создания атрибутов.
- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73263) — Задать пороги выбора способа хранения атрибутов.
- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L73267) — Задать кодировку имён ссылок и атрибутов, создаваемых с plist_id.
- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L73272) — Задать параметры копирования объекта в plist_id.
- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L73274)
- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L73281) — Задать настройку отсутствия атрибутов набора в dcpl_id.
- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L73288) — Задать префикс поиска файлов данных набора с внешним хранилищем.
- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L73289) — Задать флаги доступа при открытии файла назначения внешней ссылки.
- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L73290) — Задать пользовательский callback обхода внешних ссылок в lapl_id.
- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L73293) — Задать префикс путей внешних ссылок.
- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L73294) — Задать ожидаемое число ссылок группы и среднюю длину их имён в plist_id.
- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L73336) — Задать отслеживание и индексирование порядка создания ссылок группы.
- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73337) — Задать пороги перехода между компактным и плотным хранением ссылок группы.
- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L73350) — Задать предел переходов по мягким и пользовательским ссылкам до прекращения обхода как циклического.
- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L73352) — Задать callback, вызываемый при сбросе объекта в файл.

### Параметры файла и его служебных структур

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Стратегия свободного места, размеры страниц/адресов и границы версий формата; флаги file locking задают поведение блокировок файла. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L73132) — Получить коэффициенты разделения B-дерева из списка свойств передачи данных.
- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L73144) — Получить параметры отслеживания записи драйвером core VFD.
- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L73163) — Получить смещение offset из fapl_id для низкоуровневого доступа к выбранному файлу семейства.
- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L73179) — Получить режим закрытия файла degree из fapl_id.
- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L73180) — Получить копию образа, назначенного драйверу как начальное содержимое файла.
- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L73181) — Получить callback для работы с образами файлов, открытых с fapl_id.
- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L73182) — Получить параметры блокировки файлов из fapl_id.
- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L73183)
- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L73185) — Получить стратегию управления файловым пространством, сохранение сведений о свободных областях и пороговый размер.
- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L73195) — Получить половину порядка B-дерева индексированного хранилища.
- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L73197) — Получить нижнюю и верхнюю границы версий, определяющие допустимые форматы создаваемых объектов.
- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L73200) — Получить ожидаемый размер локальной кучи группы из plist_id.
- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L73213) — Получить настройку типа данных из fapl_id.
- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L73222) — Получить флаги ослабленных проверок целостности файла из plist_id.
- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L73224) — Получить типы сообщений и минимальный размер для индекса общих сообщений заголовков index_num.
- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L73225) — Получить число индексов общих сообщений заголовков объектов из plist_id.
- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73226) — Получить пороги выбора способа хранения индексов общих сообщений заголовков.
- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L73229) — Получить размеры смещений и длин, используемых в файле HDF5.
- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L73230) — Получить размер блока для небольших данных.
- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L73231) — Получить половину порядка B-дерева таблицы символов и половину размера её листового узла.
- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L73233) — Получить размер пользовательского блока из параметров создания файла.
- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L73264) — Задать коэффициенты разделения B-дерева в параметрах передачи данных.
- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L73273) — Настроить отслеживание записи для драйвера памяти H5FD_CORE.
- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L73297) — Задать смещение файла семейства в fapl_id для получения низкоуровневого файлового дескриптора.
- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L73318) — Задать режим закрытия файла degree в fapl_id.
- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L73319) — Передать образ, используемый как начальное содержимое файла.
- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L73320)
- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L73321) — Задать флаги блокировки файлов вместо настроек по умолчанию.
- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L73322)
- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L73324) — Задать стратегию файлового пространства, сохранение сведений о свободных областях и порог их размера в plist_id.
- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L73333) — Задать параметр размера B-деревьев, индексирующих блочные наборы.
- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L73335)
- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L73338)
- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L73348) — Задать свойство типа данных в fapl_id.
- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L73355) — Ослабить проверки целостности, которые могут отклонять некоторые корректные файлы.
- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L73358) — Задать типы и минимальный размер сообщений в индексе общих сообщений заголовков объектов.
- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L73359) — Задать число индексов общих сообщений заголовков объектов.
- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L73360) — Задать пороги выбора способа хранения индексов общих сообщений заголовков.
- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L73363) — Задать размеры смещений и длин, используемых для адресации объектов файла HDF5.
- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L73364) — Резервировать блоки size байтов для непрерывного хранения данных небольших наборов.
- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L73365) — Задать параметры размеров узлов таблицы символов.
- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L73368) — Задать размер пользовательского блока в параметрах создания файла.

### Преобразование и передача данных

| Аргументы | Назначение и использование |
| --- | --- |
| `dims` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | Выражение преобразования данных, граница вызова append-callback и аллокаторы variable-length данных с их состоянием; selection_io_mode выбирает способ I/O выборки. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L73125) — Получить виды ввода-вывода, фактически выполненные последней операцией с plist_id.
- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L73129) — Получить параметры сброса данных при добавлении элементов из dapl_id.
- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L73146) — Получить выражение преобразования данных, заданное через H5Pset_data_transform в plist_id.
- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L73152) — Проверить, включено ли обнаружение ошибок при чтении данных с параметрами plist.
- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L73193) — Получить число векторов ввода-вывода, накапливаемых в памяти перед чтением или записью.
- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L73194) — Получить признак разрешения потоков ввода-вывода из plist_id.
- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L73208) — Получить разрешение изменять буфер записи из plist_id.
- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L73216) — Определить, использовала ли предыдущая операция ввод-вывод по выбранной области или векторам.
- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L73221)
- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L73223) — Получить режим ввода-вывода выбранной области из plist_id.
- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L73232) — Получить пользовательский callback преобразования типов из dxpl_id.
- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L73244) — Получить параметры менеджера памяти значений переменной длины.
- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L73261) — Настроить действия при сбросе добавленных данных для наборов с параметрами dapl_id.
- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L73275) — Задать преобразование данных при чтении и записи.
- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L73287) — Включить или отключить обнаружение ошибок при чтении с параметрами plist.
- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L73331) — Задать число векторов ввода-вывода, накапливаемых перед чтением или записью.
- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L73332) — Разрешить или запретить внутреннюю многопоточность для ускорения ввода-вывода.
- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L73346) — Разрешить или запретить изменение буферов записи, переданных операциям с plist_id.
- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L73354)
- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L73357) — Задать режим ввода-вывода выбранной области selection_io_mode в plist_id.
- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L73367)
- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L73374) — Задать менеджер памяти для выделения значений переменной длины в H5Dread и освобождения в H5Dvlen_reclaim.

### Параметры коннектора и поиска типов

| Аргументы | Назначение и использование |
| --- | --- |
| `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | VOL-коннектор и его настройки; path задаёт путь поиска уже именованного типа, cap_flags получает доступные возможности. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L73109) — Добавить путь к сохранённому типу в список рекомендуемых путей параметров копирования объекта plist_id.
- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L73123) — Очистить рекомендуемые пути сохранённых типов в параметрах копирования объекта plist_id.
- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L73202) — Получить callback поиска совместимых сохранённых типов и пользовательские данные из plist_id.
- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L73245)
- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L73246) — Получить идентификатор коннектора VOL из plist_id.
- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L73247) — Получить копию параметров коннектора VOL из plist_id.
- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L73340) — Задать callback func, вызываемый перед поиском совместимого сохранённого типа в целевом файле.
- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L73375) — Выбрать коннектор VOL new_vol_id и необязательные параметры new_vol_info для plist_id.

### Классы, списки и остальные параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | Класс property list, имя/размер/значение свойства и callbacks его жизненного цикла. Default value используется при создании свойства. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L73111) — Закрыть доступ к списку свойств.
- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L73112) — Удалить класс списков свойств.
- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L73113) — Скопировать существующий список свойств.
- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L73114) — Скопировать свойство из одного списка или класса в другой.
- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L73115) — Создать список свойств как экземпляр заданного класса.
- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L73116) — Зарегистрировать новый класс списков свойств.
- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L73117) — Декодировать список свойств из двоичного буфера и вернуть новый идентификатор списка.
- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L73118)
- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L73119) — Закодировать список plist_id в буфер buf с форматом файла, заданным fapl_id.
- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L73120) — Проверить равенство двух списков или классов свойств.
- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L73121) — Проверить наличие свойства в списке или классе.
- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L73124) — Получить копию значения свойства списка.
- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L73139) — Получить идентификатор класса списка свойств plist_id.
- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L73140) — Получить имя класса списков свойств.
- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L73141) — Получить идентификатор родительского класса свойств.
- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L73160) — Получить настройку удаления объекта HDF5 из cache метаданных при закрытии.
- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L73192) — Получить настройку сборки неиспользуемых ссылок из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L73201) — Задать подсказки для обхода отображения.
- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L73203) — Получить текущие начальные настройки кеша метаданных из заданного списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L73204) — Получить параметры образа cache метаданных из plist_id в config_ptr.
- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L73205) — Получить параметры журналирования кеша метаданных.
- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L73209) — Получить коммуникатор MPI и параметры info из fapl_id.
- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L73217) — Получить число свойств в списке или классе.
- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L73218) — Проверить, записываются ли временные метки объекта.
- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L73228) — Получить размер значения свойства в байтах.
- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L73234)
- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L73248) — Создать свойство в списке свойств.
- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L73249)
- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L73250) — Проверить принадлежность списка plist_id классу pclass_id.
- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L73251) — Обойти свойства списка или класса id, выполняя заданную операцию для каждого свойства.
- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L73253)
- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L73254)
- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L73255) — Удалить свойство из списка.
- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L73257) — Задать новое значение свойства списка.
- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L73276) — Задать выбор прямоугольных областей для H5Dread или H5Dwrite при использовании H5S_PLIST вместо области данных файла.
- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L73295) — Настроить удаление из кеша метаданных закрытого объекта.
- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L73330) — Задать сборку неиспользуемых ссылок файла.
- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L73339) — Настроить предварительную загрузку ключей при обходе H5Miterate.
- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L73341) — Задать начальную конфигурацию cache метаданных.
- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L73342) — Задать параметры образа cache метаданных из config_ptr в plist_id.
- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L73343) — Задать параметры журнала cache метаданных.
- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L73347) — Задать коммуникатор MPI и параметры info в fapl_id.
- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L73349) — Добавить фильтр N-Bit в параметры создания набора plist_id.
- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L73351) — Задать сохранение временных меток объекта в plist_id.
- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L73376) — Удалить свойство из класса списков свойств.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
