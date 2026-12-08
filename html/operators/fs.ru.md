# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `fs`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2044) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L9) | Переносимый доступ к файлам и каталогам, буферизация, блокировки и метаданные. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3305) | Каталоги платформы и доступ к файлам через интерфейс storage. |
| FatFs | [Справка](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L1243) | Реализация FAT поверх интерфейса блочного устройства приложения. |
| littlefs | [Справка](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2538) | Компактная файловая система, устойчивая к потере питания. |
| SPIFFS | [Справка](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3822) | Компактная файловая система для флеш-памяти с обработчиками доступа к памяти и файловыми дескрипторами приложения. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3748)

  Запрашивает оставшееся пространство в контейнере хранения.

  **Результат:** объем оставшегося пространства в byte.

  **Форма вызова [`SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3748):**

  ```lm2
  fs\sdl\GetStorageSpaceRemaining(input_storage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-412)

  Источник: [SDL_storage.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L627) · [SDL_storage.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9830a7767881e7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStorageSpaceRemaining](https://wiki.libsdl.org/SDL3/SDL_GetStorageSpaceRemaining) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4325)

  Запускает проверку целостности данной файловой системы.

  **Форма вызова [`SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4325):**

  ```lm2
  fs\spiffs\SPIFFS_check(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1147)

  Источник: [spiffs.h:601](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L601) · [spiffs.h:605](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_031d6b881f475947).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_check](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4337)

  Форматирует всю файловую систему. Все данные будут потеряны. Файловая система не должна быть смонтирована при вызове этого метода.

  **Форма вызова [`SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4337):**

  ```lm2
  fs\spiffs\SPIFFS_format(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-30)

  Источник: [spiffs.h:621](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L621) · [spiffs.h:634](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_dca7746b18558b3d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_format](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4314)

  Попытается освободить место для заданного количества byte в файловой системе путем перемещения страниц и стирания блоков. Если это физически невозможно, err_no будет установлен на SPIFFS_ERR_FULL. Если такое количество (или больше) свободного места уже есть, SPIFFS_gc автоматически вернется. Рекомендуется вызвать SPIFFS_info перед вызовом этого method, чтобы определить, какое количество byte нужно передать.

  **Форма вызова [`SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4314):**

  ```lm2
  fs\spiffs\SPIFFS_gc(input_fs input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1219)

  Источник: [spiffs.h:667](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L667) · [spiffs.h:684](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_0174057ca7a93fa8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_gc](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4245)

  Пытается найти блок, в котором удалено большинство или все страницы, и стереть этот блок, если он найден. Не заботится о выравнивании износа. Не перемещает страницы. Если parameter max_free_pages установлен на 0, будут выбраны только блоки только с удаленными страницами.

  **Форма вызова [`SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4245):**

  ```lm2
  fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1199)

  Источник: [spiffs.h:642](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L642) · [spiffs.h:665](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5c1f460d045df2e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_gc_quick](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L3970)

  Инициализирует динамические parameter файловой системы и монтирует файловую систему. Если SPIFFS_USE_MAGIC включен, монтирование может завершиться неудачно с SPIFFS_ERR_NOT_A_FS, если флэш-память не содержит распознаваемой файловой системы. В этом случае перед перемонтированием необходимо вызвать SPIFFS_format.

  **Форма вызова [`SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L3970):**

  ```lm2
  fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-71)

  Источник: [spiffs.h:376](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L376) · [spiffs.h:391](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_ba9e4ef8efb9bb83).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_mount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4353)

  Возвращает ненулевое значение, если spiffs смонтирован, или ноль, если он не смонтирован.

  **Форма вызова [`SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4353):**

  ```lm2
  fs\spiffs\SPIFFS_mounted(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-26)

  Источник: [spiffs.h:636](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L636) · [spiffs.h:640](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9f858b4a3277e95d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_mounted](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4391)

  Специальная function. Это принимает структуру конфигурации spiffs и возвращает количество блоков, в которых была отформатирована эта файловая система. Эта function полагается на то, что в данной структуре конфигурации правильно установлена следующая информация:

  **Форма вызова [`SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4391):**

  ```lm2
  fs\spiffs\SPIFFS_probe_fs(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-63)

  Источник: [spiffs.h:343](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L343) · [spiffs.h:373](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d2d4d784d9a22385).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_probe_fs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4368)

  Размонтирует файловую систему. Все file handle будут очищены от всех кэшированных записей и закрыты.

  **Форма вызова [`SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4368):**

  ```lm2
  fs\spiffs\SPIFFS_unmount(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-155)

  Источник: [spiffs.h:396](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L396) · [spiffs.h:401](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_bc3e2686f725ce0d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_unmount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4343)

  Распечатывает визуализацию файловой системы.

  **Форма вызова [`SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4343):**

  ```lm2
  fs\spiffs\SPIFFS_vis(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1430)

  Источник: [spiffs.h:796](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L796) · [spiffs.h:800](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9c3719bb0e0fe071).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_vis](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

- [`fs\disk_initialize`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd)

  Прототипы function управления дисками

  **Форма вызова `disk_initialize`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-65)

  Источник: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_294fd1e9db8023cd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500)

  **Форма вызова `disk_ioctl`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-202)

  Источник: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33) · [diskio.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f3e0a702e5211500).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3)

  **Форма вызова `disk_read`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-103)

  Источник: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31) · [diskio.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_53c49a3680375bd3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_status`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266)

  **Форма вызова `disk_status`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-27)

  Источник: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30) · [diskio.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0445fa7edc9e5266).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_write`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24)

  **Форма вызова `disk_write`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-153)

  Источник: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32) · [diskio.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_7de8397035465e24).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1787)

  Получить количество свободных кластеров на диске

  **Форма вызова [`f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1787):**

  ```lm2
  fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4944)

  Источник: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.c:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4947)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_161f538904957afb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1828)

  Получить метку тома

  **Форма вызова [`f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1828):**

  ```lm2
  fs\fatfs\f_getlabel(input_path input_label input_vsn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5507)

  Источник: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5509)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_eeab82ac7969cd42).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1858)

  Создайте том FAT.

  **Форма вызова [`f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1858):**

  ```lm2
  fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6048)

  Источник: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.c:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6052)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_3ba4962843481532).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1635)

  Подключить/отключить логический диск

  **Форма вызова [`f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1635):**

  ```lm2
  fs\fatfs\f_mount(input_fs input_path input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3744)

  Источник: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3745)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_3d0c9226b48a115f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1923)

  Установить метку тома

  **Форма вызова [`f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1923):**

  ```lm2
  fs\fatfs\f_setlabel(input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5608)

  Источник: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.c:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5609)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f44ffb14ab3399f1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2792)

  Отформатируйте блочное устройство с помощью Littlefs.

  **Форма вызова [`lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2792):**

  ```lm2
  fs\littlefs\lfs_format(input_lfs input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5980)

  Источник: [lfs.c:5978](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.c#L5978) · [lfs.h:477](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d121f19bace7d4eb).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_format](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484)

- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3073)

  Попробуйте любую работу по уборке

  **Форма вызова [`lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3073):**

  ```lm2
  fs\littlefs\lfs_fs_gc(input_lfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6497)

  Источник: [lfs.h:749](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L749) · [lfs.h:763](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_44fe64437205c7fa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_gc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2767)

  Увеличивает файловую систему до нового размера, обновляя суперблок новым количеством блоков.

  **Форма вызова [`lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2767):**

  ```lm2
  fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6513)

  Источник: [lfs.h:767](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L767) · [lfs.h:777](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_a00f8b023b4041c8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_grow](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)

- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3079)

  Попытайтесь сделать файловую систему согласованной и готовой к записи.

  **Форма вызова [`lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3079):**

  ```lm2
  fs\littlefs\lfs_fs_mkconsistent(input_lfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6481)

  Источник: [lfs.h:737](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L737) · [lfs.h:745](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_a1e4e1d35ef5a281).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_mkconsistent](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2754)

  Пройти через все блоки, используемые файловой системой.

  **Форма вызова [`lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2754):**

  ```lm2
  fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6465)

  Источник: [lfs.h:727](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L727) · [lfs.h:734](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d281d61542ee7c6e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_traverse](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)

- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2780)

  Попытки перенести предыдущую версию Littlefs

  **Форма вызова [`lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2780):**

  ```lm2
  fs\littlefs\lfs_migrate(input_lfs input_cfg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6529)

  Источник: [lfs.h:782](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L782) · [lfs.h:793](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_be348c9b5fab59dc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_migrate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)

- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2799)

  Крепится немного

  **Форма вызова [`lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2799):**

  ```lm2
  fs\littlefs\lfs_mount(input_lfs input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6010)

  Источник: [lfs.h:487](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L487) · [lfs.h:495](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_aced235de146b953).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_mount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)

- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3085)

  Размонтирует немногоfs

  **Форма вызова [`lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3085):**

  ```lm2
  fs\littlefs\lfs_unmount(input_lfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6039)

  Источник: [lfs.h:497](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L497) · [lfs.h:501](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d2935483c91c5e03).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_unmount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

<a id="purpose-paths"></a>
## Пути и имена файлов

Путь задаёт положение файла относительно текущего каталога, корня или выбранного хранилища. Получение системных путей и изменение имени выполняют через API соответствующей платформы.

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `newpath`, `oldpath`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Части пути, корень и добавляемый участок либо организация/приложение для системного каталога. Flags/style задают правила нормализации и синтаксис пути. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3725)

  Получите каталог, из которого было запущено приложение.

  **Результат:** абсолютный путь в UTF-8 encoding к каталогу данных приложения. NULL будет возвращен в случае ошибки или, если платформа не реализует эту функцию, вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3725):**

  ```lm2
  fs\sdl\GetBasePath()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_filesystem.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-487)

  Источник: [SDL_filesystem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L57) · [SDL_filesystem.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97652b340912f89b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetBasePath](https://wiki.libsdl.org/SDL3/SDL_GetBasePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3541)

  Получить информацию о пути к файловой системе.

  **Результат:** true в случае успеха или false, если файл не существует или произошел другой сбой; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3541):**

  ```lm2
  fs\sdl\GetPathInfo(input_path input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-130)

  Источник: [SDL_filesystem.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L456) · [SDL_filesystem.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36a89da1a90c489).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPathInfo](https://wiki.libsdl.org/SDL3/SDL_GetPathInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3431)

  Получите путь для пользователя и приложения, по которому можно записывать файлы.

  **Результат:** string UTF-8  каталога пользователя в нотации, зависящей от платформы. NULL, если возникла проблема (не удалось создать каталог и т. д.). Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3431):**

  ```lm2
  fs\sdl\GetPrefPath(input_org input_app)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-522)

  Источник: [SDL_filesystem.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L103) · [SDL_filesystem.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2af244a456a90e8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPrefPath](https://wiki.libsdl.org/SDL3/SDL_GetPrefPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3664)

  Получите информацию о пути к файловой системе в контейнере хранения.

  **Результат:** true в случае успеха или false, если файл не существует или произошел другой сбой; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3664):**

  ```lm2
  fs\sdl\GetStoragePathInfo(input_storage input_path input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-387)

  Источник: [SDL_storage.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L611) · [SDL_storage.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_781a7a4ec93efa1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStoragePathInfo](https://wiki.libsdl.org/SDL3/SDL_GetStoragePathInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3449)

  Удалить файл или пустой каталог.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3449):**

  ```lm2
  fs\sdl\RemovePath(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-28)

  Источник: [SDL_filesystem.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L371) · [SDL_filesystem.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7b76c5154df8fd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemovePath](https://wiki.libsdl.org/SDL3/SDL_RemovePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3563)

  Удалите файл или пустой каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3563):**

  ```lm2
  fs\sdl\RemoveStoragePath(input_storage input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-321)

  Источник: [SDL_storage.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L567) · [SDL_storage.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f839314b14c1b49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveStoragePath](https://wiki.libsdl.org/SDL3/SDL_RemoveStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3417)

  Переименуйте файл или каталог.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3417):**

  ```lm2
  fs\sdl\RenamePath(input_oldpath input_newpath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-36)

  Источник: [SDL_filesystem.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L387) · [SDL_filesystem.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_303d15e92f2a2e0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenamePath](https://wiki.libsdl.org/SDL3/SDL_RenamePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3606)

  Переименуйте файл или каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3606):**

  ```lm2
  fs\sdl\RenameStoragePath(input_storage input_oldpath input_newpath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-339)

  Источник: [SDL_storage.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L581) · [SDL_storage.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d60c14348e5b3d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenameStoragePath](https://wiki.libsdl.org/SDL3/SDL_RenameStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L744)

  Определите кодировку, используемую внутри function FilePath. Используйте apr_os_locale_encoding() и/или apr_os_default_encoding(), чтобы получить имя кодировки пути, если оно не UTF-8..

  **Форма вызова [`apr_filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L744):**

  ```lm2
  fs\apr\filepath_encoding(input_style input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/filepath.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-306) · [win32/filepath.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-993)

  Источник: [apr_file_info.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L412) · [apr_file_info.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b1a5a55affbcff30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L993)

  Вернуть путь к файлу по умолчанию (для относительных имен файлов)

  **Форма вызова [`apr_filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L993):**

  ```lm2
  fs\apr\filepath_get(input_path input_flags input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filesys.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=ru#line-67) · [os2/filesys.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=ru#line-109) · [filepath.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-37) · [win32/filesys.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=ru#line-173)

  Источник: [apr_file_info.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L386) · [apr_file_info.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f433b74409a52857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1031)

  Объединить список компонентов пути поиска в один путь поиска. string emtpy в исходном array игнорируются. разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

  **Форма вызова [`apr_filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1031):**

  ```lm2
  fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/filepath.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-299) · [win32/filepath.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-985)

  Источник: [apr_file_info.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L373) · [apr_file_info.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ffb64ba2016ab025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L775)

  Разделение пути поиска на отдельные компоненты. Пустые компоненты пути не становятся частью `pathelts.`. Разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

  **Форма вызова [`apr_filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L775):**

  ```lm2
  fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/filepath.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-292) · [win32/filepath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-978)

  Источник: [apr_file_info.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L360) · [apr_file_info.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9095b6d45911e65b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1015)

  Объедините дополнительный путь к файлу с ранее обработанным корневым путем, если задан flag APR_FILEPATH_TRUENAME, а путь добавления содержит подстановочные знаки ('*', '?') на платформах, которые не поддерживают такие символы в именах файлов, пути будут объединены, но код результата будет APR_EPATHWILD, и все последующие сегменты не будут отражать истинные имена файлов, включая подстановочные знаки и последующие сегменты.

  **Форма вызова [`apr_filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1015):**

  ```lm2
  fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/filepath.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-81) · [win32/filepath.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-352)

  Источник: [apr_file_info.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L341) · [apr_file_info.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d5706720145d03e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L354)

  Извлеките корневой путь из заданного пути к файлу при возврате, путь к файлу указывает на первый некорневой символ в данном пути к файлу. В простейшем примере при заданном пути к файлу "/foo" возвращается корневой путь "/", а путь к файлу указывает на "foo". Это гораздо сложнее на других платформах, которые канонизируют корневую форму до согласованного format с учетом flag APR_FILEPATH_TRUENAME, а также проверяют достоверность этого корня (например, что диск d:/ или сетевой ресурс //machine/foovol/). function возвращает APR_ERELATIVE, если путь к файлу не является корневым (ошибка), APR_EINCOMPLETE, если корневой путь неоднозначен (но потенциально законен, например, "/" в Windows является неполным, поскольку не указана буква диска), или APR_EBADPATH, если корень просто недействителен. APR_SUCCESS возвращается, если путь к файлу является абсолютным.

  **Форма вызова [`apr_filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L354):**

  ```lm2
  fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/filepath.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-64) · [win32/filepath.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-40)

  Источник: [apr_file_info.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L313) · [apr_file_info.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe4c4aa63578b8c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L406)

  Установите путь к файлу по умолчанию (для относительных имен файлов)

  **Форма вызова [`apr_filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L406):**

  ```lm2
  fs\apr\filepath_set(input_path input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filesys.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=ru#line-98) · [os2/filesys.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=ru#line-137) · [filepath.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-56) · [win32/filesys.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=ru#line-206)

  Источник: [apr_file_info.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L396) · [apr_file_info.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1ec7bf2314b39b02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-directories"></a>
## Каталоги и обход

Каталог можно создать, открыть для обхода или перечислить через обработчик. Сведения о записи читают до следующего шага, если выбранный интерфейс переиспользует свой буфер.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `dirname` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | Шаблон отбора, callback обхода и сведения о записи. Wanted выбирает поля метаданных; off задаёт позицию обхода, perm/mode — права создаваемого каталога. |

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3442)

  Создайте каталог и все отсутствующие родительские каталоги.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3442):**

  ```lm2
  fs\sdl\CreateDirectory(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-58)

  Источник: [SDL_filesystem.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L288) · [SDL_filesystem.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6836e2b5b1f093f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3555)

  Создайте каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3555):**

  ```lm2
  fs\sdl\CreateStorageDirectory(input_storage input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-286)

  Источник: [SDL_storage.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L524) · [SDL_storage.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_211db76e32ca46d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3476)

  Перечислите каталог с помощью callback.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3476):**

  ```lm2
  fs\sdl\EnumerateDirectory(input_path input_callback input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-119)

  Источник: [SDL_filesystem.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L346) · [SDL_filesystem.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_305bc1c363fa4943).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnumerateDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3581)

  Перечислите каталог в контейнере хранения с помощью callback.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3581):**

  ```lm2
  fs\sdl\EnumerateStorageDirectory(input_storage input_path input_callback input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-304)

  Источник: [SDL_storage.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L538) · [SDL_storage.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_831715042406bdf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnumerateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3736)

  Получите то, что система считает "current working directory.".

  **Результат:** string UTF-8  текущего рабочего каталога в нотации, зависящей от платформы. NULL, если есть проблемы. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3736):**

  ```lm2
  fs\sdl\GetCurrentDirectory()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [SDL_filesystem.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-537)

  Источник: [SDL_filesystem.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L508) · [SDL_filesystem.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6d6b69233691886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentDirectory](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3509)

  Перечислить дерево каталогов, отфильтрованное по шаблону, и вернуть список.

  **Результат:** array string в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3509):**

  ```lm2
  fs\sdl\GlobDirectory(input_path input_pattern input_flags input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-478)

  Источник: [SDL_filesystem.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L475) · [SDL_filesystem.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a7cbea0d7456677).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GlobDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628)

  Перечислить дерево каталогов, отфильтрованное по шаблону, и вернуть список.

  **Результат:** array string в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Вызывающая сторона должна передать возвращенный pointer на SDL_free, когда закончит с ним. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628):**

  ```lm2
  fs\sdl\GlobStorageDirectory(input_storage input_path input_pattern input_flags input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-434)

  Источник: [SDL_storage.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L640) · [SDL_storage.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea66b209feff787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GlobStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L3991)

  Открывает файл по указанной записи каталога. В целях оптимизации при обходе файловой системы с помощью SPIFFS_readdir обычному SPIFFS_open потребуется снова пройти через файловую систему, чтобы найти файл, в то время как SPIFFS_open_by_dirent уже знает, где находится файл.

  **Форма вызова [`SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L3991):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-290)

  Источник: [spiffs.h:422](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L422) · [spiffs.h:435](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_e73c615f884b2035).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open_by_dirent](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1042)

  закрыть указанный каталог.

  **Форма вызова [`apr_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1042):**

  ```lm2
  fs\apr\dir_close(input_thedir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-54) · [unix/dir.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-109) · [win32/dir.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-106)

  Источник: [apr_file_info.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L248) · [apr_file_info.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_520432253d0f410c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L262)

  Создайте новый каталог в файловой системе.

  **Форма вызова [`apr_dir_make`](../../docs/core_catalog/bindings/fs.lm2#L262):**

  ```lm2
  fs\apr\dir_make(input_path input_perm input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-133) · [unix/dir.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-297) · [win32/dir.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-289)

  Источник: [apr_file_io.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L895) · [apr_file_io.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d0740ae945ca9a98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L271)

  Создает новый каталог в файловой системе, но ведет себя как «mkdir -p». Создает промежуточные каталоги по мере необходимости. Об ошибке не будет сообщено, если PATH уже существует.

  **Форма вызова [`apr_dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L271):**

  ```lm2
  fs\apr\dir_make_recursive(input_path input_perm input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [dir_make_recurse.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir_make_recurse.c&lang=ru#line-63) · [unix/dir.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-310) · [win32/dir.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-342)

  Источник: [apr_file_io.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L904) · [apr_file_io.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L911)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9f33f97e584c1b1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L790)

  Откройте указанный каталог.

  **Форма вызова [`apr_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L790):**

  ```lm2
  fs\apr\dir_open(input_new_dir input_dirname input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-32) · [unix/dir.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-75) · [win32/dir.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-48)

  Источник: [apr_file_info.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L238) · [apr_file_info.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_58d3f8992031c0ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L668)

  Прочитайте следующую запись из указанного каталога. Никакой порядок прочитанных записей не гарантируется.

  **Форма вызова [`apr_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L668):**

  ```lm2
  fs\apr\dir_read(input_finfo input_wanted input_thedir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-71) · [unix/dir.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-142) · [win32/dir.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-112)

  Источник: [apr_file_info.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L254) · [apr_file_info.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4ed769e871310094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L419)

  Удалить каталог из файловой системы. Удаление используемого каталога (например, текущего рабочего каталога, или во время apr_dir_read, или с открытым файлом) не является переносимым.

  **Форма вызова [`apr_dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L419):**

  ```lm2
  fs\apr\dir_remove(input_path input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-140) · [unix/dir.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-343) · [win32/dir.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-381)

  Источник: [apr_file_io.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L915) · [apr_file_io.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_be557cc404fa2da8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1048)

  Перемотка каталога к первой записи.

  **Форма вызова [`apr_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1048):**

  ```lm2
  fs\apr\dir_rewind(input_thedir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/dir.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-126) · [unix/dir.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-291) · [win32/dir.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-274)

  Источник: [apr_file_info.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L270) · [apr_file_info.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8e52ae2a98e41d7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L380)

  Найдите существующий каталог, подходящий в качестве места временного хранения.

  **Форма вызова [`apr_temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L380):**

  ```lm2
  fs\apr\temp_dir_get(input_temp_dir input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [tempdir.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ftempdir.c&lang=ru#line-40)

  Источник: [apr_file_io.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L987) · [apr_file_io.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2fc657f8e04622e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1945)

  Изменить текущий каталог

  **Форма вызова [`f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1945):**

  ```lm2
  fs\fatfs\f_chdir(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4362)

  Источник: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4363)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f577d9c0633b09c8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1951)

  Изменить текущий диск

  **Форма вызова [`f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1951):**

  ```lm2
  fs\fatfs\f_chdrive(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4340)

  Источник: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.c:4341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4341)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_bd2f150a1217df5d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1607)

  Найти первый файл

  **Форма вызова [`f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1607):**

  ```lm2
  fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4880)

  Источник: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.c:4881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4881)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_8ec1ca3dd8b399b6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1583)

  Найти следующий файл

  **Форма вызова [`f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1583):**

  ```lm2
  fs\fatfs\f_findnext(input_dp input_fno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4855)

  Источник: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.c:4856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4856)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_b63876a51434d249).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1957)

  Создать подкаталог

  **Форма вызова [`f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1957):**

  ```lm2
  fs\fatfs\f_mkdir(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5181)

  Источник: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.c:5182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5182)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_749028598b9b9a9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2812)

  Закрыть каталог

  **Форма вызова [`lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2812):**

  ```lm2
  fs\littlefs\lfs_dir_close(input_lfs input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6365)

  Источник: [lfs.h:676](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L676) · [lfs.h:680](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_888448bad9b79919).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2846)

  Открыть каталог

  **Форма вызова [`lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2846):**

  ```lm2
  fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6350)

  Источник: [lfs.h:670](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L670) · [lfs.h:674](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d228af52ecc9100b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2876)

  Прочитать запись в каталоге

  **Форма вызова [`lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2876):**

  ```lm2
  fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6379)

  Источник: [lfs.h:682](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L682) · [lfs.h:687](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_45e9f601871c8e69).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)

- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2819)

  Измените положение каталога на начало каталога

  **Форма вызова [`lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2819):**

  ```lm2
  fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6423)

  Источник: [lfs.h:705](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L705) · [lfs.h:708](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6ee038a45fe40691).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2861)

  Изменить положение каталога

  **Форма вызова [`lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2861):**

  ```lm2
  fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6394)

  Источник: [lfs.h:689](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L689) · [lfs.h:695](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_83d833cf91e17ead).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)

- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2831)

  Вернуть позицию каталога

  **Форма вызова [`lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2831):**

  ```lm2
  fs\littlefs\lfs_dir_tell(input_lfs input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6409)

  Источник: [lfs.h:697](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L697) · [lfs.h:703](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_da313469df66e007).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2649)

  Создать каталог

  **Форма вызова [`lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2649):**

  ```lm2
  fs\littlefs\lfs_mkdir(input_lfs input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6335)

  Источник: [lfs.h:664](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L664) · [lfs.h:667](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6236ae4923d8b151).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_mkdir](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

<a id="purpose-handles"></a>
## Открытие и закрытие

Открытие связывает путь, режим доступа и дескриптор. Файл, каталог и объект storage имеют разные типы и операции закрытия; перед закрытием завершают зависимые чтения и записи.

### Потоки стандартного ввода-вывода и pipes

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Концы pipe, режим ожидания и выбранный стандартный поток. Пулы памяти задают время жизни дескрипторов APR. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L248)

  Создайте именованный канал.

  **Форма вызова [`apr_file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L248):**

  ```lm2
  fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-232) · [os2/pipe.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-166) · [unix/pipe.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-280) · [win32/pipe.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-228)

  Источник: [apr_file_io.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L760) · [apr_file_io.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62db23e9835d74ca).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L806)

  открыть стандартную ошибку в виде pointer файла APR с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L806):**

  ```lm2
  fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-225) · [unix/open.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-333) · [win32/open.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-679)

  Источник: [apr_file_io.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L373) · [apr_file_io.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_60246772f8fee89f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L815)

  откройте стандартный ввод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L815):**

  ```lm2
  fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-245) · [unix/open.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-351) · [win32/open.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-717)

  Источник: [apr_file_io.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L415) · [apr_file_io.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e9c73078a15e3a1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L824)

  откройте стандартный вывод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L824):**

  ```lm2
  fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-235) · [unix/open.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-342) · [win32/open.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-698)

  Источник: [apr_file_io.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L394) · [apr_file_io.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4690aacf9a0e88a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L886)

  Открыть стандартную ошибку как pointer файла apr. Единственная причина существования function apr_file_open_std* заключается в том, что в Windows не всегда есть stderr/out/in. Обычно это проблема новых версий Windows и служб.

  **Форма вызова [`apr_file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L886):**

  ```lm2
  fs\apr\file_open_stderr(input_thefile input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-255) · [unix/open.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-360) · [win32/open.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-736)

  Источник: [apr_file_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L335) · [apr_file_io.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_31b5660a33f5ad6b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L893)

  откройте стандартный ввод как pointer файла apr. См. примечания к apr_file_open_stderr().

  **Форма вызова [`apr_file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L893):**

  ```lm2
  fs\apr\file_open_stdin(input_thefile input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-267) · [unix/open.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-372) · [win32/open.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-746)

  Источник: [apr_file_io.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L363) · [apr_file_io.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9ad779bc6b9d0370).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L900)

  откройте стандартный вывод как pointer файла apr. См. примечания к apr_file_open_stderr().

  **Форма вызова [`apr_file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L900):**

  ```lm2
  fs\apr\file_open_stdout(input_thefile input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-261) · [unix/open.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-366) · [win32/open.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-741)

  Источник: [apr_file_io.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L353) · [apr_file_io.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fb0dab6eaaeb4e6c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L978)

  Создайте анонимный канал. По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение.

  **Форма вызова [`apr_file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L978):**

  ```lm2
  fs\apr\file_pipe_create(input_in input_out input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-197) · [os2/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-127) · [unix/pipe.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-244) · [win32/pipe.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-66)

  Источник: [apr_file_io.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L691) · [apr_file_io.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7a96ecbcbc374075).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L938)

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение. Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

  **Форма вызова [`apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L938):**

  ```lm2
  fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-202) · [os2/pipe.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-134) · [unix/pipe.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-250) · [win32/pipe.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-74)

  Источник: [apr_file_io.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L708) · [apr_file_io.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cc8a7d22733b4991).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L960)

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout, помещая каждую сторону канала в отдельный пул. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение. Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

  **Форма вызова [`apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L960):**

  ```lm2
  fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-218) · [os2/pipe.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-149) · [unix/pipe.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-266) · [win32/pipe.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-82)

  Источник: [apr_file_io.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L733) · [apr_file_io.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0901a5455c854fd6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2182)

  **Форма вызова [`gb_file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2182):**

  ```lm2
  fs\gb\file_get_standard(input_std)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7823) · [gb.h:7873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7873)

  Источник: [gb.h:2020](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8680cfcf445858e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_get_standard](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

### Объекты storage и системные каталоги

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | Параметры SDL storage, реализация интерфейса и её userdata. Org/app выбирают пользовательский каталог, folder — один из системных каталогов. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3761)

  Закрывает и освобождает контейнер для хранения.

  **Результат:** true, если контейнер был освобожден без ошибок, в противном случае — false; вызовите SDL_GetError() для получения дополнительной информации. Даже если function вернет ошибку, данные контейнера будут освобождены; ошибка носит исключительно информационный характер.

  **Форма вызова [`SDL_CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3761):**

  ```lm2
  fs\sdl\CloseStorage(input_storage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-204)

  Источник: [SDL_storage.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L434) · [SDL_storage.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f851946feb817339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseStorage](https://wiki.libsdl.org/SDL3/SDL_CloseStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3335)

  Находит наиболее подходящую папку пользователя для конкретной цели.

  **Результат:** либо string C с нулевым завершением, содержащая полный путь к папке, либо NULL, если произошла ошибка.

  **Форма вызова [`SDL_GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3335):**

  ```lm2
  fs\sdl\GetUserFolder(input_folder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-498)

  Источник: [SDL_filesystem.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L211) · [SDL_filesystem.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccbd93bc0c53f339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetUserFolder](https://wiki.libsdl.org/SDL3/SDL_GetUserFolder) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3460)

  Открывает контейнер для хранения локальной файловой системы.

  **Результат:** контейнер хранения файловой системы в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3460):**

  ```lm2
  fs\sdl\OpenFileStorage(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-177)

  Источник: [SDL_storage.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L381) · [SDL_storage.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56af0fa2cf883a5a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenFileStorage](https://wiki.libsdl.org/SDL3/SDL_OpenFileStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3713)

  Открывает контейнер, используя интерфейс storage, предоставленный клиентом.

  **Результат:** контейнер хранения в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3713):**

  ```lm2
  fs\sdl\OpenStorage(input_iface input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-182)

  Источник: [SDL_storage.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L405) · [SDL_storage.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da91d02b23e15b1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenStorage](https://wiki.libsdl.org/SDL3/SDL_OpenStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3490)

  Открывает контейнер файловой системы приложения, доступный read-only.

  **Результат:** контейнер для хранения титров в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3490):**

  ```lm2
  fs\sdl\OpenTitleStorage(input_override input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-89)

  Источник: [SDL_storage.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L334) · [SDL_storage.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_141aba106bb0a091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenTitleStorage](https://wiki.libsdl.org/SDL3/SDL_OpenTitleStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3525)

  Открывает контейнер для уникальной файловой системы пользователя для чтения/записи.

  **Результат:** контейнер пользовательского storage в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3525):**

  ```lm2
  fs\sdl\OpenUserStorage(input_org input_app input_props)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-133)

  Источник: [SDL_storage.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L355) · [SDL_storage.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c73bd0d00f7320bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenUserStorage](https://wiki.libsdl.org/SDL3/SDL_OpenUserStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Открытие, создание, закрытие и копирование дескриптора

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filename`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Режим открытия/права, исходный и новый дескриптор при dup, шаблон временного имени и конфигурация файлового буфера. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4022)

  Закрывает дескриптор файла. Если есть ожидающие операции записи, они завершаются перед закрытием.

  **Форма вызова [`SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4022):**

  ```lm2
  fs\spiffs\SPIFFS_close(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-894)

  Источник: [spiffs.h:531](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L531) · [spiffs.h:536](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_173f1b6ea97c8787).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_close](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4379)

  Закрывает stream каталога

  **Форма вызова [`SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4379):**

  ```lm2
  fs\spiffs\SPIFFS_closedir(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1140)

  Источник: [spiffs.h:587](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L587) · [spiffs.h:591](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d1d0605692f34462).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_closedir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L3942)

  Создает новый файл.

  **Форма вызова [`SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L3942):**

  ```lm2
  fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-184)

  Источник: [spiffs.h:403](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L403) · [spiffs.h:409](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_3b805087fd28709b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_creat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3927)

  Открывает/создает файл.

  **Форма вызова [`SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3927):**

  ```lm2
  fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-209)

  Источник: [spiffs.h:411](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L411) · [spiffs.h:420](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_7828c9983e54fee1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4230)

  Открывает файл по заданному index страницы. В целях оптимизации файл открывается путем прямого указания index страницы во флэш-памяти spi. Если index страницы не указывает на заголовок файла, возвращается SPIFFS_ERR_NOT_A_FILE.

  **Форма вызова [`SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4230):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-323)

  Источник: [spiffs.h:437](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L437) · [spiffs.h:451](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_6b5a3d4c7e487728).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open_by_page](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3894)

  Открывает stream каталога, соответствующий данному имени. stream располагается в первой записи каталога. В водородных сборках argument имени игнорируется, поскольку водородные сборки всегда соответствуют плоской файловой structure — без каталогов.

  **Форма вызова [`SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3894):**

  ```lm2
  fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1045)

  Источник: [spiffs.h:576](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L576) · [spiffs.h:585](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9455808d5c3552c4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_opendir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L1070)

  Закройте указанный файл.

  **Форма вызова [`apr_file_close`](../../docs/core_catalog/bindings/fs.lm2#L1070):**

  ```lm2
  fs\apr\file_close(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-122) · [unix/open.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-253) · [win32/open.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-493)

  Источник: [apr_file_io.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L254) · [apr_file_io.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4fc11637ae78cc36).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L861)

  Дублируйте указанный file descriptor. *new_file должен указывать на действительный apr_file_t или указывать на NULL.

  **Форма вызова [`apr_file_dup`](../../docs/core_catalog/bindings/fs.lm2#L861):**

  ```lm2
  fs\apr\file_dup(input_new_file input_old_file input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/filedup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-66) · [unix/filedup.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-128) · [win32/filedup.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-26)

  Источник: [apr_file_io.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L617) · [apr_file_io.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c0b7800318bdd098).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L593)

  Дублируйте указанный file descriptor и закройте исходный new_file, который должен указывать на действительный apr_file_t. Это не может быть NULL.

  **Форма вызова [`apr_file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L593):**

  ```lm2
  fs\apr\file_dup2(input_new_file input_old_file input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/filedup.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-78) · [unix/filedup.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-134) · [win32/filedup.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-69)

  Источник: [apr_file_io.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L628) · [apr_file_io.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec633c45883679ca).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L918)

  Открыть временный файл

  **Форма вызова [`apr_file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L918):**

  ```lm2
  fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/mktemp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fmktemp.c&lang=ru#line-26) · [unix/mktemp.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fmktemp.c&lang=ru#line-176)

  Источник: [apr_file_io.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L966) · [apr_file_io.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d52131b97f4ac852).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L846)

  Откройте указанный файл. #APR_FOPEN_READ открыт для чтения #APR_FOPEN_WRITE открыт для записи #APR_FOPEN_CREATE создать файл, если его нет #APR_FOPEN_APPEND ptr файла устанавливается на конец перед всеми операциями записи #APR_FOPEN_TRUNCATE установить длину в ноль, если файл существует #APR_FOPEN_BINARY не текстовый файл #APR_FOPEN_BUFFERED буферизируйте данные. По умолчанию — без буферизации #APR_FOPEN_EXCL возвращает ошибку, если #APR_FOPEN_CREATE и файл существует #APR_FOPEN_DELONCLOSE удалить файл после закрытия #APR_FOPEN_XTHREAD Платформо-зависимый тег для открытия файла для использования в нескольких thread #APR_FOPEN_SHARELOCK Платформо-зависимая поддержка для блокировки чтения/записи более высокого уровня для поддержки записи между процессом/машинами #APR_FOPEN_NOCLEANUP Не регистрировать очистку с пулом, переданным в argument `pool` (см. ниже). #APR_FOPEN_SENDFILE_ENABLED Открыть с соответствующей семантикой платформы для операции отправки файла. Только рекомендация, apr_socket_sendfile не проверяет этот flag #APR_FOPEN_LARGEFILE flag зависимости от платформы для включения поддержки больших файлов, см. предупреждение ниже #APR_FOPEN_SPARSE flag зависимости от платформы для включения поддержки разреженных файлов, см. предупреждение ниже #APR_FOPEN_NONBLOCK flag зависимости от платформы для включения неблокирующего файла io Если параметр #APR_FPROT_OS_DEFAULT и файл создается, соответствующий будут использоваться разрешения по умолчанию. По умолчанию возвращаемый file descriptor не будет наследоваться дочерними процессами, созданными apr_proc_create(). Это можно изменить с помощью apr_file_inherit_set().

  **Форма вызова [`apr_file_open`](../../docs/core_catalog/bindings/fs.lm2#L846):**

  ```lm2
  fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-33) · [unix/open.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-90) · [win32/open.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-321)

  Источник: [apr_file_io.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L212) · [apr_file_io.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d1827ef6050e00ff).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L1900)

  Закрыть открытый файловый object

  **Форма вызова [`f_close`](../../docs/core_catalog/bindings/fs.lm2#L1900):**

  ```lm2
  fs\fatfs\f_close(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4304)

  Источник: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.c:4305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4305)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_40d9de916f340e83).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1889)

  Закрыть открытый каталог

  **Форма вызова [`f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1889):**

  ```lm2
  fs\fatfs\f_closedir(input_dp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4786)

  Источник: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.c:4787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_1ba4f53c16859693).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L1729)

  Открыть или создать файл

  **Форма вызова [`f_open`](../../docs/core_catalog/bindings/fs.lm2#L1729):**

  ```lm2
  fs\fatfs\f_open(input_fp input_path input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3804)

  Источник: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.c:3805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3805)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_9e5d0e73fde725df).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1620)

  Открыть каталог

  **Форма вызова [`f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1620):**

  ```lm2
  fs\fatfs\f_opendir(input_dp input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4724)

  Источник: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.c:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_8f202c6ecdab47c7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L2456)

  **Форма вызова [`gb_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2456):**

  ```lm2
  fs\gb\file_close(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7714)

  Источник: [gb.h:2034](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8d2ef6134158117).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_close](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L2262)

  **Форма вызова [`gb_file_create`](../../docs/core_catalog/bindings/fs.lm2#L2262):**

  ```lm2
  fs\gb\file_create(input_file input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7794)

  Источник: [gb.h:2022](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_03e369028914cfcf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_create](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L2268)

  **Форма вызова [`gb_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2268):**

  ```lm2
  fs\gb\file_open(input_file input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7799)

  Источник: [gb.h:2023](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_02cce8b6e229675f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_open](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2346)

  **Форма вызова [`gb_file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2346):**

  ```lm2
  fs\gb\file_open_mode(input_file input_mode input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7701)

  Источник: [gb.h:2024](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b59661983b80b74f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_open_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2889)

  Закрыть файл

  **Форма вызова [`lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2889):**

  ```lm2
  fs\littlefs\lfs_file_close(input_lfs input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6187)

  Источник: [lfs.h:596](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L596) · [lfs.h:602](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fac298f7bfa02e40).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2939)

  Открыть файл

  **Форма вызова [`lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2939):**

  ```lm2
  fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6150)

  Источник: [lfs.h:569](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L569) · [lfs.h:575](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_690940a9fd865800).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)

- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2958)

  Открыть файл с дополнительной конфигурацией

  **Форма вызова [`lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2958):**

  ```lm2
  fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6167)

  Источник: [lfs.h:582](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L582) · [lfs.h:592](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6e8b268b535e49a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_opencfg](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)

### Буферы, свойства и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `fname`, `filename`, `from_path`, `to_path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | Буферизация и пользовательские данные файла, callback очистки/события, права и маска изменяемых атрибутов. Offset/bytes задают перемещение позиции. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4076)

  Регистрирует callback, которая отслеживает операции с заголовками файлов. Обратите внимание, что этот callback вызывается из внутренних механизмов spiffs. Любые операции с фактической файловой системой, из которой выполняется callback в этом callback, наверняка все испортят - не делайте этого. Это можно использовать для отслеживания местонахождения файлов и их перемещения во время garbage collection, что, в свою очередь, можно использовать для построения таблиц местоположений в оперативной памяти. При использовании совместно с SPIFFS_open_by_page это может повысить производительность при открытии большого количества файлов. Должен быть вызван после монтирования.

  **Форма вызова [`SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4076):**

  ```lm2
  fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1286)

  Источник: [spiffs.h:700](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L700) · [spiffs.h:714](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_f1174040a3d05cbb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_set_file_callback_func](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L307)

  Добавить указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости. Обратите внимание, что расширенные разрешения файловой системы, такие как списки ACL, не дублируются этим API. Целевые разрешения (включая дублирование разрешений исходного файла) назначаются только в том случае, если целевой файл еще не существует.

  **Форма вызова [`apr_file_append`](../../docs/core_catalog/bindings/fs.lm2#L307):**

  ```lm2
  fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [copy.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=ru#line-110)

  Источник: [apr_file_io.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L308) · [apr_file_io.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_81ded4b79e7ab9c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L220)

  Установить атрибуты указанного файла. #APR_FILE_ATTR_READONLY — сделать файл доступным только для чтения. #APR_FILE_ATTR_EXECUTABLE — сделать файл исполняемым. #APR_FILE_ATTR_HIDDEN — сделать файл скрытым. Эту function следует использовать вместо явного манипулирования разрешениями файла, поскольку операции по предоставлению этих атрибутов зависят от платформы и могут включать в себя нечто большее, чем просто установку bit разрешений.

  **Форма вызова [`apr_file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L220):**

  ```lm2
  fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filestat.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-141) · [os2/filestat.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-180) · [unix/filestat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-184) · [win32/filestat.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-796)

  Источник: [apr_file_io.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L862) · [apr_file_io.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b082afbc4ce7eb92).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L623)

  Дать указанному file handle apr новый buffer. Можно добавить buffer к ранее небуферизованным file handle, flag #APR_FOPEN_BUFFERED будет добавлен к flag file handle. Аналогично, с argument buffer=NULL и bufsize=0 можно сделать ранее буферизованный file handle небуферизованным.

  **Форма вызова [`apr_file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L623):**

  ```lm2
  fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=ru#line-20) · [unix/buffer.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=ru#line-21) · [win32/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=ru#line-20)

  Источник: [apr_file_io.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L655) · [apr_file_io.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac9e30e222cf1ef1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L759)

  Возвращает данные, связанные с текущим файлом.

  **Форма вызова [`apr_file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L759):**

  ```lm2
  fs\apr\file_data_get(input_data input_key input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fileacc.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-108)

  Источник: [apr_file_io.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L816) · [apr_file_io.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9492d6c0968a0290).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L559)

  Установите данные, связанные с текущим файлом.

  **Форма вызова [`apr_file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L559):**

  ```lm2
  fs\apr\file_data_set(input_file input_data input_key input_cleanup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fileacc.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-114)

  Источник: [apr_file_io.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L825) · [apr_file_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1b34cac6d3ac8dda).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1060)

  Получите flag, которые были переданы в apr_file_open() при открытии файла.

  **Результат:** apr_int32_t flag

  **Форма вызова [`apr_file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1060):**

  ```lm2
  fs\apr\file_flags_get(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fileacc.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-29)

  Источник: [apr_file_io.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L943) · [apr_file_io.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1046752e221e8a0b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L367)

  вернуть имя текущего файла.

  **Форма вызова [`apr_file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L367):**

  ```lm2
  fs\apr\file_name_get(input_new_path input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fileacc.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-22)

  Источник: [apr_file_io.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L808) · [apr_file_io.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L813)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5bd3395cb8ed3871).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L233)

  установить bit разрешения указанного файла.

  **Форма вызова [`apr_file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L233):**

  ```lm2
  fs\apr\file_perms_set(input_fname input_perms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filestat.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-131) · [os2/filestat.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-128) · [unix/filestat.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-174) · [win32/filestat.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-567)

  Источник: [apr_file_io.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L847) · [apr_file_io.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57f929965ebd4766).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L871)

  Переместить указанный file descriptor в новый пул. В отличие от apr_file_dup2(), эта function не выполняет операцию OS dup() над базовым descriptor; он просто перемещает оболочку descriptor apr_file_t в новый пул. Новый пул не обязательно должен быть предком пула old_file. После вызова этой function old_file использовать нельзя.

  **Форма вызова [`apr_file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L871):**

  ```lm2
  fs\apr\file_setaside(input_new_file input_old_file input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/filedup.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-85) · [unix/filedup.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-140) · [win32/filedup.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-189)

  Источник: [apr_file_io.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L640) · [apr_file_io.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_27b8c0e3e4ff41ed).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L453)

  Усечь длину файла до указанного offset. offset файла для чтения/записи изменяется на offset.

  **Форма вызова [`apr_file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L453):**

  ```lm2
  fs\apr\file_trunc(input_fp input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/seek.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=ru#line-107) · [unix/seek.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=ru#line-99) · [win32/seek.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=ru#line-157)

  Источник: [apr_file_io.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L935) · [apr_file_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c74c947e0c5d767e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1531)

  Разделите физический диск на несколько разделов

  **Форма вызова [`f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1531):**

  ```lm2
  fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6554)

  Источник: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.c:6555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_ac57f737ccf36558).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1424)

  Установить текущую кодовую страницу

  **Форма вызова [`f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1424):**

  ```lm2
  fs\fatfs\f_setcp(input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:7232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7232)

  Источник: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.c:7233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7233)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_162b2d1a5b8bec64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2484)

  **Форма вызова [`gb_file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2484):**

  ```lm2
  fs\gb\file_free_contents(input_fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8063)

  Источник: [gb.h:2053](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_761b154322dc8fd6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_free_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2438)

  **Форма вызова [`gb_file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2438):**

  ```lm2
  fs\gb\file_has_changed(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7806)

  Источник: [gb.h:2040](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dee8d3e8285f6394).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_has_changed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L2064)

  **Форма вызова [`gb_file_move`](../../docs/core_catalog/bindings/fs.lm2#L2064):**

  ```lm2
  fs\gb\file_move(input_existing_filename input_new_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7950) · [gb.h:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8018)

  Источник: [gb.h:2060](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_474004d76d4a09e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_move](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L2447)

  **Форма вызова [`gb_file_name`](../../docs/core_catalog/bindings/fs.lm2#L2447):**

  ```lm2
  fs\gb\file_name(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7804)

  Источник: [gb.h:2038](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ec3d9848c7b259b0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L2332)

  **Форма вызова [`gb_file_new`](../../docs/core_catalog/bindings/fs.lm2#L2332):**

  ```lm2
  fs\gb\file_new(input_file input_fd input_ops input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7684)

  Источник: [gb.h:2025](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c4b9bf1c4e91af21).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_new](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2358)

  **Форма вызова [`gb_file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2358):**

  ```lm2
  fs\gb\file_skip(input_file input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7777)

  Источник: [gb.h:2032](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6e2ddd6689a36a24).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_skip](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

<a id="purpose-reading"></a>
## Чтение и позиционирование

При чтении учитывают фактическое число полученных байтов: оно может быть меньше запрошенного. Позиционирование меняет текущую позицию файла; конец файла и ошибку проверяют по контракту выбранного API.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Буфер назначения и запрошенное число байтов. Bytes_read/br или счётчик API принимает фактически прочитанный объём, который может быть меньше запроса. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Смещение и основание seek, либо место для одного символа. Zero_terminate выбирает добавление NUL в соответствующем варианте чтения строки. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3698)

  Синхронно прочитать файл из контейнера хранения в buffer, предоставленный клиентом.

  **Результат:** true, если файл был прочитан, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3698):**

  ```lm2
  fs\sdl\ReadStorageFile(input_storage input_path input_destination input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-244)

  Источник: [SDL_storage.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L483) · [SDL_storage.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa12b3b3e250ad1a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadStorageFile](https://wiki.libsdl.org/SDL3/SDL_ReadStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3768)

  Проверяет, готов ли контейнер для хранения к использованию.

  **Результат:** true, если контейнер готов, и false в противном случае.

  **Форма вызова [`SDL_StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3768):**

  ```lm2
  fs\sdl\StorageReady(input_storage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-217)

  Источник: [SDL_storage.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L452) · [SDL_storage.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6408e5f648424621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StorageReady](https://wiki.libsdl.org/SDL3/SDL_StorageReady) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4029)

  Проверьте, достиг ли EOF.

  **Форма вызова [`SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4029):**

  ```lm2
  fs\spiffs\SPIFFS_eof(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1238)

  Источник: [spiffs.h:686](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L686) · [spiffs.h:691](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cb9acf17835425ae).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_eof](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4179)

  Перемещает offset файла чтения/записи. Результирующее offset возвращается или отрицательное в случае ошибки. Таким образом, lseek(fs, fd, 0, SPIFFS_SEEK_CUR)  вернет текущее offset.

  **Форма вызова [`SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4179):**

  ```lm2
  fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-599)

  Источник: [spiffs.h:473](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L473) · [spiffs.h:483](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5cc8653fdc3557d3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_lseek](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4109)

  Читает из заданного дескриптора файла.

  **Результат:** количество прочитанных byte или -1 в случае ошибки

  **Форма вызова [`SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4109):**

  ```lm2
  fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-424)

  Источник: [spiffs.h:453](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L453) · [spiffs.h:461](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5066c634cb8c45e1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_read](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3834)

  Считывает каталог в заданную структуру spifs_dirent.

  **Результат:** null, если ошибка или конец stream, иначе возвращается указанный адрес

  **Форма вызова [`SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3834):**

  ```lm2
  fs\spiffs\SPIFFS_readdir(input_d input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1103)

  Источник: [spiffs.h:593](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L593) · [spiffs.h:599](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_b4ad350957b1335f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_readdir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4060)

  Получить позицию в файле.

  **Форма вызова [`SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4060):**

  ```lm2
  fs\spiffs\SPIFFS_tell(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1262)

  Источник: [spiffs.h:693](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L693) · [spiffs.h:698](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_fd1061728c57b3a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_tell](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1080)

  Мы находимся в конце файла. Возвращает #APR_EOF, если мы находимся в конце файла, в противном случае — #APR_SUCCESS.

  **Форма вызова [`apr_file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1080):**

  ```lm2
  fs\apr\file_eof(input_fptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-216) · [unix/open.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-325) · [win32/open.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-671)

  Источник: [apr_file_io.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L328) · [apr_file_io.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac8f030924868b5c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L730)

  Прочитать символ из указанного файла.

  **Форма вызова [`apr_file_getc`](../../docs/core_catalog/bindings/fs.lm2#L730):**

  ```lm2
  fs\apr\file_getc(input_ch input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-249) · [unix/readwrite.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-301) · [win32/readwrite.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-557)

  Источник: [apr_file_io.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L567) · [apr_file_io.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_19695abc2f106907).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L717)

  Прочитать строку из указанного файла. buffer будет завершен NUL, если в нем сохранены какие-либо символы. Новая строка в конце строки не будет удалена.

  **Форма вызова [`apr_file_gets`](../../docs/core_catalog/bindings/fs.lm2#L717):**

  ```lm2
  fs\apr\file_gets(input_str input_len input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-317) · [unix/readwrite.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-413) · [win32/readwrite.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-583)

  Источник: [apr_file_io.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L581) · [apr_file_io.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d47bd9b96bb6d82a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L577)

  Считать данные из указанного файла. apr_file_read() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, считываются все доступные данные. Третий argument изменен, чтобы отразить количество прочитанных byte. Если char был возвращен в stream через ungetc, это будет первый возвращенный символ.

  **Форма вызова [`apr_file_read`](../../docs/core_catalog/bindings/fs.lm2#L577):**

  ```lm2
  fs\apr\file_read(input_thefile input_buf input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-27) · [unix/readwrite.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-85) · [win32/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-227)

  Источник: [apr_file_io.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L436) · [apr_file_io.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7316e6875aa50689).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L542)

  Считайте данные из указанного файла, гарантируя, что buffer заполнен перед возвратом. apr_file_read_full() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, процесс/поток будет заблокирован до тех пор, пока они не станут доступны или не будет достигнут EOF. Если char был возвращен в поток через ungetc, это будет первый возвращенный символ.

  **Форма вызова [`apr_file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L542):**

  ```lm2
  fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fullrw.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-20)

  Источник: [apr_file_io.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L493) · [apr_file_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df6e4d6aaea5281c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L470)

  Переместить offset файла чтения/записи на указанный byte внутри файла. #APR_SET — установить offset на offset #APR_CUR — добавить offset к текущей позиции #APR_END — добавить offset к текущему размеру файла Третий argument изменяется и становится offset, на которое фактически переместился pointer.

  **Форма вызова [`apr_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L470):**

  ```lm2
  fs\apr\file_seek(input_thefile input_where input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/seek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=ru#line-56) · [unix/seek.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=ru#line-52) · [win32/seek.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=ru#line-72)

  Источник: [apr_file_io.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L676) · [apr_file_io.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12cbfb044421a2ec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L200)

  Поместите символ обратно в указанный stream.

  **Форма вызова [`apr_file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L200):**

  ```lm2
  fs\apr\file_ungetc(input_ch input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-242) · [unix/readwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-295) · [win32/readwrite.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-551)

  Источник: [apr_file_io.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L574) · [apr_file_io.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_077f3893eb90d63e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1742)

  Получить текущий каталог

  **Форма вызова [`f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1742):**

  ```lm2
  fs\fatfs\f_getcwd(input_buff input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4424)

  Источник: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.c:4425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4425)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_7191cb83e00d0cab).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1757)

  Получить string из файла

  **Форма вызова [`f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1757):**

  ```lm2
  fs\fatfs\f_gets(input_buff input_len input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6594)

  Источник: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.c:6595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6595)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0f9485a2f0b0de64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1648)

  Переместить pointer файла файлового object

  **Форма вызова [`f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1648):**

  ```lm2
  fs\fatfs\f_lseek(input_fp input_ofs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4560)

  Источник: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.c:4561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4561)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_52fdb19ad85e85a2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L1714)

  Чтение данных из файла

  **Форма вызова [`f_read`](../../docs/core_catalog/bindings/fs.lm2#L1714):**

  ```lm2
  fs\fatfs\f_read(input_fp input_buff input_btr input_br)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4001)

  Источник: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4005)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_59fbb6e1ff4223b9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1590)

  Чтение элемента каталога

  **Форма вызова [`f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1590):**

  ```lm2
  fs\fatfs\f_readdir(input_dp input_fno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4816)

  Источник: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.c:4817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4817)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_4d5f0efef7654c48).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L2394)

  **Форма вызова [`gb_file_read`](../../docs/core_catalog/bindings/fs.lm2#L2394):**

  ```lm2
  fs\gb\file_read(input_file input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7790)

  Источник: [gb.h:2035](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_144a5a6b55ac0d77).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2410)

  **Форма вызова [`gb_file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2410):**

  ```lm2
  fs\gb\file_read_at(input_file input_buffer input_size input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7754)

  Источник: [gb.h:2028](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6df142cd4568c230).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2428)

  **Форма вызова [`gb_file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2428):**

  ```lm2
  fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7743)

  Источник: [gb.h:2026](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4266d094b7a15631).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2250)

  **Форма вызова [`gb_file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2250):**

  ```lm2
  fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:8040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8040)

  Источник: [gb.h:2052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_116d1014a0058092).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_read_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2369)

  **Форма вызова [`gb_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2369):**

  ```lm2
  fs\gb\file_seek(input_file input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7762)

  Источник: [gb.h:2030](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_50077bcd4d58b0e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_seek](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2465)

  **Форма вызова [`gb_file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2465):**

  ```lm2
  fs\gb\file_seek_to_end(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7769)

  Источник: [gb.h:2031](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0aaf7e7296ef4ae3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_seek_to_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2475)

  **Форма вызова [`gb_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2475):**

  ```lm2
  fs\gb\file_tell(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7784)

  Источник: [gb.h:2033](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bc5e55abee7354fd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_tell](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3024)

  Чтение данных из файла

  **Форма вызова [`lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3024):**

  ```lm2
  fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6219)

  Источник: [lfs.h:610](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L610) · [lfs.h:614](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_10fd33f8982a93bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)

- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2896)

  Измените положение файла на начало файла

  **Форма вызова [`lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2896):**

  ```lm2
  fs\littlefs\lfs_file_rewind(input_lfs input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6305)

  Источник: [lfs.h:648](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L648) · [lfs.h:652](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_1ce652a11d5ec996).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3007)

  Изменить положение файла

  **Форма вызова [`lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3007):**

  ```lm2
  fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6255)

  Источник: [lfs.h:628](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L628) · [lfs.h:632](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fd0262a1d612a677).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)

- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2922)

  Вернуть позицию файла

  **Форма вызова [`lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2922):**

  ```lm2
  fs\littlefs\lfs_file_tell(input_lfs input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6290)

  Источник: [lfs.h:642](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L642) · [lfs.h:646](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_695b3e309f358952).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

<a id="example-capi_5066c634cb8c45e1"></a>
### Шаблон вызова: `fs\SPIFFS_read`

Чтение файла из трёх байтов LMX с возвратом числа прочитанных байтов 3.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @fs\spiffs\spiffs: fs
        fs\spiffs\spiffs_file: fh
        @: buf
        fs\spiffs\s32_t: len
        return: fs\spiffs\s32_t
        run:
            return: fs\SPIFFS_read(fs fh buf len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `fs` | A successfully mounted fixture-owned SPIFFS instance backed by test RAM. |
| `fh` | A valid readable descriptor positioned at the start of a file whose exact content is LMX. |
| `buf` | An admitted writable three-byte buffer. |
| `len` | `3` — Maximum read length. |

Условия этого примера:

- Use the pinned spiffs_config.h, matching typedef widths, and read/write/erase callbacks over a test memory region.
- The fixture verifies mount, file creation and reopen results before admitting the read; callbacks complete synchronously.
- The fixture owns the filesystem state, working buffers and descriptor. Close the descriptor before unmounting; no real flash device is altered.

Проверка ожидает нативный результат: `3`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| The three file bytes; no terminator is added. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L67) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L89)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Шаблон вызова: `fs\f_read`

Чтение трёхбайтового файла LMX в четырёхбайтовый буфер с проверкой FR_OK и числа прочитанных байтов 3.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @fs\fatfs\FIL: fp
        @: buff
        fs\fatfs\UINT: btr
        @fs\fatfs\UINT: br
        return: fs\fatfs\FRESULT
        run:
            return: fs\f_read(fp buff btr br)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `fp` | A valid open FIL at offset zero for a fixture-owned read-only file containing exactly the bytes LMX. |
| `buff` | An admitted writable four-byte destination buffer. |
| `btr` | `4` — Requested maximum byte count. |
| `br` | A writable native UINT output slot for the byte count. |

Условия этого примера:

- Use a RAM-backed or isolated test volume with the retained ffconf.h and matching diskio implementation; no real filesystem is reformatted.
- Check mount and file-open results before calling the file operation.
- The fixture owns the mounted volume and FIL. Keep the file open through the call, then close and unmount via FatFs.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| EOF truncates the requested count to the three bytes actually available. | `3` |
| The file's exact bytes; the API does not append a string terminator. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L68) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L96)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-writing"></a>
## Запись и изменение файлов

Запись передаёт байты в файл и сообщает результат. Flush или sync сохраняет буферизованные изменения; изменение размера, переименование и удаление выполняются отдельными операциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Исходные байты и их число; bytes_written/bf принимает реально записанный объём. Vec/nvec задаёт массив буферов для writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Позиция записи или новый размер файла; format/varargs и str/ch задают форматируемый текст, строку или символ. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3409)

  Скопируйте файл.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3409):**

  ```lm2
  fs\sdl\CopyFile(input_oldpath input_newpath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_filesystem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-47)

  Источник: [SDL_filesystem.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L412) · [SDL_filesystem.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_488ec7a9ef294808).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CopyFile](https://wiki.libsdl.org/SDL3/SDL_CopyFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3597)

  Скопируйте файл в записываемый контейнер для хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3597):**

  ```lm2
  fs\sdl\CopyStorageFile(input_storage input_oldpath input_newpath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-363)

  Источник: [SDL_storage.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L596) · [SDL_storage.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_591e50dac0874ec8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CopyStorageFile](https://wiki.libsdl.org/SDL3/SDL_CopyStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3646)

  Синхронно записать файл из memory клиента в контейнер хранения.

  **Результат:** true, если файл был записан, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3646):**

  ```lm2
  fs\sdl\WriteStorageFile(input_storage input_path input_source input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-265)

  Источник: [SDL_storage.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L506) · [SDL_storage.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95b9256cd3268895).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteStorageFile](https://wiki.libsdl.org/SDL3/SDL_WriteStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4036)

  Сбрасывает все ожидающие операции записи из cache для данного файла.

  **Форма вызова [`SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4036):**

  ```lm2
  fs\spiffs\SPIFFS_fflush(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-877)

  Источник: [spiffs.h:524](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L524) · [spiffs.h:529](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbcbaa717885764c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fflush](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4043)

  Удаляет файл по дескриптору файла

  **Форма вызова [`SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4043):**

  ```lm2
  fs\spiffs\SPIFFS_fremove(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-694)

  Источник: [spiffs.h:492](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L492) · [spiffs.h:497](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_b0f084af325fcfbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fremove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4195)

  Усекает файл до заданного размера

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4195):**

  ```lm2
  fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-729)

  Источник: [spiffs.h:499](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L499) · [spiffs.h:506](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_00062190d14f2844).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ftruncate](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3847)

  Удаляет файл по пути

  **Форма вызова [`SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3847):**

  ```lm2
  fs\spiffs\SPIFFS_remove(input_fs input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-651)

  Источник: [spiffs.h:485](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L485) · [spiffs.h:490](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d73c4f68368b6d7d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_remove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3862)

  Переименовывает файл

  **Форма вызова [`SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3862):**

  ```lm2
  fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-915)

  Источник: [spiffs.h:538](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L538) · [spiffs.h:544](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_4fdf5f03beb3949b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_rename](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4119)

  Записывает в заданный дескриптор файла.

  **Результат:** количество записанных byte или -1 в случае ошибки

  **Форма вызова [`SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4119):**

  ```lm2
  fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-458)

  Источник: [spiffs.h:463](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L463) · [spiffs.h:471](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9d3ee9e9dc17d877).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_write](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L318)

  Скопируйте указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости.

  **Форма вызова [`apr_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L318):**

  ```lm2
  fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [copy.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=ru#line-99)

  Источник: [apr_file_io.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L291) · [apr_file_io.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_622f6a0911a2975c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1100)

  Перенесите все измененные данные файла на диск.

  **Форма вызова [`apr_file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1100):**

  ```lm2
  fs\apr\file_datasync(input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-312) · [unix/readwrite.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-377) · [win32/readwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-729)

  Источник: [apr_file_io.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L611) · [apr_file_io.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a844364560d5893).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1106)

  Очистите buffer файла.

  **Форма вызова [`apr_file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1106):**

  ```lm2
  fs\apr\file_flush(input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-284) · [unix/readwrite.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-338) · [win32/readwrite.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-689)

  Источник: [apr_file_io.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L599) · [apr_file_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_16b398c43792622f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L170)

  Создайте жесткую ссылку на указанный файл. Оба файла должны находиться на одном устройстве.

  **Форма вызова [`apr_file_link`](../../docs/core_catalog/bindings/fs.lm2#L170):**

  ```lm2
  fs\apr\file_link(input_from_path input_to_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [unix/open.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-409) · [win32/open.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-588)

  Источник: [apr_file_io.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L282) · [apr_file_io.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7a67f89a6fdcaa8e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7)

  Запишите string в файл, используя format printf. ... Значения, подставляемые в string format

  **Результат:** Количество записанных byte

  **Форма вызова `apr_file_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C — варианты исходников:** [os2/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-353) · [unix/readwrite.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-512) · [win32/readwrite.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-752)

  Источник: [apr_file_io.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L836) · [apr_file_io.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6556b8497bfb4ee7).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L193)

  Записать символ в указанный файл.

  **Форма вызова [`apr_file_putc`](../../docs/core_catalog/bindings/fs.lm2#L193):**

  ```lm2
  fs\apr\file_putc(input_ch input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-222) · [unix/readwrite.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-288) · [win32/readwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-544)

  Источник: [apr_file_io.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L560) · [apr_file_io.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dabc8e32d904d8aa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L393)

  Запишите string в указанный файл.

  **Форма вызова [`apr_file_puts`](../../docs/core_catalog/bindings/fs.lm2#L393):**

  ```lm2
  fs\apr\file_puts(input_str input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-275) · [unix/readwrite.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-308) · [win32/readwrite.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-576)

  Источник: [apr_file_io.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L592) · [apr_file_io.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8b179abc63941d00).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L426)

  Удалить указанный файл. Если файл открыт, он не будет удален, пока не будут закрыты все instance.

  **Форма вызова [`apr_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L426):**

  ```lm2
  fs\apr\file_remove(input_path input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-154) · [unix/open.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-258) · [win32/open.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-508)

  Источник: [apr_file_io.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L260) · [apr_file_io.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70800fd3450d4b86).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L333)

  Переименуйте указанный файл.

  **Форма вызова [`apr_file_rename`](../../docs/core_catalog/bindings/fs.lm2#L333):**

  ```lm2
  fs\apr\file_rename(input_from_path input_to_path input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/open.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-162) · [unix/open.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-268) · [win32/open.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-531)

  Источник: [apr_file_io.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L269) · [apr_file_io.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_03437c3735bb5f9b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1112)

  Перенесите все измененные данные и метаданные файла на диск.

  **Форма вызова [`apr_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1112):**

  ```lm2
  fs\apr\file_sync(input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-307) · [unix/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-353) · [win32/readwrite.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-714)

  Источник: [apr_file_io.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L605) · [apr_file_io.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2eba101bfc2753c6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L507)

  Записать данные в указанный файл. apr_file_write() будет записывать указанное количество byte, но не больше. Если OS не может записать столько byte, он запишет столько, сколько сможет. Третий argument изменен, чтобы отразить * количество записанных byte.

  **Форма вызова [`apr_file_write`](../../docs/core_catalog/bindings/fs.lm2#L507):**

  ```lm2
  fs\apr\file_write(input_thefile input_buf input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-125) · [unix/readwrite.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-147) · [win32/readwrite.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-368)

  Источник: [apr_file_io.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L456) · [apr_file_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb33ed27d5708a6e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L490)

  Запишите данные в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_write_full() будет записывать указанное количество byte, но не больше. Если OS не может записать такое количество byte, процесс/thread будет заблокирован до тех пор, пока они не смогут быть записаны. Исключительная ошибка, такая как "out of space" или "pipe closed", завершится ошибкой.

  **Форма вызова [`apr_file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L490):**

  ```lm2
  fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fullrw.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-42)

  Источник: [apr_file_io.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L517) · [apr_file_io.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_defbdecafd6ab312).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L642)

  Записать данные из array iovec в указанный файл. Возможна запись как byte, так и возврат ошибки. #APR_EINTR никогда не возвращается.

  **Форма вызова [`apr_file_writev`](../../docs/core_catalog/bindings/fs.lm2#L642):**

  ```lm2
  fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/readwrite.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-198) · [unix/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-227) · [win32/readwrite.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-521)

  Источник: [apr_file_io.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L474) · [apr_file_io.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3886f11bc50ef52a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L653)

  Запишите данные из array iovec в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_writev_full() доступен, даже если базовая операционная система не поддерживает writev().

  **Форма вызова [`apr_file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L653):**

  ```lm2
  fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fullrw.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-65)

  Источник: [apr_file_io.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L543) · [apr_file_io.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_263aea955ed78401).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1663)

  Выделить файлу непрерывный блок

  **Форма вызова [`f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1663):**

  ```lm2
  fs\fatfs\f_expand(input_fp input_fsz input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5731)

  Источник: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.c:5732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5732)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_d54c3636327add94).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1697)

  Пересылать данные в stream

  **Форма вызова [`f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1697):**

  ```lm2
  fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5827)

  Источник: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.c:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5831)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_b164a46a855ab0ee).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_printf`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba)

  Поместите форматированную string в файл

  **Форма вызова `f_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [ff.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7063)

  Источник: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.c:7064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7064)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_2dd15c3e258451ba).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1557)

  Поместить символ в файл

  **Форма вызова [`f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1557):**

  ```lm2
  fs\fatfs\f_putc(input_c input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6900)

  Источник: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.c:6901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6901)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0a164f301bf89b8c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1800)

  Поместите string в файл

  **Форма вызова [`f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1800):**

  ```lm2
  fs\fatfs\f_puts(input_str input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:6920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6920)

  Источник: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.c:6922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6922)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_d1566d0689001688).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1935)

  Переименовать/переместить файл или каталог

  **Форма вызова [`f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1935):**

  ```lm2
  fs\fatfs\f_rename(input_path_old input_path_new)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5266)

  Источник: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.c:5268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5268)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_88250c5e2d917287).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1906)

  Очистить кэшированные данные записывающего файла

  **Форма вызова [`f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1906):**

  ```lm2
  fs\fatfs\f_sync(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4223)

  Источник: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.c:4224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_70c715ab40f8b4d8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1912)

  Обрезать файл

  **Форма вызова [`f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1912):**

  ```lm2
  fs\fatfs\f_truncate(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5041)

  Источник: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.c:5042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5042)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_414c58f1bb7b512d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1963)

  Удалить существующий файл или каталог

  **Форма вызова [`f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1963):**

  ```lm2
  fs\fatfs\f_unlink(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5092)

  Источник: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5093)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_cb32b6184aa1540f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L1680)

  Записать данные в файл

  **Форма вызова [`f_write`](../../docs/core_catalog/bindings/fs.lm2#L1680):**

  ```lm2
  fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4102)

  Источник: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.c:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4105)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_39ebf2fc77beda30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2236)

  **Форма вызова [`gb_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2236):**

  ```lm2
  fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7931) · [gb.h:7998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7998)

  Источник: [gb.h:2059](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1559058ac8a22cb6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2073)

  **Форма вызова [`gb_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2073):**

  ```lm2
  fs\gb\file_remove(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7969) · [gb.h:8025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8025)

  Источник: [gb.h:2061](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a60b72607ee02635).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_remove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2380)

  **Форма вызова [`gb_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2380):**

  ```lm2
  fs\gb\file_truncate(input_file input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7841) · [gb.h:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7894)

  Источник: [gb.h:2039](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7fa0e0d40894c993).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_truncate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L2282)

  **Форма вызова [`gb_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2282):**

  ```lm2
  fs\gb\file_write(input_file input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7791)

  Источник: [gb.h:2036](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e49789aceb5d7098).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2298)

  **Форма вызова [`gb_file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2298):**

  ```lm2
  fs\gb\file_write_at(input_file input_buffer input_size input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7758)

  Источник: [gb.h:2029](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_96319c4b6766be36).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2316)

  **Форма вызова [`gb_file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2316):**

  ```lm2
  fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:7748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7748)

  Источник: [gb.h:2027](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_24ae88842ef7d9bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_write_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2903)

  Синхронизировать файл в storage

  **Форма вызова [`lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2903):**

  ```lm2
  fs\littlefs\lfs_file_sync(input_lfs input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6203)

  Источник: [lfs.h:604](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L604) · [lfs.h:608](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fbd86351756b9f08).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_sync](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2990)

  Усекает размер файла до указанного размера

  **Форма вызова [`lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2990):**

  ```lm2
  fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6273)

  Источник: [lfs.h:636](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L636) · [lfs.h:639](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_aaa6f67f738228e6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_truncate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)

- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2975)

  Записать данные в файл

  **Форма вызова [`lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2975):**

  ```lm2
  fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6237)

  Источник: [lfs.h:618](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L618) · [lfs.h:624](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9de086690de004a7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_write](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)

- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2656)

  Удаляет файл или каталог

  **Форма вызова [`lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2656):**

  ```lm2
  fs\littlefs\lfs_remove(input_lfs input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6054)

  Источник: [lfs.h:506](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L506) · [lfs.h:510](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_7e16810b5cc7fb9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_remove](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2701)

  Удаляет пользовательский атрибут

  **Форма вызова [`lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2701):**

  ```lm2
  fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6134)

  Источник: [lfs.h:557](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L557) · [lfs.h:562](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_605604dc0f4d5f20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_removeattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)

- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2671)

  Переименуйте или переместите файл или каталог

  **Форма вызова [`lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2671):**

  ```lm2
  fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6070)

  Источник: [lfs.h:514](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L514) · [lfs.h:520](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_165f07a9105c62e7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_rename](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

Метаданные описывают размер, тип, права и временные отметки файла. Блокировки управляют совместным доступом, а сведения о буфере относятся к открытому дескриптору.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | Метаданные/атрибуты файла и маска запрашиваемых полей; mtime задаёт время изменения, total/used получают ёмкость и занятый объём хранилища. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3680)

  Запрос размера файла в контейнере хранения.

  **Результат:** true, если файл может быть запрошен, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3680):**

  ```lm2
  fs\sdl\GetStorageFileSize(input_storage input_path input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_storage.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-227)

  Источник: [SDL_storage.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L467) · [SDL_storage.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12abf134a1feb7ab).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStorageFileSize](https://wiki.libsdl.org/SDL3/SDL_GetStorageFileSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4159)

  Получает статус файла по дескриптору файла

  **Форма вызова [`SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4159):**

  ```lm2
  fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-817)

  Источник: [spiffs.h:516](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L516) · [spiffs.h:522](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5234e69ce0b9efd2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fstat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4091)

  Обновляет метаданные файла

  **Форма вызова [`SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4091):**

  ```lm2
  fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1011)

  Источник: [spiffs.h:555](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L555) · [spiffs.h:561](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_460b0907e5239997).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fupdate_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4009)

  Возвращает общее количество доступных byte и количество использованных byte. Это приблизительная оценка, которая зависит от того, много ли файлов с небольшим количеством данных или мало файлов с большим количеством данных. NB: Если использованное количество byte превышает общее количество byte, должен запуститься SPIFFS_check. Это указывает на потерю мощности в разгар событий. В худшем случае (повторяющиеся сбои питания при исправлении или сборке мусора) вам, возможно, придется удалить некоторые файлы.

  **Форма вызова [`SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4009):**

  ```lm2
  fs\spiffs\SPIFFS_info(input_fs input_total input_used)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1174)

  Источник: [spiffs.h:607](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L607) · [spiffs.h:619](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_2736da3112d6b159).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_info](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3909)

  Получает статус файла по пути

  **Форма вызова [`SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3909):**

  ```lm2
  fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-795)

  Источник: [spiffs.h:508](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L508) · [spiffs.h:514](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_3e398e7ee15d5ca2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_stat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3877)

  Обновляет метаданные файла

  **Форма вызова [`SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3877):**

  ```lm2
  fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-971)

  Источник: [spiffs.h:547](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L547) · [spiffs.h:553](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_ecabda1cb65f9601).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_update_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)

- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1090)

  Получить размер любого buffer для указанного file handle apr.

  **Форма вызова [`apr_file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1090):**

  ```lm2
  fs\apr\file_buffer_size_get(input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [os2/buffer.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=ru#line-56) · [unix/buffer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=ru#line-57) · [win32/buffer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=ru#line-62)

  Источник: [apr_file_io.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L670) · [apr_file_io.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L674)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2e8365ad0dce8f9f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L683)

  получить статистику указанного файла.

  **Форма вызова [`apr_file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L683):**

  ```lm2
  fs\apr\file_info_get(input_finfo input_wanted input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filestat.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-107) · [os2/filestat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-89) · [unix/filestat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-151) · [win32/filestat.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-486)

  Источник: [apr_file_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L924) · [apr_file_io.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_52bf3629dbf4a40b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L522)

  Установить lock указанного открытого файла. lock может быть рекомендательной или принудительной, по усмотрению платформы. lock применяется к файлу в целом, а не к определенному диапазону. lock устанавливаются для каждого thread/процесса; вторая lock того же thread не будет блокироваться.

  **Форма вызова [`apr_file_lock`](../../docs/core_catalog/bindings/fs.lm2#L522):**

  ```lm2
  fs\apr\file_lock(input_thefile input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/flock.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=ru#line-21) · [os2/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=ru#line-19) · [unix/flock.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=ru#line-26) · [win32/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=ru#line-19)

  Источник: [apr_file_io.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L789) · [apr_file_io.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L798)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a143e04bc1047cbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L286)

  Установите время указанного файла.

  **Форма вызова [`apr_file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L286):**

  ```lm2
  fs\apr\file_mtime_set(input_fname input_mtime input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filestat.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-376) · [os2/filestat.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-225) · [unix/filestat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-240) · [win32/filestat.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-868)

  Источник: [apr_file_io.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L883) · [apr_file_io.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bdefca3781d3a09d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L606)

  Получите значение timeout для канала или управляйте состоянием блокировки.

  **Форма вызова [`apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L606):**

  ```lm2
  fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-90) · [os2/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-197) · [unix/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-127) · [win32/pipe.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-58)

  Источник: [apr_file_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L770) · [apr_file_io.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12df88ef2f19ba88).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L440)

  Установите значение timeout для канала или управляйте состоянием блокировки.

  **Форма вызова [`apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L440):**

  ```lm2
  fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/pipe.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-71) · [os2/pipe.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-174) · [unix/pipe.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-108) · [win32/pipe.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-38)

  Источник: [apr_file_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L778) · [apr_file_io.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dab7da466f853bde).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1118)

  Удалите все недействующие lock файла.

  **Форма вызова [`apr_file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1118):**

  ```lm2
  fs\apr\file_unlock(input_thefile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/flock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=ru#line-33) · [os2/flock.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=ru#line-30) · [unix/flock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=ru#line-85) · [win32/flock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=ru#line-65)

  Источник: [apr_file_io.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L800) · [apr_file_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb8e3cd0d573fbdb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L701)

  получить статистику указанного файла. Файл указывается по имени вместо использования предварительно открытого файла.

  **Форма вызова [`apr_stat`](../../docs/core_catalog/bindings/fs.lm2#L701):**

  ```lm2
  fs\apr\stat(input_finfo input_fname input_wanted input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [netware/filestat.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-313) · [os2/filestat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-134) · [unix/filestat.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-284) · [win32/filestat.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-573)

  Источник: [apr_file_info.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L215) · [apr_file_info.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87070d34a5343c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1772)

  Изменить атрибут файла/каталога

  **Форма вызова [`f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1772):**

  ```lm2
  fs\fatfs\f_chmod(input_path input_attr input_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5390)

  Источник: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5392)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_cede3b1efc930057).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1813)

  Получить статус файла

  **Форма вызова [`f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1813):**

  ```lm2
  fs\fatfs\f_stat(input_path input_fno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4907)

  Источник: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.c:4909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4909)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_04909a77c6946780).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1841)

  Изменить timestamp файла/каталога

  **Форма вызова [`f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1841):**

  ```lm2
  fs\fatfs\f_utime(input_path input_fno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ff.c:5439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5439)

  Источник: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_423a51211db1ed86).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2083)

  Должны ли они иметь разные имена, поскольку они не принимают gbFile * ???

  **Форма вызова [`gb_file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2083):**

  ```lm2
  fs\gb\file_exists(input_filepath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7853) · [gb.h:7901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7901)

  Источник: [gb.h:2056](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2056) · [gb.h:2057](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3a32827dc94ed59b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_exists](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2092)

  **Форма вызова [`gb_file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2092):**

  ```lm2
  fs\gb\file_last_write_time(input_filepath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7909) · [gb.h:7986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7986)

  Источник: [gb.h:2058](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b14ce91ae27718ea).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_last_write_time](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L2470)

  **Форма вызова [`gb_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2470):**

  ```lm2
  fs\gb\file_size(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [gb.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7835) · [gb.h:7885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7885)

  Источник: [gb.h:2037](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a7fae2b54f384058).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_file_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1868)

  function RTC (предоставляется пользователем)

  **Форма вызова [`get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1868):**

  ```lm2
  fs\fatfs\get_fattime()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_6ece739b2b358b5c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2915)

  Вернуть размер файла

  **Форма вызова [`lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2915):**

  ```lm2
  fs\littlefs\lfs_file_size(input_lfs input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6319)

  Источник: [lfs.h:654](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L654) · [lfs.h:658](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_184f71b945ba3346).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3095)

  Находит текущий размер файловой системы

  **Форма вызова [`lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3095):**

  ```lm2
  fs\littlefs\lfs_fs_size(input_lfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6451)

  Источник: [lfs.h:719](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L719) · [lfs.h:725](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2b2c64b0a60be730).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3037)

  Операции файловой системы на уровне файловой системы

  **Форма вызова [`lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3037):**

  ```lm2
  fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6437)

  Источник: [lfs.h:711](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L711) · [lfs.h:717](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d3841decb195e8a7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)

- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2739)

  Получить пользовательский атрибут

  **Форма вызова [`lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2739):**

  ```lm2
  fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6099)

  Источник: [lfs.h:529](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L529) · [lfs.h:541](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_980354c31342d150).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_getattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)

- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2720)

  Установить пользовательские атрибуты

  **Форма вызова [`lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2720):**

  ```lm2
  fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6116)

  Источник: [lfs.h:545](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L545) · [lfs.h:552](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9c2b2494b2cf7a90).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_setattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)

- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2686)

  Найти информацию о файле или каталоге

  **Форма вызова [`lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2686):**

  ```lm2
  fs\littlefs\lfs_stat(input_lfs input_path input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs.c:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6085)

  Источник: [lfs.h:523](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L523) · [lfs.h:527](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_627816752992aa9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)

<a id="purpose-support"></a>
## Буферы, память и преобразования

Вспомогательные функции рассчитывают память дескрипторов и cache, сопоставляют индексы с байтами и читают ошибки. Размер буфера и число обработанных байтов остаются отдельными значениями.

| Аргументы | Назначение и использование |
| --- | --- |
| `fs`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Размеры/выравнивание служебных областей, карта страниц и диапазон байтов либо преобразуемый символ кодовой страницы. CRC получает байты и предыдущее состояние суммы. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4299)

  Возвращает количество byte, необходимое для buffer cache, учитывая количество страниц cache.

  **Форма вызова [`SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4299):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-20)

  Источник: [spiffs.h:811](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L811) · [spiffs.h:815](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_987d276ada44983a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_buffer_bytes_for_cache](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)

- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4287)

  Возвращает количество byte, необходимое для buffer file descriptor при заданном количестве file descriptor.

  **Форма вызова [`SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4287):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-16)

  Источник: [spiffs.h:804](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L804) · [spiffs.h:808](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbd45b4bc8c53f12).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_buffer_bytes_for_filedescs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)

- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4260)

  Служебная function для получения количества записей spiffs_page_ix, которые должен содержать buffer карты, чтобы сопоставить заданный объем данных файла в byte. См. function SPIFFS_ix_map и SPIFFS_ix_map_entries_to_bytes.

  **Результат:** необходимое количество элементов в array spiffs_page_ix, необходимое для отображения заданного количества byte в файле

  **Форма вызова [`SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4260):**

  ```lm2
  fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1416)

  Источник: [spiffs.h:770](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L770) · [spiffs.h:779](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_faad740fc7c28d8f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_bytes_to_ix_map_entries](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4362)

  Удаляет последнюю ошибку.

  **Форма вызова [`SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4362):**

  ```lm2
  fs\spiffs\SPIFFS_clearerr(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-179)

  Источник: [spiffs.h:570](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L570) · [spiffs.h:574](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbb5602700c22c54).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_clearerr](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4331)

  Возвращает последнюю ошибку последней операции с файлом.

  **Форма вызова [`SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4331):**

  ```lm2
  fs\spiffs\SPIFFS_errno(input_fs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-175)

  Источник: [spiffs.h:564](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L564) · [spiffs.h:568](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_064dc8b54420982e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_errno](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4144)

  Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array. Можно сопоставить весь файл или только его части. Карта index будет охватывать содержимое файла от offset argument до argument (offset+длина) включительно. Допустимо отображать более длинный диапазон, чем текущий размер файла. Карта будет заполняться по мере роста файла. При сборке мусора и перемещении страниц данных файла array карт будет автоматически обновляться. Не изменяйте array карты, поскольку он содержит ссылки на страницы данных. Изменение его извне приведет к повреждению любых будущих показаний с использованием этого file descriptor. Карта больше не будет использоваться, когда file descriptor закрыт или файл не сопоставлен. Это может быть полезно для получения более быстрого и более детерминированного времени при чтении больших файлов или при поиске и чтении большого количества файлов в файле.

  **Форма вызова [`SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4144):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1296)

  Источник: [spiffs.h:718](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L718) · [spiffs.h:745](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_e299f66c1cbf6e30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_map](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4275)

  Служебная function для количества byte данных файла, которые могут быть сопоставлены при сопоставлении файла с buffer, имеющим заданное количество записей spiffs_page_ix. См. function SPIFFS_ix_map и SPIFFS_bytes_to_ix_map_entries.

  **Результат:** количество данных файла в byte, которые могут быть сопоставлены с учетом buffer карты, имеющего заданное количество записей spiffs_page_ix

  **Форма вызова [`SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4275):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1422)

  Источник: [spiffs.h:781](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L781) · [spiffs.h:790](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_fd36db41e0b707f7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_map_entries_to_bytes](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4210)

  Перемещает offset для карты index, заданной в function SPIFFS_ix_map. Части или весь buffer карты будут перезаселены.

  **Форма вызова [`SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4210):**

  ```lm2
  fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1353)

  Источник: [spiffs.h:761](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L761) · [spiffs.h:768](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9164d3b0c2a61b3a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_remap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)

- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4053)

  Отменяет поиск по index из этого дескриптора файла. Все последующие чтения будут проходить как обычно, требуя чтения index первого уровня с физического носителя. Карта и buffer карты, заданные в function SPIFFS_ix_map, больше не будут ссылаться на spiffs. Нет строгой необходимости отменять сопоставление файла перед его закрытием, поскольку закрытие файла автоматически отменяет сопоставление.

  **Форма вызова [`SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4053):**

  ```lm2
  fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spiffs_hydrogen.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1330)

  Источник: [spiffs.h:748](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L748) · [spiffs.h:759](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_0a84ba82c555a96d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_unmap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1393)

  Выделить блок memory

  **Форма вызова [`ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1393):**

  ```lm2
  fs\fatfs\ff_memalloc(input_msize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-17)

  Источник: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ffsystem.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_16f5f86e9828ccbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1878)

  Свободный блок memory

  **Форма вызова [`ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1878):**

  ```lm2
  fs\fatfs\ff_memfree(input_mblock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-25)

  Источник: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ffsystem.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_db041e9eb754e70b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1495)

  Создать object синхронизации

  **Форма вызова [`ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1495):**

  ```lm2
  fs\fatfs\ff_mutex_create(input_vol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-79)

  Источник: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ffsystem.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_70763e2c8a569165).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1510)

  Удаление object синхронизации

  **Форма вызова [`ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1510):**

  ```lm2
  fs\fatfs\ff_mutex_delete(input_vol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-120)

  Источник: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ffsystem.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_20112cada1e07768).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1516)

  Разблокировать object синхронизации

  **Форма вызова [`ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1516):**

  ```lm2
  fs\fatfs\ff_mutex_give(input_vol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-185)

  Источник: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ffsystem.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_c9bc79d5ae9498a9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1501)

  Заблокировать object синхронизации

  **Форма вызова [`ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1501):**

  ```lm2
  fs\fatfs\ff_mutex_take(input_vol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffsystem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-152)

  Источник: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ffsystem.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_399423854342c596).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1570)

  function поддержки LFN (определены в ffunicode.c)

  **Форма вызова [`ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1570):**

  ```lm2
  fs\fatfs\ff_oem2uni(input_oem input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffunicode.c:10758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10758)

  Источник: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_a0eb8380a2094c06).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1544)

  Преобразование кода Unicode в OEM

  **Форма вызова [`ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1544):**

  ```lm2
  fs\fatfs\ff_uni2oem(input_uni input_cp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffunicode.c:10735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10735)

  Источник: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ffunicode.c:10737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10737)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_97db878b74e3c424).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1302)

  Преобразование верхнего регистра Юникода

  **Форма вызова [`ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1302):**

  ```lm2
  fs\fatfs\ff_wtoupper(input_uni)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ffunicode.c:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10780)

  Источник: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ffunicode.c:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10781)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_234f37c346faef77).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3183)

  Выровнять по ближайшему размеру, кратному размеру

  **Форма вызова [`lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3183):**

  ```lm2
  fs\littlefs\lfs_aligndown(input_a input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135)

  Источник: [lfs_util.h:134](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L134) · [lfs_util.h:135](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_c67498f5d593b974).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_aligndown](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)

- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3189)

  **Форма вызова [`lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3189):**

  ```lm2
  fs\littlefs\lfs_alignup(input_a input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139)

  Источник: [lfs_util.h:139](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_736ce293ff8efd3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_alignup](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3052)

  Программная реализация CRC с небольшой справочной таблицей

  **Форма вызова [`lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3052):**

  ```lm2
  fs\littlefs\lfs_crc(input_crc input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lfs_util.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-17)

  **Реализация в заголовке:** [lfs_util.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-234)

  Источник: [lfs_util.c:16](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.c#L16) · [lfs_util.h:238](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_f288d7d026fe4d39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_crc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)

- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3137)

  Подсчитайте количество конечных двоичных нулей в lfs_ctz(0) , может быть неопределенным.

  **Форма вызова [`lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3137):**

  ```lm2
  fs\littlefs\lfs_ctz(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161)

  Источник: [lfs_util.h:159](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L159) · [lfs_util.h:161](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2d0092af553b87ec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_ctz](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)

- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3062)

  Освободить memory, используется только в том случае, если buffer не предоставлены Littlefs.

  **Форма вызова [`lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3062):**

  ```lm2
  fs\littlefs\lfs_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257)

  Источник: [lfs_util.h:256](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L256) · [lfs_util.h:257](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9cca701c6004bf99).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_free](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)

- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3143)

  Преобразование между 32-битным прямым порядком байтов и собственным порядком

  **Форма вызова [`lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3143):**

  ```lm2
  fs\littlefs\lfs_frombe32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210)

  Источник: [lfs_util.h:209](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L209) · [lfs_util.h:210](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_bd152e8b78fa2fcd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_frombe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)

- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3149)

  Преобразование между 32-битным прямым порядком байтов и собственным порядком

  **Форма вызова [`lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3149):**

  ```lm2
  fs\littlefs\lfs_fromle32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187)

  Источник: [lfs_util.h:186](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L186) · [lfs_util.h:187](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_58291d026c5bef02).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fromle32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)

- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3106)

  Выделить memory, используется только в том случае, если для Littlefs не предоставлены buffer.

  **Форма вызова [`lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3106):**

  ```lm2
  fs\littlefs\lfs_malloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245)

  Источник: [lfs_util.h:241](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L241) · [lfs_util.h:245](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_e625f27624dd60c8).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_malloc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)

- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3202)

  Встроенные function могут быть заменены более эффективными реализациями, специфичными для конкретной цепочки инструментов. LFS_NO_INTRINSICS возвращается к более дорогой базовой реализации C для целей отладки.

  **Форма вызова [`lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3202):**

  ```lm2
  fs\littlefs\lfs_max(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126)

  Источник: [lfs_util.h:121](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L121) · [lfs_util.h:126](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_685b4aac2078dfa0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_max](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)

- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3208)

  **Форма вызова [`lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3208):**

  ```lm2
  fs\littlefs\lfs_min(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130)

  Источник: [lfs_util.h:130](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2f4bbe1e1dcf2f49).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_min](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3155)

  Найдите наименьшую степень 2, большую или равную

  **Форма вызова [`lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3155):**

  ```lm2
  fs\littlefs\lfs_npw2(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144)

  Источник: [lfs_util.h:143](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L143) · [lfs_util.h:144](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_3476f2a76bf94a23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_npw2](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)

- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3161)

  Посчитайте количество двоичных единиц в

  **Форма вызова [`lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3161):**

  ```lm2
  fs\littlefs\lfs_popc(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170)

  Источник: [lfs_util.h:169](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L169) · [lfs_util.h:170](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_809c15c037b7bbfc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_popc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)

- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3220)

  Найдите сравнение последовательностей a и b, это расстояние между a и b, игнорируя переполнение.

  **Форма вызова [`lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3220):**

  ```lm2
  fs\littlefs\lfs_scmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182)

  Источник: [lfs_util.h:180](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L180) · [lfs_util.h:182](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6e6913024e7ed885).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_scmp](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)

- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3166)

  **Форма вызова [`lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3166):**

  ```lm2
  fs\littlefs\lfs_tobe32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228)

  Источник: [lfs_util.h:228](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_c2e9f788e7390168).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_tobe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3171)

  **Форма вызова [`lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3171):**

  ```lm2
  fs\littlefs\lfs_tole32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205)

  Источник: [lfs_util.h:205](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_df9ba43deda98c35).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_tole32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

<a id="example-capi_f288d7d026fe4d39"></a>
### Шаблон вызова: `fs\lfs_crc`

Обновление CRC с начальным значением 0xffffffff байтами ASCII 123456789 с сохранением неинвертированного аккумулятора.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        uint32_t: crc
        const_void_ptr: buffer
        size_t: size
        return: uint32_t
        run:
            return: fs\lfs_crc(crc buffer size)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `crc` | `4294967295` — Initial unsigned 32-bit CRC state. |
| `buffer` | A readable contiguous buffer containing the nine ASCII digits 123456789. |
| `size` | `9` — Number of input bytes. |

Условия этого примера:

- Use the retained default lfs_crc implementation, or an admitted LFS_CRC override that satisfies the same contract.
- The input buffer is read-only and is not retained. This calculation performs no filesystem I/O.

Проверка ожидает нативный результат: `873187033`.

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L58) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L73)

Статус исполнения проверок: `NOT_RUN`.
