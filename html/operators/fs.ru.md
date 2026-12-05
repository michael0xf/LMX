# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Группа: `fs`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| FatFs | [Справка](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx) |
| littlefs | [Справка](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx) |
| SPIFFS | [Справка](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx) |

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

- [`fs\SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5326) — Получить оставшееся свободное место в контейнере хранения.
- [`fs\SPIFFS_check`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L53) — Проверить согласованность файловой системы.
- [`fs\SPIFFS_format`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L61) — Отформатировать всю файловую систему.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L66) — Попытаться освободить указанное число байтов, перемещая страницы и стирая блоки файловой системы.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L67) — Найти блок, в котором удалено большинство или все страницы, и стереть его.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L74) — Инициализировать динамические параметры и смонтировать файловую систему.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L75)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L80)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L88) — Отмонтировать файловую систему.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L90) — Вывести наглядное представление файловой системы.
- [`fs\disk_initialize`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L46)
- [`fs\disk_ioctl`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L47)
- [`fs\disk_read`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L48)
- [`fs\disk_status`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L49)
- [`fs\disk_write`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L50)
- [`fs\f_getfree`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L64)
- [`fs\f_getlabel`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L65)
- [`fs\f_mkfs`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L69)
- [`fs\f_mount`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L70)
- [`fs\f_setlabel`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L83)
- [`fs\lfs_format`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L78)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L82)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L83)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L84)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L87)
- [`fs\lfs_migrate`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L91)
- [`fs\lfs_mount`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L94)
- [`fs\lfs_unmount`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L105)

<a id="purpose-paths"></a>
## Пути и имена файлов

- [`fs\SDL_GetBasePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5053) — Получить каталог, из которого запущено приложение.
- [`fs\SDL_GetPathInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5248) — Получить сведения об объекте по пути в файловой системе.
- [`fs\SDL_GetPrefPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5260) — Получить доступный для записи путь, выделенный пользователю и приложению.
- [`fs\SDL_GetStoragePathInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5325) — Получить сведения об объекте по пути внутри контейнера хранения.
- [`fs\SDL_RemovePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5758) — Удалить файл или пустой каталог.
- [`fs\SDL_RemoveStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5759) — Удалить файл или пустой каталог из контейнера хранения с поддержкой записи.
- [`fs\SDL_RenamePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5763) — Переименовать файл или каталог.
- [`fs\SDL_RenameStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5764) — Переименовать файл или каталог внутри контейнера хранения с поддержкой записи.
- [`fs\apr_filepath_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L395) — Получить кодировку, используемую функциями FilePath.
- [`fs\apr_filepath_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L396)
- [`fs\apr_filepath_list_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L397) — Объединить компоненты пути поиска в одну строку.
- [`fs\apr_filepath_list_split`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L398) — Разделить путь поиска на компоненты.
- [`fs\apr_filepath_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L399) — Присоединить дополнительный путь к уже обработанному корневому пути.
- [`fs\apr_filepath_root`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L401) — Выделить корневую часть пути к файлу.
- [`fs\apr_filepath_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L402) — Задать базовый путь для относительных имён файлов.

<a id="purpose-directories"></a>
## Каталоги и обход

- [`fs\SDL_CreateDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4788) — Создать каталог вместе с недостающими родительскими каталогами.
- [`fs\SDL_CreateStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4813) — Создать каталог в контейнере хранения с поддержкой записи.
- [`fs\SDL_EnumerateDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4910) — Перечислить содержимое каталога через callback.
- [`fs\SDL_EnumerateStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4914) — Перечислить содержимое каталога контейнера хранения через callback.
- [`fs\SDL_GetCurrentDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5075) — Получить текущий рабочий каталог.
- [`fs\SDL_GlobDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5405) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\SDL_GlobStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5406) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L77) — Открыть файл по записи каталога.
- [`fs\apr_dir_close`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L314) — Закрыть указанный каталог.
- [`fs\apr_dir_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L315) — Создать каталог в файловой системе.
- [`fs\apr_dir_make_recursive`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L316) — Создать каталог вместе с недостающими родителями, как mkdir -p.
- [`fs\apr_dir_open`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L317) — Открыть указанный каталог.
- [`fs\apr_dir_read`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L318) — Прочитать следующую запись указанного каталога.
- [`fs\apr_dir_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L319) — Удалить каталог из файловой системы.
- [`fs\apr_dir_rewind`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L320) — Вернуться к первой записи каталога.
- [`fs\apr_temp_dir_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L790) — Найти существующий каталог для временных файлов.
- [`fs\f_chdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L51)
- [`fs\f_chdrive`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L52)
- [`fs\f_findfirst`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L60)
- [`fs\f_findnext`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L61)
- [`fs\f_mkdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L68)
- [`fs\lfs_dir_close`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L61)
- [`fs\lfs_dir_open`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L62)
- [`fs\lfs_dir_read`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L63)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L64)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L65)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L66)
- [`fs\lfs_mkdir`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L93)

<a id="purpose-handles"></a>
## Открытие и закрытие

- [`fs\SDL_CloseStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4756) — Закрыть и освободить контейнер хранения.
- [`fs\SDL_GetUserFolder`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5370) — Найти пользовательскую папку, подходящую для указанной цели.
- [`fs\SDL_OpenFileStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5648) — Открыть контейнер локальной файловой системы.
- [`fs\SDL_OpenStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5656) — Открыть контейнер через предоставленный клиентом интерфейс хранения.
- [`fs\SDL_OpenTitleStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5657) — Открыть контейнер файлов приложения только для чтения.
- [`fs\SDL_OpenUserStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5659) — Открыть контейнер пользовательского хранилища для чтения и записи.
- [`fs\SPIFFS_close`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L55)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L56) — Закрыть поток чтения каталога.
- [`fs\SPIFFS_creat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L57) — Создать файл.
- [`fs\SPIFFS_open`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L76) — Открыть или создать файл.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L78) — Открыть файл по индексу страницы.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L79) — Открыть поток чтения каталога по имени.
- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L85) — Зарегистрировать callback для отслеживания операций над заголовками файлов.
- [`fs\apr_file_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L342) — Добавить содержимое указанного файла в конец другого файла.
- [`fs\apr_file_attrs_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L343) — Задать атрибуты указанного файла.
- [`fs\apr_file_buffer_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L344) — Задать новый буфер для файлового дескриптора APR.
- [`fs\apr_file_close`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L346) — Закрыть указанный файл.
- [`fs\apr_file_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L348)
- [`fs\apr_file_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L349) — Задать данные, связанные с текущим файлом.
- [`fs\apr_file_dup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L351) — Дублировать файловый дескриптор.
- [`fs\apr_file_dup2`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L352) — Дублировать файловый дескриптор и закрыть исходный.
- [`fs\apr_file_flags_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L354) — Получить флаги, переданные в apr_file_open() при открытии файла.
- [`fs\apr_file_mktemp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L361) — Открыть временный файл.
- [`fs\apr_file_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L363)
- [`fs\apr_file_namedpipe_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L364) — Создать именованный канал.
- [`fs\apr_file_open`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L365) — Открыть указанный файл.
- [`fs\apr_file_open_flags_stderr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L366) — Открыть стандартный поток ошибок как файл APR с указанными флагами.
- [`fs\apr_file_open_flags_stdin`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L367) — Открыть стандартный ввод как файл APR с указанными флагами.
- [`fs\apr_file_open_flags_stdout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L368) — Открыть стандартный вывод как файл APR с указанными флагами.
- [`fs\apr_file_open_stderr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L369) — Открыть стандартный поток ошибок как файл APR.
- [`fs\apr_file_open_stdin`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L370) — Открыть стандартный ввод как файл APR.
- [`fs\apr_file_open_stdout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L371) — Открыть стандартный вывод как файл APR.
- [`fs\apr_file_perms_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L372) — Задать биты прав доступа к файлу.
- [`fs\apr_file_pipe_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L373)
- [`fs\apr_file_pipe_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L374) — Создать анонимный канал с поддержкой асинхронных тайм-аутов.
- [`fs\apr_file_pipe_create_pools`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L375) — Создать анонимный канал с поддержкой асинхронных тайм-аутов; поместить его концы в разные пулы.
- [`fs\apr_file_setaside`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L386) — Переместить файловый дескриптор в другой пул.
- [`fs\apr_file_trunc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L388) — Усечь файл до указанного смещения.
- [`fs\f_close`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L54)
- [`fs\f_closedir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L55)
- [`fs\f_fdisk`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L59)
- [`fs\f_open`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L71)
- [`fs\f_opendir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L72)
- [`fs\f_setcp`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L82)
- [`fs\gb_file_close`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L461)
- [`fs\gb_file_create`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L463)
- [`fs\gb_file_free_contents`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L465)
- [`fs\gb_file_get_standard`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L466)
- [`fs\gb_file_has_changed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L467)
- [`fs\gb_file_move`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L469)
- [`fs\gb_file_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L470)
- [`fs\gb_file_new`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L471)
- [`fs\gb_file_open`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L472)
- [`fs\gb_file_open_mode`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L473)
- [`fs\gb_file_skip`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L482)
- [`fs\lfs_file_close`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L67)
- [`fs\lfs_file_open`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L68)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L69)

<a id="purpose-reading"></a>
## Чтение и позиционирование

- [`fs\SDL_ReadStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5726)
- [`fs\SDL_StorageReady`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6044) — Проверить готовность контейнера хранения к использованию.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L58) — Проверить достижение EOF.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L73) — Переместить позицию чтения и записи файла.
- [`fs\SPIFFS_read`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L81) — Прочитать данные по файловому дескриптору.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L82) — Прочитать запись каталога в структуру spifs_dirent.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L87) — Получить позицию в файле.
- [`fs\apr_file_eof`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L353) — Проверить достижение конца файла.
- [`fs\apr_file_getc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L356) — Прочитать символ из указанного файла.
- [`fs\apr_file_gets`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L357) — Прочитать строку из указанного файла.
- [`fs\apr_file_read`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L381) — Прочитать данные из указанного файла.
- [`fs\apr_file_read_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L382) — Прочитать данные из файла, заполнив буфер до возврата.
- [`fs\apr_file_seek`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L385) — Переместить позицию чтения и записи к указанному байту файла.
- [`fs\apr_file_ungetc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L389) — Вернуть символ в указанный поток.
- [`fs\f_getcwd`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L63)
- [`fs\f_gets`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L66)
- [`fs\f_lseek`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L67)
- [`fs\f_read`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L76)
- [`fs\f_readdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L77)
- [`fs\gb_file_read`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L474)
- [`fs\gb_file_read_at`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L475)
- [`fs\gb_file_read_at_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L476)
- [`fs\gb_file_read_contents`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L477)
- [`fs\gb_file_seek`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L479)
- [`fs\gb_file_seek_to_end`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L480)
- [`fs\gb_file_tell`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L483)
- [`fs\lfs_file_read`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L70)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L71)
- [`fs\lfs_file_seek`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L72)
- [`fs\lfs_file_tell`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L75)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx)

<a id="purpose-writing"></a>
## Запись и изменение файлов

- [`fs\SDL_CopyFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4776)
- [`fs\SDL_CopyStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4780) — Скопировать файл внутри контейнера хранения с поддержкой записи.
- [`fs\SDL_WriteStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6177) — Синхронно записать файл из памяти клиента в контейнер хранения.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L60) — Записать все отложенные изменения файла из cache.
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L62) — Удалить файл по дескриптору.
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L64) — Усечь файл до указанного размера.
- [`fs\SPIFFS_remove`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L83) — Удалить файл по пути.
- [`fs\SPIFFS_rename`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L84)
- [`fs\SPIFFS_write`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L91) — Записать данные по файловому дескриптору.
- [`fs\apr_file_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L347) — Скопировать указанный файл в другой файл.
- [`fs\apr_file_datasync`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L350) — Записать на диск все изменённые данные файла.
- [`fs\apr_file_flush`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L355) — Сбросить файловый буфер.
- [`fs\apr_file_link`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L359) — Создать жёсткую ссылку на указанный файл.
- [`fs\apr_file_printf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L378) — Записать строку в файл по формату printf.
- [`fs\apr_file_putc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L379) — Записать символ в указанный файл.
- [`fs\apr_file_puts`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L380) — Записать строку в указанный файл.
- [`fs\apr_file_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L383) — Удалить указанный файл.
- [`fs\apr_file_rename`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L384) — Переименовать указанный файл.
- [`fs\apr_file_sync`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L387) — Записать на диск все изменённые данные и метаданные файла.
- [`fs\apr_file_write`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L391) — Записать данные в указанный файл.
- [`fs\apr_file_write_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L392) — Записать все переданные данные в указанный файл до возврата.
- [`fs\apr_file_writev`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L393) — Записать данные массива iovec в указанный файл.
- [`fs\apr_file_writev_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L394) — Записать весь массив iovec в указанный файл до возврата.
- [`fs\f_expand`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L58)
- [`fs\f_forward`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L62)
- [`fs\f_printf`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L73)
- [`fs\f_putc`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L74)
- [`fs\f_puts`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L75)
- [`fs\f_rename`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L78)
- [`fs\f_sync`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L86)
- [`fs\f_truncate`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L88)
- [`fs\f_unlink`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L89)
- [`fs\f_write`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L92)
- [`fs\gb_file_copy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L462)
- [`fs\gb_file_remove`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L478)
- [`fs\gb_file_truncate`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L484)
- [`fs\gb_file_write`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L485)
- [`fs\gb_file_write_at`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L486)
- [`fs\gb_file_write_at_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L487)
- [`fs\lfs_file_sync`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L74)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L76)
- [`fs\lfs_file_write`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L77)
- [`fs\lfs_remove`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L97)
- [`fs\lfs_removeattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L98)
- [`fs\lfs_rename`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L99)

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

- [`fs\SDL_GetStorageFileSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5324) — Получить размер файла внутри контейнера хранения.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L63) — Получить сведения о файле по дескриптору.
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L65) — Обновить метаданные файла.
- [`fs\SPIFFS_info`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L68)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L86) — Получить сведения о файле по пути.
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L89) — Обновить метаданные файла.
- [`fs\apr_file_buffer_size_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L345) — Получить размер буфера файлового дескриптора APR.
- [`fs\apr_file_info_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L358) — Получить сведения об указанном файле.
- [`fs\apr_file_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L360) — Установить блокировку открытого файла.
- [`fs\apr_file_mtime_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L362) — Задать время последнего изменения файла.
- [`fs\apr_file_pipe_timeout_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L376) — Получить тайм-аут канала или его режим блокировки.
- [`fs\apr_file_pipe_timeout_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L377) — Задать тайм-аут канала или режим блокировки.
- [`fs\apr_file_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L390) — Снять установленные блокировки файла.
- [`fs\apr_stat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L761) — Получить сведения об указанном файле.
- [`fs\f_chmod`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L53)
- [`fs\f_stat`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L85)
- [`fs\f_utime`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L91)
- [`fs\gb_file_exists`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L464)
- [`fs\gb_file_last_write_time`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L468)
- [`fs\gb_file_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L481)
- [`fs\get_fattime`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L102)
- [`fs\lfs_file_size`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L73)
- [`fs\lfs_fs_size`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L85)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L86)
- [`fs\lfs_getattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L88)
- [`fs\lfs_setattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L101)
- [`fs\lfs_stat`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L102)

<a id="purpose-support"></a>
## Буферы, память и преобразования

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L50)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L51)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L52) — Вычислить число элементов spiffs_page_ix в буфере для отображения заданного объёма данных файла.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L54)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L59)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L69) — Связать индекс первого уровня с указанной картой в памяти.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L70) — Вычислить объём данных файла в байтах, который можно отобразить буфером с заданным числом элементов spiffs_page_ix.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L71) — Изменить смещение карты индекса, заданной через SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L72) — Отсоединить карту индекса от файлового дескриптора.
- [`fs\ff_memalloc`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L93)
- [`fs\ff_memfree`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L94)
- [`fs\ff_mutex_create`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L95)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L96)
- [`fs\ff_mutex_give`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L97)
- [`fs\ff_mutex_take`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L98)
- [`fs\ff_oem2uni`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L99)
- [`fs\ff_uni2oem`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L100)
- [`fs\ff_wtoupper`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L101)
- [`fs\lfs_aligndown`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L57)
- [`fs\lfs_alignup`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L58)
- [`fs\lfs_crc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L59)
- [`fs\lfs_ctz`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L60)
- [`fs\lfs_free`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L79)
- [`fs\lfs_frombe32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L80)
- [`fs\lfs_fromle32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L81)
- [`fs\lfs_malloc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L89)
- [`fs\lfs_max`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L90)
- [`fs\lfs_min`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L92)
- [`fs\lfs_npw2`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L95)
- [`fs\lfs_popc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L96)
- [`fs\lfs_scmp`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L100)
- [`fs\lfs_tobe32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L103)
- [`fs\lfs_tole32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L104)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx)

[Все группы операторов](../operators.ru.md)
