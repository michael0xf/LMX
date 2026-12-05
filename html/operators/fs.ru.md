# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Группа: `fs`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Переносимый доступ к файлам и каталогам, буферизация, блокировки и метаданные. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Каталоги платформы и доступ к файлам через интерфейс storage. |
| FatFs | [Справка](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3) | Реализация FAT поверх интерфейса блочного устройства приложения. |
| littlefs | [Справка](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3) | Компактная файловая система, устойчивая к потере питания. |
| SPIFFS | [Справка](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3) | Компактная файловая система для флеш-памяти с обработчиками доступа к памяти и файловыми дескрипторами приложения. |

## Содержание

- [Тома, файловые системы и обслуживание](#purpose-volumes)
- [Пути и имена файлов](#purpose-paths)
- [Каталоги и обход](#purpose-directories)
- [Открытие и закрытие](#purpose-handles)
- [Чтение и позиционирование](#purpose-reading)
- [Запись и изменение файлов](#purpose-writing)
- [Атрибуты, права и сведения о файлах](#purpose-metadata)
- [Буферы, память и преобразования](#purpose-support)

<a id="purpose-volumes"></a>
## Тома, файловые системы и обслуживание

Том сначала подключают, затем выполняют файловые операции. Форматирование создаёт файловую систему, проверка и сборка мусора обслуживают её состояние; размонтирование завершает доступ.

- `fs\SDL_GetStorageSpaceRemaining` — Получить оставшееся свободное место в контейнере хранения.
- `fs\SPIFFS_check` — Проверить согласованность файловой системы.
- `fs\SPIFFS_format` — Отформатировать всю файловую систему.
- `fs\SPIFFS_gc` — Попытаться освободить указанное число байтов, перемещая страницы и стирая блоки файловой системы.
- `fs\SPIFFS_gc_quick` — Найти блок, в котором удалено большинство или все страницы, и стереть его.
- `fs\SPIFFS_mount` — Инициализировать динамические параметры и смонтировать файловую систему.
- `fs\SPIFFS_mounted`
- `fs\SPIFFS_probe_fs`
- `fs\SPIFFS_unmount` — Отмонтировать файловую систему.
- `fs\SPIFFS_vis` — Вывести наглядное представление файловой системы.
- `fs\disk_initialize`
- `fs\disk_ioctl`
- `fs\disk_read`
- `fs\disk_status`
- `fs\disk_write`
- `fs\f_getfree`
- `fs\f_getlabel`
- `fs\f_mkfs`
- `fs\f_mount`
- `fs\f_setlabel`
- `fs\lfs_format`
- `fs\lfs_fs_gc`
- `fs\lfs_fs_grow`
- `fs\lfs_fs_mkconsistent`
- `fs\lfs_fs_traverse`
- `fs\lfs_migrate`
- `fs\lfs_mount`
- `fs\lfs_unmount`

<a id="purpose-paths"></a>
## Пути и имена файлов

Путь задаёт положение файла относительно текущего каталога, корня или выбранного хранилища. Получение системных путей и изменение имени выполняют через API соответствующей платформы.

- `fs\SDL_GetBasePath` — Получить каталог, из которого запущено приложение.
- `fs\SDL_GetPathInfo` — Получить сведения об объекте по пути в файловой системе.
- `fs\SDL_GetPrefPath` — Получить доступный для записи путь, выделенный пользователю и приложению.
- `fs\SDL_GetStoragePathInfo` — Получить сведения об объекте по пути внутри контейнера хранения.
- `fs\SDL_RemovePath` — Удалить файл или пустой каталог.
- `fs\SDL_RemoveStoragePath` — Удалить файл или пустой каталог из контейнера хранения с поддержкой записи.
- `fs\SDL_RenamePath` — Переименовать файл или каталог.
- `fs\SDL_RenameStoragePath` — Переименовать файл или каталог внутри контейнера хранения с поддержкой записи.
- `fs\apr_filepath_encoding` — Получить кодировку, используемую функциями FilePath.
- `fs\apr_filepath_get`
- `fs\apr_filepath_list_merge` — Объединить компоненты пути поиска в одну строку.
- `fs\apr_filepath_list_split` — Разделить путь поиска на компоненты.
- `fs\apr_filepath_merge` — Присоединить дополнительный путь к уже обработанному корневому пути.
- `fs\apr_filepath_root` — Выделить корневую часть пути к файлу.
- `fs\apr_filepath_set` — Задать базовый путь для относительных имён файлов.

<a id="purpose-directories"></a>
## Каталоги и обход

Каталог можно создать, открыть для обхода или перечислить через обработчик. Сведения о записи читают до следующего шага, если выбранный интерфейс переиспользует свой буфер.

- `fs\SDL_CreateDirectory` — Создать каталог вместе с недостающими родительскими каталогами.
- `fs\SDL_CreateStorageDirectory` — Создать каталог в контейнере хранения с поддержкой записи.
- `fs\SDL_EnumerateDirectory` — Перечислить содержимое каталога через callback.
- `fs\SDL_EnumerateStorageDirectory` — Перечислить содержимое каталога контейнера хранения через callback.
- `fs\SDL_GetCurrentDirectory` — Получить текущий рабочий каталог.
- `fs\SDL_GlobDirectory` — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- `fs\SDL_GlobStorageDirectory` — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- `fs\SPIFFS_open_by_dirent` — Открыть файл по записи каталога.
- `fs\apr_dir_close` — Закрыть указанный каталог.
- `fs\apr_dir_make` — Создать каталог в файловой системе.
- `fs\apr_dir_make_recursive` — Создать каталог вместе с недостающими родителями, как mkdir -p.
- `fs\apr_dir_open` — Открыть указанный каталог.
- `fs\apr_dir_read` — Прочитать следующую запись указанного каталога.
- `fs\apr_dir_remove` — Удалить каталог из файловой системы.
- `fs\apr_dir_rewind` — Вернуться к первой записи каталога.
- `fs\apr_temp_dir_get` — Найти существующий каталог для временных файлов.
- `fs\f_chdir`
- `fs\f_chdrive`
- `fs\f_findfirst`
- `fs\f_findnext`
- `fs\f_mkdir`
- `fs\lfs_dir_close`
- `fs\lfs_dir_open`
- `fs\lfs_dir_read`
- `fs\lfs_dir_rewind`
- `fs\lfs_dir_seek`
- `fs\lfs_dir_tell`
- `fs\lfs_mkdir`

<a id="purpose-handles"></a>
## Открытие и закрытие

Открытие связывает путь, режим доступа и дескриптор. Файл, каталог и объект storage имеют разные типы и операции закрытия; перед закрытием завершают зависимые чтения и записи.

### Потоки стандартного ввода-вывода и pipes

- `fs\apr_file_namedpipe_create` — Создать именованный канал.
- `fs\apr_file_open_flags_stderr` — Открыть стандартный поток ошибок как файл APR с указанными флагами.
- `fs\apr_file_open_flags_stdin` — Открыть стандартный ввод как файл APR с указанными флагами.
- `fs\apr_file_open_flags_stdout` — Открыть стандартный вывод как файл APR с указанными флагами.
- `fs\apr_file_open_stderr` — Открыть стандартный поток ошибок как файл APR.
- `fs\apr_file_open_stdin` — Открыть стандартный ввод как файл APR.
- `fs\apr_file_open_stdout` — Открыть стандартный вывод как файл APR.
- `fs\apr_file_pipe_create`
- `fs\apr_file_pipe_create_ex` — Создать анонимный канал с поддержкой асинхронных тайм-аутов.
- `fs\apr_file_pipe_create_pools` — Создать анонимный канал с поддержкой асинхронных тайм-аутов; поместить его концы в разные пулы.
- `fs\gb_file_get_standard`

### Объекты storage и системные каталоги

- `fs\SDL_CloseStorage` — Закрыть и освободить контейнер хранения.
- `fs\SDL_GetUserFolder` — Найти пользовательскую папку, подходящую для указанной цели.
- `fs\SDL_OpenFileStorage` — Открыть контейнер локальной файловой системы.
- `fs\SDL_OpenStorage` — Открыть контейнер через предоставленный клиентом интерфейс хранения.
- `fs\SDL_OpenTitleStorage` — Открыть контейнер файлов приложения только для чтения.
- `fs\SDL_OpenUserStorage` — Открыть контейнер пользовательского хранилища для чтения и записи.

### Открытие, создание, закрытие и копирование дескриптора

- `fs\SPIFFS_close`
- `fs\SPIFFS_closedir` — Закрыть поток чтения каталога.
- `fs\SPIFFS_creat` — Создать файл.
- `fs\SPIFFS_open` — Открыть или создать файл.
- `fs\SPIFFS_open_by_page` — Открыть файл по индексу страницы.
- `fs\SPIFFS_opendir` — Открыть поток чтения каталога по имени.
- `fs\apr_file_close` — Закрыть указанный файл.
- `fs\apr_file_dup` — Дублировать файловый дескриптор.
- `fs\apr_file_dup2` — Дублировать файловый дескриптор и закрыть исходный.
- `fs\apr_file_mktemp` — Открыть временный файл.
- `fs\apr_file_open` — Открыть указанный файл.
- `fs\f_close`
- `fs\f_closedir`
- `fs\f_open`
- `fs\f_opendir`
- `fs\gb_file_close`
- `fs\gb_file_create`
- `fs\gb_file_open`
- `fs\gb_file_open_mode`
- `fs\lfs_file_close`
- `fs\lfs_file_open`
- `fs\lfs_file_opencfg`

### Буферы, свойства и вспомогательные операции

- `fs\SPIFFS_set_file_callback_func` — Зарегистрировать callback для отслеживания операций над заголовками файлов.
- `fs\apr_file_append` — Добавить содержимое указанного файла в конец другого файла.
- `fs\apr_file_attrs_set` — Задать атрибуты указанного файла.
- `fs\apr_file_buffer_set` — Задать новый буфер для файлового дескриптора APR.
- `fs\apr_file_data_get`
- `fs\apr_file_data_set` — Задать данные, связанные с текущим файлом.
- `fs\apr_file_flags_get` — Получить флаги, переданные в apr_file_open() при открытии файла.
- `fs\apr_file_name_get`
- `fs\apr_file_perms_set` — Задать биты прав доступа к файлу.
- `fs\apr_file_setaside` — Переместить файловый дескриптор в другой пул.
- `fs\apr_file_trunc` — Усечь файл до указанного смещения.
- `fs\f_fdisk`
- `fs\f_setcp`
- `fs\gb_file_free_contents`
- `fs\gb_file_has_changed`
- `fs\gb_file_move`
- `fs\gb_file_name`
- `fs\gb_file_new`
- `fs\gb_file_skip`

<a id="purpose-reading"></a>
## Чтение и позиционирование

При чтении учитывают фактическое число полученных байтов: оно может быть меньше запрошенного. Позиционирование меняет текущую позицию файла; конец файла и ошибку проверяют по контракту выбранного API.

- `fs\SDL_ReadStorageFile`
- `fs\SDL_StorageReady` — Проверить готовность контейнера хранения к использованию.
- `fs\SPIFFS_eof` — Проверить достижение EOF.
- `fs\SPIFFS_lseek` — Переместить позицию чтения и записи файла.
- `fs\SPIFFS_read` — Прочитать данные по файловому дескриптору.
- `fs\SPIFFS_readdir` — Прочитать запись каталога в структуру spifs_dirent.
- `fs\SPIFFS_tell` — Получить позицию в файле.
- `fs\apr_file_eof` — Проверить достижение конца файла.
- `fs\apr_file_getc` — Прочитать символ из указанного файла.
- `fs\apr_file_gets` — Прочитать строку из указанного файла.
- `fs\apr_file_read` — Прочитать данные из указанного файла.
- `fs\apr_file_read_full` — Прочитать данные из файла, заполнив буфер до возврата.
- `fs\apr_file_seek` — Переместить позицию чтения и записи к указанному байту файла.
- `fs\apr_file_ungetc` — Вернуть символ в указанный поток.
- `fs\f_getcwd`
- `fs\f_gets`
- `fs\f_lseek`
- `fs\f_read`
- `fs\f_readdir`
- `fs\gb_file_read`
- `fs\gb_file_read_at`
- `fs\gb_file_read_at_check`
- `fs\gb_file_read_contents`
- `fs\gb_file_seek`
- `fs\gb_file_seek_to_end`
- `fs\gb_file_tell`
- `fs\lfs_file_read`
- `fs\lfs_file_rewind`
- `fs\lfs_file_seek`
- `fs\lfs_file_tell`

<a id="example-capi_5066c634cb8c45e1"></a>
### Пример: `fs\SPIFFS_read`

Чтение файла из трёх байтов LMX с возвратом C-значения длины 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_spiffs\capi_5066c634cb8c45e1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_fs` | Успешно смонтированный экземпляр SPIFFS, принадлежащий примеру и размещённый в тестовой RAM. |
| `arg_fh` | Корректный доступный для чтения дескриптор в начале файла, содержащего ровно `LMX`. |
| `arg_buf` | Допустимый доступный для записи трёхбайтовый буфер. |
| `arg_len` | `3` — Максимальная длина чтения. |

Условия примера:

- Используйте закреплённый `spiffs_config.h`, соответствующие разрядности typedef и callback чтения, записи и стирания для тестовой области памяти.
- Перед чтением пример проверяет монтирование, создание и повторное открытие файла. Callback завершаются синхронно.
- Пример владеет состоянием файловой системы, рабочими буферами и дескриптором. Закройте дескриптор до размонтирования. Реальное flash-устройство не меняется.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L62) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L89)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Пример: `fs\f_read`

Чтение трёхбайтового файла LMX в четырёхбайтовый буфер с проверкой FR_OK и числа прочитанных байтов 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_fatfs\capi_59fbb6e1ff4223b9(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_fp` | Корректный открытый `FIL` со смещением 0 для принадлежащего примеру файла только для чтения, содержащего ровно байты `LMX`. |
| `arg_buff` | Допустимый доступный для записи четырёхбайтовый буфер назначения. |
| `arg_btr` | `4` — Требуемое максимальное число байтов. |
| `arg_br` | Доступная для записи выходная ячейка нативного `UINT` для числа байтов. |

Условия примера:

- Используйте том в RAM либо изолированный тестовый том с закреплённым `ffconf.h` и соответствующей реализацией `diskio`. Реальная файловая система не переформатируется.
- Перед выполнением запроса проверьте результаты монтирования и открытия файла.
- Пример владеет смонтированным томом и `FIL`. Файл должен оставаться открытым до завершения вызова; затем закройте его и размонтируйте том через FatFs.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L63) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L95)

<a id="purpose-writing"></a>
## Запись и изменение файлов

Запись передаёт байты в файл и сообщает результат. Flush или sync сохраняет буферизованные изменения; изменение размера, переименование и удаление выполняются отдельными операциями.

- `fs\SDL_CopyFile`
- `fs\SDL_CopyStorageFile` — Скопировать файл внутри контейнера хранения с поддержкой записи.
- `fs\SDL_WriteStorageFile` — Синхронно записать файл из памяти клиента в контейнер хранения.
- `fs\SPIFFS_fflush` — Записать все отложенные изменения файла из cache.
- `fs\SPIFFS_fremove` — Удалить файл по дескриптору.
- `fs\SPIFFS_ftruncate` — Усечь файл до указанного размера.
- `fs\SPIFFS_remove` — Удалить файл по пути.
- `fs\SPIFFS_rename`
- `fs\SPIFFS_write` — Записать данные по файловому дескриптору.
- `fs\apr_file_copy` — Скопировать указанный файл в другой файл.
- `fs\apr_file_datasync` — Записать на диск все изменённые данные файла.
- `fs\apr_file_flush` — Сбросить файловый буфер.
- `fs\apr_file_link` — Создать жёсткую ссылку на указанный файл.
- `fs\apr_file_printf` — Записать строку в файл по формату printf.
- `fs\apr_file_putc` — Записать символ в указанный файл.
- `fs\apr_file_puts` — Записать строку в указанный файл.
- `fs\apr_file_remove` — Удалить указанный файл.
- `fs\apr_file_rename` — Переименовать указанный файл.
- `fs\apr_file_sync` — Записать на диск все изменённые данные и метаданные файла.
- `fs\apr_file_write` — Записать данные в указанный файл.
- `fs\apr_file_write_full` — Записать все переданные данные в указанный файл до возврата.
- `fs\apr_file_writev` — Записать данные массива iovec в указанный файл.
- `fs\apr_file_writev_full` — Записать весь массив iovec в указанный файл до возврата.
- `fs\f_expand`
- `fs\f_forward`
- `fs\f_printf`
- `fs\f_putc`
- `fs\f_puts`
- `fs\f_rename`
- `fs\f_sync`
- `fs\f_truncate`
- `fs\f_unlink`
- `fs\f_write`
- `fs\gb_file_copy`
- `fs\gb_file_remove`
- `fs\gb_file_truncate`
- `fs\gb_file_write`
- `fs\gb_file_write_at`
- `fs\gb_file_write_at_check`
- `fs\lfs_file_sync`
- `fs\lfs_file_truncate`
- `fs\lfs_file_write`
- `fs\lfs_remove`
- `fs\lfs_removeattr`
- `fs\lfs_rename`

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

Метаданные описывают размер, тип, права и временные отметки файла. Блокировки управляют совместным доступом, а сведения о буфере относятся к открытому дескриптору.

- `fs\SDL_GetStorageFileSize` — Получить размер файла внутри контейнера хранения.
- `fs\SPIFFS_fstat` — Получить сведения о файле по дескриптору.
- `fs\SPIFFS_fupdate_meta` — Обновить метаданные файла.
- `fs\SPIFFS_info`
- `fs\SPIFFS_stat` — Получить сведения о файле по пути.
- `fs\SPIFFS_update_meta` — Обновить метаданные файла.
- `fs\apr_file_buffer_size_get` — Получить размер буфера файлового дескриптора APR.
- `fs\apr_file_info_get` — Получить сведения об указанном файле.
- `fs\apr_file_lock` — Установить блокировку открытого файла.
- `fs\apr_file_mtime_set` — Задать время последнего изменения файла.
- `fs\apr_file_pipe_timeout_get` — Получить тайм-аут канала или его режим блокировки.
- `fs\apr_file_pipe_timeout_set` — Задать тайм-аут канала или режим блокировки.
- `fs\apr_file_unlock` — Снять установленные блокировки файла.
- `fs\apr_stat` — Получить сведения об указанном файле.
- `fs\f_chmod`
- `fs\f_stat`
- `fs\f_utime`
- `fs\gb_file_exists`
- `fs\gb_file_last_write_time`
- `fs\gb_file_size`
- `fs\get_fattime`
- `fs\lfs_file_size`
- `fs\lfs_fs_size`
- `fs\lfs_fs_stat`
- `fs\lfs_getattr`
- `fs\lfs_setattr`
- `fs\lfs_stat`

<a id="purpose-support"></a>
## Буферы, память и преобразования

Вспомогательные функции рассчитывают память дескрипторов и cache, сопоставляют индексы с байтами и читают ошибки. Размер буфера и число обработанных байтов остаются отдельными значениями.

- `fs\SPIFFS_buffer_bytes_for_cache`
- `fs\SPIFFS_buffer_bytes_for_filedescs`
- `fs\SPIFFS_bytes_to_ix_map_entries` — Вычислить число элементов spiffs_page_ix в буфере для отображения заданного объёма данных файла.
- `fs\SPIFFS_clearerr`
- `fs\SPIFFS_errno`
- `fs\SPIFFS_ix_map` — Связать индекс первого уровня с указанной картой в памяти.
- `fs\SPIFFS_ix_map_entries_to_bytes` — Вычислить объём данных файла в байтах, который можно отобразить буфером с заданным числом элементов spiffs_page_ix.
- `fs\SPIFFS_ix_remap` — Изменить смещение карты индекса, заданной через SPIFFS_ix_map.
- `fs\SPIFFS_ix_unmap` — Отсоединить карту индекса от файлового дескриптора.
- `fs\ff_memalloc`
- `fs\ff_memfree`
- `fs\ff_mutex_create`
- `fs\ff_mutex_delete`
- `fs\ff_mutex_give`
- `fs\ff_mutex_take`
- `fs\ff_oem2uni`
- `fs\ff_uni2oem`
- `fs\ff_wtoupper`
- `fs\lfs_aligndown`
- `fs\lfs_alignup`
- `fs\lfs_crc`
- `fs\lfs_ctz`
- `fs\lfs_free`
- `fs\lfs_frombe32`
- `fs\lfs_fromle32`
- `fs\lfs_malloc`
- `fs\lfs_max`
- `fs\lfs_min`
- `fs\lfs_npw2`
- `fs\lfs_popc`
- `fs\lfs_scmp`
- `fs\lfs_tobe32`
- `fs\lfs_tole32`

<a id="example-capi_f288d7d026fe4d39"></a>
### Пример: `fs\lfs_crc`

Обновление CRC с начальным значением 0xffffffff байтами ASCII 123456789 с сохранением неинвертированного аккумулятора.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_littlefs\capi_f288d7d026fe4d39(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_crc` | `4294967295` — Начальное беззнаковое 32-битное состояние CRC. |
| `arg_buffer` | Доступный для чтения непрерывный буфер с девятью ASCII-цифрами `123456789`. |
| `arg_size` | `9` — Число входных байтов. |

Условия примера:

- Используйте закреплённую реализацию `lfs_crc` по умолчанию либо допустимое переопределение `LFS_CRC` с тем же контрактом.
- Входной буфер доступен только для чтения, и указатель на него не сохраняется. Вычисление не выполняет файлового ввода-вывода.

В проверке примера ожидается: `873187033`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L70)

[Все группы операторов](../operators.ru.md)
