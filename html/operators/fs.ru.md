# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `fs`, `lfs`, `storage`, `fatfs` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pdrv`, `config`, `buff`, `sector`, `count`, `work`, `cfg`, `block_count` | Конфигурация устройства и рабочие буферы файловой системы. Sector/count задают участок физического носителя; cache и таблица дескрипторов имеют отдельные размеры. |

- [`fs\SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49839) — Получить оставшееся свободное место в контейнере хранения.
- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L426) — Проверить согласованность файловой системы.
- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L527) — Отформатировать всю файловую систему.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L594) — Попытаться освободить указанное число байтов, перемещая страницы и стирая блоки файловой системы.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L607) — Найти блок, в котором удалено большинство или все страницы, и стереть его.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L706) — Инициализировать динамические параметры и смонтировать файловую систему.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L725)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L796)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L903) — Отмонтировать файловую систему.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L929) — Вывести наглядное представление файловой системы.
- [`fs\disk_initialize`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L450)
- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L462)
- [`fs\disk_read`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L476)
- [`fs\disk_status`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L491)
- [`fs\disk_write`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L503)
- [`fs\f_getfree`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L664)
- [`fs\f_getlabel`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L678)
- [`fs\f_mkfs`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L731)
- [`fs\f_mount`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L746)
- [`fs\f_setlabel`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L880)
- [`fs\lfs_format`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L738)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L787)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L799)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L812)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L849)
- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L904)
- [`fs\lfs_mount`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L943)
- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1088)

<a id="purpose-paths"></a>
## Пути и имена файлов

Путь задаёт положение файла относительно текущего каталога, корня или выбранного хранилища. Получение системных путей и изменение имени выполняют через API соответствующей платформы.

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `newpath`, `oldpath`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Части пути, корень и добавляемый участок либо организация/приложение для системного каталога. Flags/style задают правила нормализации и синтаксис пути. |

- [`fs\SDL_GetBasePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46675) — Получить каталог, из которого запущено приложение.
- [`fs\SDL_GetPathInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48883) — Получить сведения об объекте по пути в файловой системе.
- [`fs\SDL_GetPrefPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49020) — Получить доступный для записи путь, выделенный пользователю и приложению.
- [`fs\SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49825) — Получить сведения об объекте по пути внутри контейнера хранения.
- [`fs\SDL_RemovePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53101) — Удалить файл или пустой каталог.
- [`fs\SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53113) — Удалить файл или пустой каталог из контейнера хранения с поддержкой записи.
- [`fs\SDL_RenamePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53162) — Переименовать файл или каталог.
- [`fs\SDL_RenameStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53175) — Переименовать файл или каталог внутри контейнера хранения с поддержкой записи.
- [`fs\apr_filepath_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7031) — Получить кодировку, используемую функциями FilePath.
- [`fs\apr_filepath_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7044)
- [`fs\apr_filepath_list_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7058) — Объединить компоненты пути поиска в одну строку.
- [`fs\apr_filepath_list_split`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7072) — Разделить путь поиска на компоненты.
- [`fs\apr_filepath_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7086) — Присоединить дополнительный путь к уже обработанному корневому пути.
- [`fs\apr_filepath_root`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7114) — Выделить корневую часть пути к файлу.
- [`fs\apr_filepath_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7129) — Задать базовый путь для относительных имён файлов.

<a id="purpose-directories"></a>
## Каталоги и обход

Каталог можно создать, открыть для обхода или перечислить через обработчик. Сведения о записи читают до следующего шага, если выбранный интерфейс переиспользует свой буфер.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `dirname` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | Шаблон отбора, callback обхода и сведения о записи. Wanted выбирает поля метаданных; off задаёт позицию обхода, perm/mode — права создаваемого каталога. |

- [`fs\SDL_CreateDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44600) — Создать каталог вместе с недостающими родительскими каталогами.
- [`fs\SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44916) — Создать каталог в контейнере хранения с поддержкой записи.
- [`fs\SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45755) — Перечислить содержимое каталога через callback.
- [`fs\SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45783) — Перечислить содержимое каталога контейнера хранения через callback.
- [`fs\SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46885) — Получить текущий рабочий каталог.
- [`fs\SDL_GlobDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50757) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50772) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L752) — Открыть файл по записи каталога.
- [`fs\apr_dir_close`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5897) — Закрыть указанный каталог.
- [`fs\apr_dir_make`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5909) — Создать каталог в файловой системе.
- [`fs\apr_dir_make_recursive`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5923) — Создать каталог вместе с недостающими родителями, как mkdir -p.
- [`fs\apr_dir_open`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5937) — Открыть указанный каталог.
- [`fs\apr_dir_read`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5951) — Прочитать следующую запись указанного каталога.
- [`fs\apr_dir_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5965) — Удалить каталог из файловой системы.
- [`fs\apr_dir_rewind`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5978) — Вернуться к первой записи каталога.
- [`fs\apr_temp_dir_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11706) — Найти существующий каталог для временных файлов.
- [`fs\f_chdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L518)
- [`fs\f_chdrive`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L530)
- [`fs\f_findfirst`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L608)
- [`fs\f_findnext`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L623)
- [`fs\f_mkdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L719)
- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L502)
- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L515)
- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L529)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L543)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L556)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L570)
- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L930)

<a id="purpose-handles"></a>
## Открытие и закрытие

Открытие связывает путь, режим доступа и дескриптор. Файл, каталог и объект storage имеют разные типы и операции закрытия; перед закрытием завершают зависимые чтения и записи.

### Потоки стандартного ввода-вывода и pipes

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Концы pipe, режим ожидания и выбранный стандартный поток. Пулы памяти задают время жизни дескрипторов APR. |

- [`fs\apr_file_namedpipe_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6603) — Создать именованный канал.
- [`fs\apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6633) — Открыть стандартный поток ошибок как файл APR с указанными флагами.
- [`fs\apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6647) — Открыть стандартный ввод как файл APR с указанными флагами.
- [`fs\apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6661) — Открыть стандартный вывод как файл APR с указанными флагами.
- [`fs\apr_file_open_stderr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6675) — Открыть стандартный поток ошибок как файл APR.
- [`fs\apr_file_open_stdin`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6688) — Открыть стандартный ввод как файл APR.
- [`fs\apr_file_open_stdout`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6701) — Открыть стандартный вывод как файл APR.
- [`fs\apr_file_pipe_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6727)
- [`fs\apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6741) — Создать анонимный канал с поддержкой асинхронных тайм-аутов.
- [`fs\apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6756) — Создать анонимный канал с поддержкой асинхронных тайм-аутов; поместить его концы в разные пулы.
- [`fs\gb_file_get_standard`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3730)

### Объекты storage и системные каталоги

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | Параметры SDL storage, реализация интерфейса и её userdata. Org/app выбирают пользовательский каталог, folder — один из системных каталогов. |

- [`fs\SDL_CloseStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44273) — Закрыть и освободить контейнер хранения.
- [`fs\SDL_GetUserFolder`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50354) — Найти пользовательскую папку, подходящую для указанной цели.
- [`fs\SDL_OpenFileStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52092) — Открыть контейнер локальной файловой системы.
- [`fs\SDL_OpenStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52188) — Открыть контейнер через предоставленный клиентом интерфейс хранения.
- [`fs\SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52201) — Открыть контейнер файлов приложения только для чтения.
- [`fs\SDL_OpenUserStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52226) — Открыть контейнер пользовательского хранилища для чтения и записи.

### Открытие, создание, закрытие и копирование дескриптора

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filename`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Режим открытия/права, исходный и новый дескриптор при dup, шаблон временного имени и конфигурация файлового буфера. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L450)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L463) — Закрыть поток чтения каталога.
- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L475) — Создать файл.
- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L737) — Открыть или создать файл.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L767) — Открыть файл по индексу страницы.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L782) — Открыть поток чтения каталога по имени.
- [`fs\apr_file_close`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6362) — Закрыть указанный файл.
- [`fs\apr_file_dup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6430) — Дублировать файловый дескриптор.
- [`fs\apr_file_dup2`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6444) — Дублировать файловый дескриптор и закрыть исходный.
- [`fs\apr_file_mktemp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6561) — Открыть временный файл.
- [`fs\apr_file_open`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6617) — Открыть указанный файл.
- [`fs\f_close`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L556)
- [`fs\f_closedir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L568)
- [`fs\f_open`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L760)
- [`fs\f_opendir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L774)
- [`fs\gb_file_close`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3667)
- [`fs\gb_file_create`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3693)
- [`fs\gb_file_open`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3806)
- [`fs\gb_file_open_mode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3819)
- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L583)
- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L596)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L611)

### Буферы, свойства и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `fname`, `filename`, `from_path`, `to_path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | Буферизация и пользовательские данные файла, callback очистки/события, права и маска изменяемых атрибутов. Offset/bytes задают перемещение позиции. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L863) — Зарегистрировать callback для отслеживания операций над заголовками файлов.
- [`fs\apr_file_append`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6306) — Добавить содержимое указанного файла в конец другого файла.
- [`fs\apr_file_attrs_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6321) — Задать атрибуты указанного файла.
- [`fs\apr_file_buffer_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6336) — Задать новый буфер для файлового дескриптора APR.
- [`fs\apr_file_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6389)
- [`fs\apr_file_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6403) — Задать данные, связанные с текущим файлом.
- [`fs\apr_file_flags_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6470) — Получить флаги, переданные в apr_file_open() при открытии файла.
- [`fs\apr_file_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6590)
- [`fs\apr_file_perms_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6714) — Задать биты прав доступа к файлу.
- [`fs\apr_file_setaside`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6908) — Переместить файловый дескриптор в другой пул.
- [`fs\apr_file_trunc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6934) — Усечь файл до указанного смещения.
- [`fs\f_fdisk`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L594)
- [`fs\f_setcp`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L868)
- [`fs\gb_file_free_contents`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3718)
- [`fs\gb_file_has_changed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3742)
- [`fs\gb_file_move`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3766)
- [`fs\gb_file_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3779)
- [`fs\gb_file_new`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3791)
- [`fs\gb_file_skip`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3941)

<a id="purpose-reading"></a>
## Чтение и позиционирование

При чтении учитывают фактическое число полученных байтов: оно может быть меньше запрошенного. Позиционирование меняет текущую позицию файла; конец файла и ошибку проверяют по контракту выбранного API.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Буфер назначения и запрошенное число байтов. Bytes_read/br или счётчик API принимает фактически прочитанный объём, который может быть меньше запроса. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Смещение и основание seek, либо место для одного символа. Zero_terminate выбирает добавление NUL в соответствующем варианте чтения строки. |

- [`fs\SDL_ReadStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52688)
- [`fs\SDL_StorageReady`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56097) — Проверить готовность контейнера хранения к использованию.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L489) — Проверить достижение EOF.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L691) — Переместить позицию чтения и записи файла.
- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L808) — Прочитать данные по файловому дескриптору.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L823) — Прочитать запись каталога в структуру spifs_dirent.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L890) — Получить позицию в файле.
- [`fs\apr_file_eof`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6458) — Проверить достижение конца файла.
- [`fs\apr_file_getc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6494) — Прочитать символ из указанного файла.
- [`fs\apr_file_gets`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6507) — Прочитать строку из указанного файла.
- [`fs\apr_file_read`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6838) — Прочитать данные из указанного файла.
- [`fs\apr_file_read_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6852) — Прочитать данные из файла, заполнив буфер до возврата.
- [`fs\apr_file_seek`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6894) — Переместить позицию чтения и записи к указанному байту файла.
- [`fs\apr_file_ungetc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6947) — Вернуть символ в указанный поток.
- [`fs\f_getcwd`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L651)
- [`fs\f_gets`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L692)
- [`fs\f_lseek`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L706)
- [`fs\f_read`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L827)
- [`fs\f_readdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L842)
- [`fs\gb_file_read`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3833)
- [`fs\gb_file_read_at`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3847)
- [`fs\gb_file_read_at_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3862)
- [`fs\gb_file_read_contents`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3878)
- [`fs\gb_file_seek`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3904)
- [`fs\gb_file_seek_to_end`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3917)
- [`fs\gb_file_tell`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3954)
- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L627)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L642)
- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L655)
- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L696)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Исходные байты и их число; bytes_written/bf принимает реально записанный объём. Vec/nvec задаёт массив буферов для writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Позиция записи или новый размер файла; format/varargs и str/ch задают форматируемый текст, строку или символ. |

- [`fs\SDL_CopyFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44445)
- [`fs\SDL_CopyStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44505) — Скопировать файл внутри контейнера хранения с поддержкой записи.
- [`fs\SDL_WriteStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57104) — Синхронно записать файл из памяти клиента в контейнер хранения.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L514) — Записать все отложенные изменения файла из cache.
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L539) — Удалить файл по дескриптору.
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L566) — Усечь файл до указанного размера.
- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L836) — Удалить файл по пути.
- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L849)
- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L941) — Записать данные по файловому дескриптору.
- [`fs\apr_file_copy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6374) — Скопировать указанный файл в другой файл.
- [`fs\apr_file_datasync`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6418) — Записать на диск все изменённые данные файла.
- [`fs\apr_file_flush`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6482) — Сбросить файловый буфер.
- [`fs\apr_file_link`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6535) — Создать жёсткую ссылку на указанный файл.
- [`fs\apr_file_printf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6798) — Записать строку в файл по формату printf.
- [`fs\apr_file_putc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6812) — Записать символ в указанный файл.
- [`fs\apr_file_puts`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6825) — Записать строку в указанный файл.
- [`fs\apr_file_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6867) — Удалить указанный файл.
- [`fs\apr_file_rename`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6880) — Переименовать указанный файл.
- [`fs\apr_file_sync`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6922) — Записать на диск все изменённые данные и метаданные файла.
- [`fs\apr_file_write`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6972) — Записать данные в указанный файл.
- [`fs\apr_file_write_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6986) — Записать все переданные данные в указанный файл до возврата.
- [`fs\apr_file_writev`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7001) — Записать данные массива iovec в указанный файл.
- [`fs\apr_file_writev_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7016) — Записать весь массив iovec в указанный файл до возврата.
- [`fs\f_expand`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L580)
- [`fs\f_forward`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L636)
- [`fs\f_printf`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L787)
- [`fs\f_putc`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L801)
- [`fs\f_puts`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L814)
- [`fs\f_rename`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L855)
- [`fs\f_sync`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L905)
- [`fs\f_truncate`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L917)
- [`fs\f_unlink`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L929)
- [`fs\f_write`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L954)
- [`fs\gb_file_copy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3679)
- [`fs\gb_file_remove`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3892)
- [`fs\gb_file_truncate`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3966)
- [`fs\gb_file_write`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3979)
- [`fs\gb_file_write_at`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3993)
- [`fs\gb_file_write_at_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4008)
- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L683)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L709)
- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L723)
- [`fs\lfs_remove`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L980)
- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L993)
- [`fs\lfs_rename`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1007)

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

Метаданные описывают размер, тип, права и временные отметки файла. Блокировки управляют совместным доступом, а сведения о буфере относятся к открытому дескриптору.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | Метаданные/атрибуты файла и маска запрашиваемых полей; mtime задаёт время изменения, total/used получают ёмкость и занятый объём хранилища. |

- [`fs\SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49811) — Получить размер файла внутри контейнера хранения.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L552) — Получить сведения о файле по дескриптору.
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L580) — Обновить метаданные файла.
- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L620)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L876) — Получить сведения о файле по пути.
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L915) — Обновить метаданные файла.
- [`fs\apr_file_buffer_size_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6350) — Получить размер буфера файлового дескриптора APR.
- [`fs\apr_file_info_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6521) — Получить сведения об указанном файле.
- [`fs\apr_file_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6548) — Установить блокировку открытого файла.
- [`fs\apr_file_mtime_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6576) — Задать время последнего изменения файла.
- [`fs\apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6772) — Получить тайм-аут канала или его режим блокировки.
- [`fs\apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6785) — Задать тайм-аут канала или режим блокировки.
- [`fs\apr_file_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6960) — Снять установленные блокировки файла.
- [`fs\apr_stat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11321) — Получить сведения об указанном файле.
- [`fs\f_chmod`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L542)
- [`fs\f_stat`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L892)
- [`fs\f_utime`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L941)
- [`fs\gb_file_exists`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3706)
- [`fs\gb_file_last_write_time`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3754)
- [`fs\gb_file_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3929)
- [`fs\get_fattime`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1079)
- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L670)
- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L824)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L836)
- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L863)
- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1034)
- [`fs\lfs_stat`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1050)

<a id="purpose-support"></a>
## Буферы, память и преобразования

Вспомогательные функции рассчитывают память дескрипторов и cache, сопоставляют индексы с байтами и читают ошибки. Размер буфера и число обработанных байтов остаются отдельными значениями.

| Аргументы | Назначение и использование |
| --- | --- |
| `fs`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Размеры/выравнивание служебных областей, карта страниц и диапазон байтов либо преобразуемый символ кодовой страницы. CRC получает байты и предыдущее состояние суммы. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L387)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L400)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L413) — Вычислить число элементов spiffs_page_ix в буфере для отображения заданного объёма данных файла.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L438)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L502)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L634) — Связать индекс первого уровня с указанной картой в памяти.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L651) — Вычислить объём данных файла в байтах, который можно отобразить буфером с заданным числом элементов spiffs_page_ix.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L664) — Изменить смещение карты индекса, заданной через SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L678) — Отсоединить карту индекса от файлового дескриптора.
- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L969)
- [`fs\ff_memfree`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L981)
- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L993)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1005)
- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1017)
- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1029)
- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1041)
- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1054)
- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1067)
- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L450)
- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L463)
- [`fs\lfs_crc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L476)
- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L490)
- [`fs\lfs_free`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L751)
- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L763)
- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L775)
- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L879)
- [`fs\lfs_max`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L891)
- [`fs\lfs_min`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L917)
- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L956)
- [`fs\lfs_popc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L968)
- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1021)
- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1064)
- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1076)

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
