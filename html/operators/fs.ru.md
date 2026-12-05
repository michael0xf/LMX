# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `fs`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2257) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3) | Переносимый доступ к файлам и каталогам, буферизация, блокировки и метаданные. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3619) | Каталоги платформы и доступ к файлам через интерфейс storage. |
| FatFs | [Справка](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L1326) | Реализация FAT поверх интерфейса блочного устройства приложения. |
| littlefs | [Справка](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2758) | Компактная файловая система, устойчивая к потере питания. |
| SPIFFS | [Справка](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L4149) | Компактная файловая система для флеш-памяти с обработчиками доступа к памяти и файловыми дескрипторами приложения. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3833) — Получить оставшееся свободное место в контейнере хранения.
- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4472) — Проверить согласованность файловой системы.
- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4487) — Отформатировать всю файловую систему.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4259) — Попытаться освободить указанное число байтов, перемещая страницы и стирая блоки файловой системы.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4226) — Найти блок, в котором удалено большинство или все страницы, и стереть его.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L4430) — Инициализировать динамические параметры и смонтировать файловую систему.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4492)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4441)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4497) — Отмонтировать файловую систему.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4502) — Вывести наглядное представление файловой системы.
- [`fs\disk_initialize`](../../docs/core_catalog/bindings/fs.lm2#L1802)
- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/fs.lm2#L1560)
- [`fs\disk_read`](../../docs/core_catalog/bindings/fs.lm2#L1542)
- [`fs\disk_status`](../../docs/core_catalog/bindings/fs.lm2#L1807)
- [`fs\disk_write`](../../docs/core_catalog/bindings/fs.lm2#L1547)
- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1769)
- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1757)
- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1438)
- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1463)
- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1694)
- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2959)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L2922)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2898)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L2927)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2766)
- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2948)
- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2964)
- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L2937)

<a id="purpose-paths"></a>
## Пути и имена файлов

Путь задаёт положение файла относительно текущего каталога, корня или выбранного хранилища. Получение системных путей и изменение имени выполняют через API соответствующей платформы.

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `newpath`, `oldpath`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Части пути, корень и добавляемый участок либо организация/приложение для системного каталога. Flags/style задают правила нормализации и синтаксис пути. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3732) — Получить каталог, из которого запущено приложение.
- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3818) — Получить сведения об объекте по пути в файловой системе.
- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3787) — Получить доступный для записи путь, выделенный пользователю и приложению.
- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3883) — Получить сведения об объекте по пути внутри контейнера хранения.
- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3807) — Удалить файл или пустой каталог.
- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3871) — Удалить файл или пустой каталог из контейнера хранения с поддержкой записи.
- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3776) — Переименовать файл или каталог.
- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3855) — Переименовать файл или каталог внутри контейнера хранения с поддержкой записи.
- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L607) — Получить кодировку, используемую функциями FilePath.
- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L161)
- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L501) — Объединить компоненты пути поиска в одну строку.
- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L585) — Разделить путь поиска на компоненты.
- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L270) — Присоединить дополнительный путь к уже обработанному корневому пути.
- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L356) — Выделить корневую часть пути к файлу.
- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L557) — Задать базовый путь для относительных имён файлов.

<a id="purpose-directories"></a>
## Каталоги и обход

Каталог можно создать, открыть для обхода или перечислить через обработчик. Сведения о записи читают до следующего шага, если выбранный интерфейс переиспользует свой буфер.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `dirname` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | Шаблон отбора, callback обхода и сведения о записи. Wanted выбирает поля метаданных; off задаёт позицию обхода, perm/mode — права создаваемого каталога. |

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3797) — Создать каталог вместе с недостающими родительскими каталогами.
- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3866) — Создать каталог в контейнере хранения с поддержкой записи.
- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3627) — Перечислить содержимое каталога через callback.
- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3693) — Перечислить содержимое каталога контейнера хранения через callback.
- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3737) — Получить текущий рабочий каталог.
- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3722) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3708) — Перечислить дерево каталогов с отбором по шаблону и вернуть список.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L4399) — Открыть файл по записи каталога.
- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L628) — Закрыть указанный каталог.
- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L173) — Создать каталог в файловой системе.
- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L178) — Создать каталог вместе с недостающими родителями, как mkdir -p.
- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L513) — Открыть указанный каталог.
- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L125) — Прочитать следующую запись указанного каталога.
- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L568) — Удалить каталог из файловой системы.
- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L633) — Вернуться к первой записи каталога.
- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L618) — Найти существующий каталог для временных файлов.
- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1714)
- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1719)
- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1653)
- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1635)
- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1724)
- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2975)
- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L3009)
- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2997)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2980)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2841)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2985)
- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L3074)

<a id="purpose-handles"></a>
## Открытие и закрытие

Открытие связывает путь, режим доступа и дескриптор. Файл, каталог и объект storage имеют разные типы и операции закрытия; перед закрытием завершают зависимые чтения и записи.

### Потоки стандартного ввода-вывода и pipes

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Концы pipe, режим ожидания и выбранный стандартный поток. Пулы памяти задают время жизни дескрипторов APR. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L113) — Создать именованный канал.
- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L190) — Открыть стандартный поток ошибок как файл APR с указанными флагами.
- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L195) — Открыть стандартный ввод как файл APR с указанными флагами.
- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L200) — Открыть стандартный вывод как файл APR с указанными флагами.
- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L691) — Открыть стандартный поток ошибок как файл APR.
- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L696) — Открыть стандартный ввод как файл APR.
- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L701) — Открыть стандартный вывод как файл APR.
- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L489)
- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L343) — Создать анонимный канал с поддержкой асинхронных тайм-аутов.
- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L285) — Создать анонимный канал с поддержкой асинхронных тайм-аутов; поместить его концы в разные пулы.
- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2416)

### Объекты storage и системные каталоги

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | Параметры SDL storage, реализация интерфейса и её userdata. Org/app выбирают пользовательский каталог, folder — один из системных каталогов. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3828) — Закрыть и освободить контейнер хранения.
- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3748) — Найти пользовательскую папку, подходящую для указанной цели.
- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3802) — Открыть контейнер локальной файловой системы.
- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3760) — Открыть контейнер через предоставленный клиентом интерфейс хранения.
- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3639) — Открыть контейнер файлов приложения только для чтения.
- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3652) — Открыть контейнер пользовательского хранилища для чтения и записи.

### Открытие, создание, закрытие и копирование дескриптора

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filename`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Режим открытия/права, исходный и новый дескриптор при dup, шаблон временного имени и конфигурация файлового буфера. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4179)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4451) — Закрыть поток чтения каталога.
- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L4385) — Создать файл.
- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L4412) — Открыть или создать файл.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4322) — Открыть файл по индексу страницы.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L4514) — Открыть поток чтения каталога по имени.
- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L444) — Закрыть указанный файл.
- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L525) — Дублировать файловый дескриптор.
- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L530) — Дублировать файловый дескриптор и закрыть исходный.
- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L312) — Открыть временный файл.
- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L241) — Открыть указанный файл.
- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L1674)
- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1624)
- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L1451)
- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1664)
- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L2448)
- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L2484)
- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L2489)
- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2326)
- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L3020)
- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2794)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2828)

### Буферы, свойства и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `fname`, `filename`, `from_path`, `to_path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | Буферизация и пользовательские данные файла, callback очистки/события, права и маска изменяемых атрибутов. Offset/bytes задают перемещение позиции. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4156) — Зарегистрировать callback для отслеживания операций над заголовками файлов.
- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L325) — Добавить содержимое указанного файла в конец другого файла.
- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L100) — Задать атрибуты указанного файла.
- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L226) — Задать новый буфер для файлового дескриптора APR.
- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L424)
- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L255) — Задать данные, связанные с текущим файлом.
- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L434) — Получить флаги, переданные в apr_file_open() при открытии файла.
- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L546)
- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L64) — Задать биты прав доступа к файлу.
- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L535) — Переместить файловый дескриптор в другой пул.
- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L75) — Усечь файл до указанного смещения.
- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1528)
- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1581)
- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2438)
- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2453)
- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L2428)
- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L2458)
- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L2313)
- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2277)

<a id="purpose-reading"></a>
## Чтение и позиционирование

При чтении учитывают фактическое число полученных байтов: оно может быть меньше запрошенного. Позиционирование меняет текущую позицию файла; конец файла и ошибку проверяют по контракту выбранного API.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Буфер назначения и запрошенное число байтов. Bytes_read/br или счётчик API принимает фактически прочитанный объём, который может быть меньше запроса. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Смещение и основание seek, либо место для одного символа. Zero_terminate выбирает добавление NUL в соответствующем варианте чтения строки. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3666)
- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3838) — Проверить готовность контейнера хранения к использованию.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4184) — Проверить достижение EOF.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4308) — Переместить позицию чтения и записи файла.
- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4273) — Прочитать данные по файловому дескриптору.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L4462) — Прочитать запись каталога в структуру spifs_dirent.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4204) — Получить позицию в файле.
- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L454) — Проверить достижение конца файла.
- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L412) — Прочитать символ из указанного файла.
- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L40) — Прочитать строку из указанного файла.
- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L675) — Прочитать данные из указанного файла.
- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L369) — Прочитать данные из файла, заполнив буфер до возврата.
- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L52) — Переместить позицию чтения и записи к указанному байту файла.
- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L15) — Вернуть символ в указанный поток.
- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1515)
- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1372)
- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1398)
- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L1477)
- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1640)
- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L2339)
- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2371)
- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2391)
- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2265)
- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2288)
- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2463)
- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2473)
- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L2808)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L3025)
- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2780)
- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L3040)

<a id="example-capi_5066c634cb8c45e1"></a>
### Пример: `fs\SPIFFS_read`

Чтение файла из трёх байтов LMX с возвратом C-значения длины 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\spiffs\prepared\SPIFFS_read(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L64) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L90)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Пример: `fs\f_read`

Чтение трёхбайтового файла LMX в четырёхбайтовый буфер с проверкой FR_OK и числа прочитанных байтов 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\fatfs\prepared\f_read(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L65) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L96)

<a id="purpose-writing"></a>
## Запись и изменение файлов

Запись передаёт байты в файл и сообщает результат. Flush или sync сохраняет буферизованные изменения; изменение размера, переименование и удаление выполняются отдельными операциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Исходные байты и их число; bytes_written/bf принимает реально записанный объём. Vec/nvec задаёт массив буферов для writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Позиция записи или новый размер файла; format/varargs и str/ch задают форматируемый текст, строку или символ. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3771)
- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3850) — Скопировать файл внутри контейнера хранения с поддержкой записи.
- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3679) — Синхронно записать файл из памяти клиента в контейнер хранения.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4189) — Записать все отложенные изменения файла из cache.
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4194) — Удалить файл по дескриптору.
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4335) — Усечь файл до указанного размера.
- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L4549) — Удалить файл по пути.
- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L4538)
- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4278) — Записать данные по файловому дескриптору.
- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L330) — Скопировать указанный файл в другой файл.
- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L648) — Записать на диск все изменённые данные файла.
- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L653) — Сбросить файловый буфер.
- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L465) — Создать жёсткую ссылку на указанный файл.
- [`fs\file_printf`](../../docs/core_catalog/bindings/fs.lm2#L213) — Записать строку в файл по формату printf.
- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L10) — Записать символ в указанный файл.
- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L596) — Записать строку в указанный файл.
- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L573) — Удалить указанный файл.
- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L477) — Переименовать указанный файл.
- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L658) — Записать на диск все изменённые данные и метаданные файла.
- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L680) — Записать данные в указанный файл.
- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L382) — Записать все переданные данные в указанный файл до возврата.
- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L395) — Записать данные массива iovec в указанный файл.
- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L400) — Записать весь массив iovec в указанный файл до возврата.
- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1411)
- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1386)
- [`fs\f_printf`](../../docs/core_catalog/bindings/fs.lm2#L1424)
- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1359)
- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1791)
- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1780)
- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1679)
- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1684)
- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1729)
- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L1490)
- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2357)
- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2499)
- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2299)
- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L2344)
- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2376)
- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2405)
- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L3035)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2853)
- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2813)
- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L3079)
- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2866)
- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L3063)

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

Метаданные описывают размер, тип, права и временные отметки файла. Блокировки управляют совместным доступом, а сведения о буфере относятся к открытому дескриптору.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | Метаданные/атрибуты файла и маска запрашиваемых полей; mtime задаёт время изменения, total/used получают ёмкость и занятый объём хранилища. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3895) — Получить размер файла внутри контейнера хранения.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4372) — Получить сведения о файле по дескриптору.
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4360) — Обновить метаданные файла.
- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4573)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L4561) — Получить сведения о файле по пути.
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L4526) — Обновить метаданные файла.
- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L643) — Получить размер буфера файлового дескриптора APR.
- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L137) — Получить сведения об указанном файле.
- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L27) — Установить блокировку открытого файла.
- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L149) — Задать время последнего изменения файла.
- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L712) — Получить тайм-аут канала или его режим блокировки.
- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L86) — Задать тайм-аут канала или режим блокировки.
- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L663) — Снять установленные блокировки файла.
- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L299) — Получить сведения об указанном файле.
- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1503)
- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1740)
- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1745)
- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2509)
- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2514)
- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L2468)
- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1570)
- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L3030)
- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L2932)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3051)
- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2881)
- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2886)
- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3091)

<a id="purpose-support"></a>
## Буферы, память и преобразования

Вспомогательные функции рассчитывают память дескрипторов и cache, сопоставляют индексы с байтами и читают ошибки. Размер буфера и число обработанных байтов остаются отдельными значениями.

| Аргументы | Назначение и использование |
| --- | --- |
| `fs`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Размеры/выравнивание служебных областей, карта страниц и диапазон байтов либо преобразуемый символ кодовой страницы. CRC получает байты и предыдущее состояние суммы. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4248)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4237)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4168) — Вычислить число элементов spiffs_page_ix в буфере для отображения заданного объёма данных файла.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4477)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4482)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4294) — Связать индекс первого уровня с указанной картой в памяти.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4215) — Вычислить объём данных файла в байтах, который можно отобразить буфером с заданным числом элементов spiffs_page_ix.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4347) — Изменить смещение карты индекса, заданной через SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4199) — Отсоединить карту индекса от файлового дескриптора.
- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1818)
- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1704)
- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1332)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1337)
- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1342)
- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1347)
- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1592)
- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1613)
- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1602)
- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3164)
- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3169)
- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L2911)
- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3123)
- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3101)
- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3128)
- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3133)
- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3112)
- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3180)
- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3185)
- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3138)
- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3143)
- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3190)
- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3148)
- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3153)

<a id="example-capi_f288d7d026fe4d39"></a>
### Пример: `fs\lfs_crc`

Обновление CRC с начальным значением 0xffffffff байтами ASCII 123456789 с сохранением неинвертированного аккумулятора.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\littlefs\prepared\lfs_crc(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L71)

[Все группы операторов](../operators.ru.md)
