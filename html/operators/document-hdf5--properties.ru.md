# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L45841) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L54125) — Добавить пакеты в конец таблицы пакетов.
- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L56461) — Закрыть открытую таблицу пакетов.
- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L52009) — Создать таблицу пакетов фиксированной или переменной длины.
- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L51447)
- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L56466) — Сбросить индекс таблицы пакетов на первый пакет.
- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L54113) — Освободить память, выделенную при чтении пакетов переменной длины.
- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L56471) — Получить набор данных, на котором основана таблица пакетов.
- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L50910) — Получить текущий индекс записи в таблице пакетов.
- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L54130) — Прочитать пакеты из таблицы начиная с текущего индекса.
- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L50899) — Получить число пакетов в таблице.
- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L56476) — Получить тип данных, на котором основана таблица пакетов.
- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L56481) — Проверить, указывает ли идентификатор на таблицу пакетов.
- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L56486) — Определить, содержит ли таблица пакеты переменной или фиксированной длины.
- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L50301) — Открыть существующую таблицу пакетов dset_name в файле или группе loc_id.
- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L54474) — Прочитать указанное число пакетов из таблицы пакетов.
- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L54406) — Задать индекс таблицы пакетов.

### Выбор драйвера и параллельный доступ

| Аргументы | Назначение и использование |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI-коммуникатор/Info, режим I/O и настройки файлового драйвера. Get-варианты возвращают настройку через соответствующий результат, set-варианты получают её. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L56219) — Получить идентификатор низкоуровневого файлового драйвера из списка свойств plist_id.
- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L53245) — Получить строковое представление конфигурации файлового драйвера.
- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L56224) — Получить указатель на параметры низкоуровневого файлового драйвера из plist_id.
- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L49868) — Получить режим передачи данных из dxpl_id.
- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L56000)
- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L52558) — Получить свойства драйвера H5FD_CORE, заданные через H5Pset_fapl_core.
- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L51672) — Получить выравнивание памяти, размер блока файловой системы и размер буфера копирования драйвера H5FD_DIRECT.
- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L53068) — Получить список свойств доступа для драйвера семейства файлов.
- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L50052) — Получить свойства драйвера H5FD_HDFS.
- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L49961) — Получить свойства драйвера H5FD_IOC из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L50057) — Получить свойства драйвера H5FD_MIRROR.
- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L55834) — Получить сведения о коммуникаторе MPI IO.
- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L51122) — Получить параметры многофайлового доступа.
- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L50062) — Получить параметры драйвера onion в структуру H5FD_onion_fapl_info_t.
- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L50067) — Получить свойства драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L51659) — Получить параметры cache блоков ввода-вывода H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L54089) — Получить URL конечной точки драйвера H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L54101) — Получить токен сеанса или безопасности H5FD_ROS3 из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L49977) — Получить параметры драйвера splitter из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L49966) — Получить свойства драйвера H5FD_SUBFILING.
- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L50484) — Получить фактически использованный способ оптимизации блоков при запросе коллективного ввода-вывода.
- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L50495) — Получить фактический вид ввода-вывода для области, выбранной текущим процессом.
- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L52881) — Получить причины выбора неколлективного ввода-вывода.
- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L53787) — Выбрать файловый драйвер driver_id и необязательные параметры driver_info для plist_id.
- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L52821) — Выбрать файловый драйвер по имени driver_name и необязательной строке параметров driver_config.
- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L48777) — Выбрать файловый драйвер по значению driver_value и необязательной строке параметров driver_config.
- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L49080) — Задать режим передачи xfer_mode в dxpl_id.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L49064) — Выбрать совместный ввод-вывод связанных блоков или отдельную обработку нескольких блоков.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L54537) — Задать числовой порог использования совместного ввода-вывода связанных блоков.
- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L54548) — Задать порог коллективного ввода-вывода по доле процессов, совместно обращающихся к блочному набору.
- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L49069) — Задать режим opt_mode для операций ввода-вывода с dxpl_id.
- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L56011) — Задать fapl_id для доступа к файлу назначения внешней ссылки с параметрами lapl_id.
- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L54050) — Выбрать драйвер H5FD_CORE в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L54247) — Выбрать драйвер прямого ввода-вывода H5FD_DIRECT в fapl_id.
- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54460) — Выбрать драйвер семейства файлов в fapl_id.
- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L50026) — Выбрать драйвер H5FD_HDFS в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L50148) — Выбрать драйвер H5FD_IOC в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L53469)
- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L50031) — Выбрать драйвер H5FD_MIRROR в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L55844) — Сохранить коммуникатор MPI comm и параметры info в fapl_id.
- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L52333) — Выбрать многофайловый драйвер в fapl_id.
- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L50036) — Задать структуру H5FD_onion_fapl_info_t для драйвера onion.
- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L50041) — Настроить список свойств доступа к файлу на использование драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L54202) — Настроить cache драйвера H5FD_ROS3 для уменьшения числа запросов к S3.
- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L50004) — Задать адрес конечной точки драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L50126) — Задать токен сеанса или безопасности драйвера H5FD_ROS3.
- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L55812) — Выбрать драйвер H5FD_SEC2 в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L52024) — Настроить многофайловый драйвер на раздельное хранение данных и метаданных.
- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L49982) — Выбрать драйвер splitter в fapl_id.
- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L55817) — Выбрать драйвер stdio, использующий стандартный потоковый ввод-вывод.
- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L50153) — Выбрать драйвер H5FD_SUBFILING в параметрах доступа к файлу.
- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L55822) — Выбрать стандартный драйвер ввода-вывода HDF5 для Windows.

### Размещение, блоки и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Размеры chunk, фильтр и массив его параметров, уровень сжатия и режим заполнения/выделения. Значение fill передают с type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L56189) — Проверить доступность всех фильтров из списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L50473) — Проверить, задано ли значение заполнения в списке свойств создания набора plist.
- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L50517) — Получить момент выделения хранилища для данных набора.
- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L48725) — Получить размеры блоков набора с блочным размещением.
- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L51646) — Получить число слотов хеш-таблицы cache блоков, предел объёма в байтах и политику вытеснения.
- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L50778) — Получить настройку обработки граничных блоков из plist_id.
- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L54901) — Получить сведения о внешнем файле.
- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L56234) — Получить число внешних файлов набора.
- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L50647) — Получить момент записи значений заполнения в набор.
- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L53811) — Получить значение заполнения набора из plist_id.
- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L54853)
- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L54871) — Получить сведения о фильтре по его номеру в цепочке фильтров.
- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L48794)
- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L48812) — Получить сведения о фильтре filter_id.
- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L56239) — Получить способ размещения данных набора.
- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L56244) — Получить число фильтров в цепочке plist_id.
- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L49769) — Получить число отображений виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L54158) — Получить имя исходного набора для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L54163) — Получить имя исходного файла для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L53209) — Получить префикс путей исходных файлов виртуального набора.
- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L49731) — Получить допустимое число пропусков файлов или наборов в последовательности имён printf при определении размера неограниченного виртуального набора.
- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L49791) — Получить признак использования пространственного дерева из dcpl_id.
- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L53933) — Получить описание выбранной области исходного набора для отображения index виртуального набора dcpl_id.
- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L49758) — Получить флаг представления виртуального набора из dapl_id.
- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L53938) — Получить описание выбранной области виртуального набора для отображения index в dcpl_id.
- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L48842) — Изменить фильтр в цепочке списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L48712) — Удалить фильтр из цепочки списка свойств создания набора или группы plist_id.
- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L49151) — Задать момент выделения хранилища для данных набора.
- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L48737) — Задать размеры блоков набора с блочным размещением.
- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L54216) — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для доступа к набору.
- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L54696) — Задать настройку граничных блоков в dcpl_id.
- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L54674) — Добавить сжатие deflate с уровнем level в параметры создания набора или группы plist_id.
- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L52317) — Добавить внешний файл в список внешних файлов.
- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L49184) — Задать момент записи значений заполнения в набор.
- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L53816) — Задать значение заполнения набора; value интерпретируется как type_id.
- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L48847)
- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L48928)
- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L56254) — Добавить фильтр контрольной суммы Fletcher32 в plist_id.
- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L49195) — Выбрать способ размещения данных набора.
- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L49321) — Добавить фильтр scale-offset к набору.
- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L56264) — Добавить фильтр перестановки байтов shuffle в plist_id.
- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L54981)
- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L53595) — Сопоставить элементы виртуального набора vspace_id элементам исходного набора src_space_id.
- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L49747) — Задать префикс путей исходных файлов виртуального набора.
- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54302) — Задать предел gap_size пропущенных файлов или наборов с именами printf, после которого поиск источников виртуального набора прекращается.
- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L48542) — Задать использование пространственного дерева в dcpl_id.
- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L49053) — Задать представление виртуального набора флагом view в dapl_id.

### Cache и буферизация

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Ёмкость cache/буфера, число хеш-слотов и политика вытеснения; threshold/alignment задают выравнивание, tconv/bkg — рабочую память преобразования типов. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L52582) — Получить параметры выравнивания из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L50702) — Получить режим коллективного чтения метаданных из plist_id в is_collective.
- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L52975) — Получить параметры буферов, заданные через H5Pset_buffer.
- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L52473) — Получить пределы числа элементов и байтов cache блоков данных и его политику вытеснения.
- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L50707) — Получить режим коллективной записи метаданных в is_collective.
- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L50614) — Получить допустимое число открытых файлов в cache внешних ссылок.
- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L50669) — Получить размер страницы файлового пространства в fsp_size.
- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L50105) — Получить текущий размер блока метаданных.
- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L50528) — Получить число попыток чтения метаданных из plist_id.
- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L51797) — Получить предельный размер буфера страниц и минимальные доли для метаданных и исходных данных.
- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L50110) — Получить максимальный размер буфера выборочного ввода-вывода данных.
- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L54487) — Задать выравнивание файловых объектов размером от threshold байтов по адресам, кратным alignment.
- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L48608) — Задать режим коллективного чтения метаданных в plist_id.
- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L54144) — Задать буфер преобразования типов и вспомогательный буфер.
- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L48827) — Задать пределы числа элементов и байтов cache блоков и политику вытеснения для наборов файла.
- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L48613) — Выбрать коллективную запись метаданных значением 1 или независимую значением 0.
- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L54652) — Задать число файлов, удерживаемых открытыми в cache внешних ссылок.
- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54384) — Задать размер страницы файлового пространства fsp_size для размещения и буферизации страниц.
- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54324) — Задать минимальный размер выделяемого блока метаданных при использовании их объединения драйвером VFL.
- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L54603) — Задать число попыток чтения метаданных с контрольными суммами для файла в режиме SWMR.
- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L54290) — Задать максимальный размер буфера страниц buf_size в байтах.
- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L53960) — Задать максимальный размер буфера выборочного ввода-вывода данных в байтах.

### Создание объектов и разрешение имён

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Порядок создания, переход между компактным/плотным хранением, кодировка имён и правила разрешения ссылок/копирования. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L50598) — Получить настройки отслеживания и индексирования порядка создания атрибутов.
- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52905) — Получить пороговые значения выбора способа хранения атрибутов.
- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L50625) — Получить кодировку имён ссылок или атрибутов, создаваемых с plist_id.
- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L50576) — Получить параметры plist_id, применяемые при копировании объекта.
- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L50587) — Проверить, разрешено ли создавать недостающие промежуточные группы на пути нового или перемещаемого объекта.
- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L49780) — Получить настройку отсутствия атрибутов набора из dcpl_id.
- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L53204) — Получить префикс пути поиска внешних файлов набора с внешним хранилищем.
- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L50279) — Получить флаги доступа для открытия файла назначения внешней ссылки.
- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L52654) — Получить пользовательский callback обхода внешних ссылок.
- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L53334) — Получить префикс путей внешних ссылок.
- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L52833) — Получить ожидаемое число ссылок в группе и среднюю длину их имён из plist_id.
- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L50603) — Проверить, отслеживается и индексируется ли порядок создания ссылок группы.
- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52910) — Получить пороги перехода между компактным и плотным хранением ссылок группы.
- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L50756) — Получить предел переходов по мягким и пользовательским ссылкам, после которого обход прекращается как циклический.
- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L52857) — Получить пользовательский callback сброса объекта из fapl_id.
- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54636) — Задать отслеживание и индексирование порядка создания атрибутов.
- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54952) — Задать пороги выбора способа хранения атрибутов.
- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L49173) — Задать кодировку имён ссылок и атрибутов, создаваемых с plist_id.
- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L54614) — Задать параметры копирования объекта в plist_id.
- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L54625)
- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L48531) — Задать настройку отсутствия атрибутов набора в dcpl_id.
- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L49742) — Задать префикс поиска файлов данных набора с внешним хранилищем.
- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L54581) — Задать флаги доступа при открытии файла назначения внешней ссылки.
- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L48916) — Задать пользовательский callback обхода внешних ссылок в lapl_id.
- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L50800) — Задать префикс путей внешних ссылок.
- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L54928) — Задать ожидаемое число ссылок группы и среднюю длину их имён в plist_id.
- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54641) — Задать отслеживание и индексирование порядка создания ссылок группы.
- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54957) — Задать пороги перехода между компактным и плотным хранением ссылок группы.
- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L53971) — Задать предел переходов по мягким и пользовательским ссылкам до прекращения обхода как циклического.
- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L48945) — Задать callback, вызываемый при сбросе объекта в файл.

### Параметры файла и его служебных структур

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Стратегия свободного места, размеры страниц/адресов и границы версий формата; флаги file locking задают поведение блокировок файла. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51810) — Получить коэффициенты разделения B-дерева из списка свойств передачи данных.
- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L52570) — Получить параметры отслеживания записи драйвером core VFD.
- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L50089) — Получить смещение offset из fapl_id для низкоуровневого доступа к выбранному файлу семейства.
- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L49993) — Получить режим закрытия файла degree из fapl_id.
- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L52546) — Получить копию образа, назначенного драйверу как начальное содержимое файла.
- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L49945) — Получить callback для работы с образами файлов, открытых с fapl_id.
- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L52594) — Получить параметры блокировки файлов из fapl_id.
- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L52963)
- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L51823) — Получить стратегию управления файловым пространством, сохранение сведений о свободных областях и пороговый размер.
- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L50680) — Получить половину порядка B-дерева индексированного хранилища.
- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L52893) — Получить нижнюю и верхнюю границы версий, определяющие допустимые форматы создаваемых объектов.
- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L50833) — Получить ожидаемый размер локальной кучи группы из plist_id.
- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L50137) — Получить настройку типа данных из fapl_id.
- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L50658) — Получить флаги ослабленных проверок целостности файла из plist_id.
- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L54821) — Получить типы сообщений и минимальный размер для индекса общих сообщений заголовков index_num.
- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L50745) — Получить число индексов общих сообщений заголовков объектов из plist_id.
- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L52922) — Получить пороги выбора способа хранения индексов общих сообщений заголовков.
- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L52951) — Получить размеры смещений и длин, используемых в файле HDF5.
- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L50115) — Получить размер блока для небольших данных.
- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L52869) — Получить половину порядка B-дерева таблицы символов и половину размера её листового узла.
- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L50822) — Получить размер пользовательского блока из параметров создания файла.
- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L48700) — Задать коэффициенты разделения B-дерева в параметрах передачи данных.
- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L48686) — Настроить отслеживание записи для драйвера памяти H5FD_CORE.
- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54313) — Задать смещение файла семейства в fapl_id для получения низкоуровневого файлового дескриптора.
- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L49091) — Задать режим закрытия файла degree в fapl_id.
- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L53233) — Передать образ, используемый как начальное содержимое файла.
- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L49950)
- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L48659) — Задать флаги блокировки файлов вместо настроек по умолчанию.
- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L49675)
- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L49308) — Задать стратегию файлового пространства, сохранение сведений о свободных областях и порог их размера в plist_id.
- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L54663) — Задать параметр размера B-деревьев, индексирующих блочные наборы.
- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L49623)
- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L53993)
- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L49102) — Задать свойство типа данных в fapl_id.
- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L54373) — Ослабить проверки целостности, которые могут отклонять некоторые корректные файлы.
- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L54995) — Задать типы и минимальный размер сообщений в индексе общих сообщений заголовков объектов.
- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L54685) — Задать число индексов общих сообщений заголовков объектов.
- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L54969) — Задать пороги выбора способа хранения индексов общих сообщений заголовков.
- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L54188) — Задать размеры смещений и длин, используемых для адресации объектов файла HDF5.
- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54329) — Резервировать блоки size байтов для непрерывного хранения данных небольших наборов.
- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L54940) — Задать параметры размеров узлов таблицы символов.
- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L54395) — Задать размер пользовательского блока в параметрах создания файла.

### Преобразование и передача данных

| Аргументы | Назначение и использование |
| --- | --- |
| `dims` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | Выражение преобразования данных, граница вызова append-callback и аллокаторы variable-length данных с их состоянием; selection_io_mode выбирает способ I/O выборки. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L50506) — Получить виды ввода-вывода, фактически выполненные последней операцией с plist_id.
- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L54737) — Получить параметры сброса данных при добавлении элементов из dapl_id.
- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L53322) — Получить выражение преобразования данных, заданное через H5Pset_data_transform в plist_id.
- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L56229) — Проверить, включено ли обнаружение ошибок при чтении данных с параметрами plist.
- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L50100) — Получить число векторов ввода-вывода, накапливаемых в памяти перед чтением или записью.
- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L50691) — Получить признак разрешения потоков ввода-вывода из plist_id.
- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L50718) — Получить разрешение изменять буфер записи из plist_id.
- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L50767) — Определить, использовала ли предыдущая операция ввод-вывод по выбранной области или векторам.
- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L56249)
- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L50811) — Получить режим ввода-вывода выбранной области из plist_id.
- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L52510) — Получить пользовательский callback преобразования типов из dxpl_id.
- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L52431) — Получить параметры менеджера памяти значений переменной длины.
- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L54752) — Настроить действия при сбросе добавленных данных для наборов с параметрами dapl_id.
- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L50636) — Задать преобразование данных при чтении и записи.
- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L49162) — Включить или отключить обнаружение ошибок при чтении с параметрами plist.
- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L53982) — Задать число векторов ввода-вывода, накапливаемых перед чтением или записью.
- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L48597) — Разрешить или запретить внутреннюю многопоточность для ускорения ввода-вывода.
- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L48624) — Разрешить или запретить изменение буферов записи, переданных операциям с plist_id.
- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L48635)
- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L49206) — Задать режим ввода-вывода выбранной области selection_io_mode в plist_id.
- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L48875)
- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L48862) — Задать менеджер памяти для выделения значений переменной длины в H5Dread и освобождения в H5Dvlen_reclaim.

### Параметры коннектора и поиска типов

| Аргументы | Назначение и использование |
| --- | --- |
| `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | VOL-коннектор и его настройки; path задаёт путь поиска уже именованного типа, cap_flags получает доступные возможности. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L50789) — Добавить путь к сохранённому типу в список рекомендуемых путей параметров копирования объекта plist_id.
- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L56209) — Очистить рекомендуемые пути сохранённых типов в параметрах копирования объекта plist_id.
- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L52845) — Получить callback поиска совместимых сохранённых типов и пользовательские данные из plist_id.
- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L50539)
- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L56286) — Получить идентификатор коннектора VOL из plist_id.
- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L50855) — Получить копию параметров коннектора VOL из plist_id.
- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L48933) — Задать callback func, вызываемый перед поиском совместимого сохранённого типа в целевом файле.
- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L53799) — Выбрать коннектор VOL new_vol_id и необязательные параметры new_vol_info для plist_id.

### Классы, списки и остальные параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | Класс property list, имя/размер/значение свойства и callbacks его жизненного цикла. Default value используется при создании свойства. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L56194) — Закрыть доступ к списку свойств.
- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L56199) — Удалить класс списков свойств.
- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L56204) — Скопировать существующий список свойств.
- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L53751) — Скопировать свойство из одного списка или класса в другой.
- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L55625) — Создать список свойств как экземпляр заданного класса.
- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L51465) — Зарегистрировать новый класс списков свойств.
- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L55232) — Декодировать список свойств из двоичного буфера и вернуть новый идентификатор списка.
- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L52809)
- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L52228) — Закодировать список plist_id в буфер buf с форматом файла, заданным fapl_id.
- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L55990) — Проверить равенство двух списков или классов свойств.
- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L50729) — Проверить наличие свойства в списке или классе.
- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L52934) — Получить копию значения свойства списка.
- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L56214) — Получить идентификатор класса списка свойств plist_id.
- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L56174) — Получить имя класса списков свойств.
- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L56179) — Получить идентификатор родительского класса свойств.
- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L50015) — Получить настройку удаления объекта HDF5 из cache метаданных при закрытии.
- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L50078) — Получить настройку сборки неиспользуемых ссылок из списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L52780) — Задать подсказки для обхода отображения.
- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50550) — Получить текущие начальные настройки кеша метаданных из заданного списка свойств доступа к файлу.
- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L50555) — Получить параметры образа cache метаданных из plist_id в config_ptr.
- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L52459) — Получить параметры журналирования кеша метаданных.
- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L55839) — Получить коммуникатор MPI и параметры info из fapl_id.
- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L50268) — Получить число свойств в списке или классе.
- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L50844) — Проверить, записываются ли временные метки объекта.
- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L52642) — Получить размер значения свойства в байтах.
- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L52445)
- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L53353) — Создать свойство в списке свойств.
- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L53428)
- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L56275) — Проверить принадлежность списка plist_id классу pclass_id.
- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L52347) — Обойти свойства списка или класса id, выполняя заданную операцию для каждого свойства.
- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L53394)
- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L53374)
- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L50734) — Удалить свойство из списка.
- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L52939) — Задать новое значение свойства списка.
- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L54782) — Задать выбор прямоугольных областей для H5Dread или H5Dwrite при использовании H5S_PLIST вместо области данных файла.
- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L48553) — Настроить удаление из кеша метаданных закрытого объекта.
- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L54559) — Задать сборку неиспользуемых ссылок файла.
- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L54176) — Настроить предварительную загрузку ключей при обходе H5Miterate.
- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L50560) — Задать начальную конфигурацию cache метаданных.
- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L50565) — Задать параметры образа cache метаданных из config_ptr в plist_id.
- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L48673) — Задать параметры журнала cache метаданных.
- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L55849) — Задать коммуникатор MPI и параметры info в fapl_id.
- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L56259) — Добавить фильтр N-Bit в параметры создания набора plist_id.
- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L48646) — Задать сохранение временных меток объекта в plist_id.
- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L50462) — Удалить свойство из класса списков свойств.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
