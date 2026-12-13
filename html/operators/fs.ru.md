# Файлы и каталоги

Файлы и каталоги — библиотеки Apache APR, FatFs, gb, littlefs, SDL 3 и SPIFFS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `fs`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2064) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L9) | Переносимый доступ к файлам и каталогам, буферизация, блокировки и метаданные. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3366) | Каталоги платформы и доступ к файлам через интерфейс storage. |
| FatFs | [Справка](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L1269) | Реализация FAT поверх интерфейса блочного устройства приложения. |
| littlefs | [Справка](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L2571) | Компактная файловая система, устойчивая к потере питания. |
| SPIFFS | [Справка](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/fs.lm2#L3893) | Компактная файловая система для флеш-памяти с обработчиками доступа к памяти и файловыми дескрипторами приложения. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3819)

  Запрашивает оставшееся пространство в контейнере хранения.

  **Результат:** объем оставшегося пространства в byte.

  **Форма вызова [`SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3819):**

  ```lm2
  fs\sdl\GetStorageSpaceRemaining(input_storage)
  ```

  <a id="worked-capi_d9830a7767881e7f"></a>
  **Пример на LMX · `SDL_GetStorageSpaceRemaining`**

  Соберём входные данные для `GetStorageSpaceRemaining` в одном описании метода.

  ```lm2
  ReadGetStorageSpaceRemaining:
      @fs\sdl\SDL_Storage: storage
      return: fs\sdl\Uint64
      run:
          return: fs\sdl\GetStorageSpaceRemaining(storage)
  ```

  При вызове `run` получим значение типа `Uint64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady
  са: SDL_WriteStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-412)

  Источник: [SDL_storage.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-627) · [Адаптер LMX: fs.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3812) · [SDL_storage.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-638) · [Адаптер LMX: fs.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9830a7767881e7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStorageSpaceRemaining](https://wiki.libsdl.org/SDL3/SDL_GetStorageSpaceRemaining) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4392)

  Запускает проверку целостности данной файловой системы.

  **Форма вызова [`SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4392):**

  ```lm2
  fs\spiffs\SPIFFS_check(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1147)

  Источник: [spiffs.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-601) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-605) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_031d6b881f475947).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:605 (spiffs: SPIFFS_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-605) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4404)

  Форматирует всю файловую систему. Все данные будут потеряны. Файловая система не должна быть смонтирована при вызове этого метода.

  **Форма вызова [`SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4404):**

  ```lm2
  fs\spiffs\SPIFFS_format(input_fs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: форматирование неудобно. Из-за обратной совместимости перед форматированием необходимо вызвать SPIFFS_mount, чтобы настроить файловую систему.
  Если SPIFFS_mount завершается успешно, перед вызовом SPIFFS_format необходимо вызвать SPIFFS_unmount.
  В случае сбоя SPIFFS_mount можно вызвать SPIFFS_format напрямую, без предварительного вызова SPIFFS_unmount.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-30)

  Источник: [spiffs.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-621) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-634) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_dca7746b18558b3d).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:634 (spiffs: SPIFFS_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-634) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4381)

  Попытается освободить место для заданного количества byte в файловой системе путем перемещения страниц и стирания блоков. Если это физически невозможно, err_no будет установлен на SPIFFS_ERR_FULL. Если такое количество (или больше) свободного места уже есть, SPIFFS_gc автоматически вернется. Рекомендуется вызвать SPIFFS_info перед вызовом этого method, чтобы определить, какое количество byte нужно передать.

  **Форма вызова [`SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4381):**

  ```lm2
  fs\spiffs\SPIFFS_gc(input_fs input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

  Используйте с осторожностью.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1219)

  Источник: [spiffs.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370) · [spiffs.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-684) · [Адаптер LMX: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_0174057ca7a93fa8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:684 (spiffs: SPIFFS_gc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-684) · [Адаптер LMX: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370)

- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4312)

  Пытается найти блок, в котором удалено большинство или все страницы, и стереть этот блок, если он найден. Не заботится о выравнивании износа. Не перемещает страницы. Если parameter max_free_pages установлен на 0, будут выбраны только блоки только с удаленными страницами.

  **Форма вызова [`SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4312):**

  ```lm2
  fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

  Используйте с осторожностью.

  Установка max_free_pages значения больше нуля в конечном итоге приведет к большему износу флэш-памяти, поскольку блок, содержащий свободные страницы, может быть удален.

  Для err_no будет установлено значение SPIFFS_OK, если блок был найден и удален, SPIFFS_ERR_NO_DELETED_BLOCK, если соответствующий блок не найден или другая ошибка.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1199)

  Источник: [spiffs.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-642) · [Адаптер LMX: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302) · [spiffs.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-665) · [Адаптер LMX: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5c1f460d045df2e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:665 (spiffs: SPIFFS_gc_quick)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-665) · [Адаптер LMX: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302)

- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L4039)

  Инициализирует динамические parameter файловой системы и монтирует файловую систему. Если SPIFFS_USE_MAGIC включен, монтирование может завершиться неудачно с SPIFFS_ERR_NOT_A_FS, если флэш-память не содержит распознаваемой файловой системы. В этом случае перед перемонтированием необходимо вызвать SPIFFS_format.

  **Форма вызова [`SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L4039):**

  ```lm2
  fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
  ```

  **Реализация C:** [spiffs_hydrogen.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-71)

  Источник: [spiffs.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-376) · [Адаптер LMX: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017) · [spiffs.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-391) · [Адаптер LMX: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_ba9e4ef8efb9bb83).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:391 (spiffs: SPIFFS_mount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-391) · [Адаптер LMX: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017)

- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4420)

  Возвращает ненулевое значение, если spiffs смонтирован, или ноль, если он не смонтирован.

  **Форма вызова [`SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4420):**

  ```lm2
  fs\spiffs\SPIFFS_mounted(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-26)

  Источник: [spiffs.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414) · [spiffs.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9f858b4a3277e95d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:640 (spiffs: SPIFFS_mounted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414)

- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4458)

  Специальная function. Это принимает структуру конфигурации spiffs и возвращает количество блоков, в которых была отформатирована эта файловая система. Эта function полагается на то, что в данной структуре конфигурации правильно установлена следующая информация:

  **Форма вызова [`SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4458):**

  ```lm2
  fs\spiffs\SPIFFS_probe_fs(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  phys_addr, log_page_size,  и log_block_size.

  Кроме того, в структуре конфигурации должен быть установлен hal_read_f.

  При вызове этой function необходимо быть уверенным в правильном размере страницы и правильности физического адреса в исследуемой файловой системе. Не проверяется, действительно ли phys_addr указывает на начало файловой системы, поэтому можно получить ложное срабатывание, если ввести phys_addr где-то в середине файловой системы на границе блока. Кроме того, не проверяется, правильный ли размер страницы. Если это не так, будут возвращены странные размеры файловой системы.

  Если эта function обнаруживает файловую систему, она возвращает предполагаемый размер файловой системы, который можно использовать для установки phys_size.

  В противном случае возвращается ошибка, указывающая, почему она не рассматривается как файловая система.

  Примечание: эта function не защищена макросами SPIFFS_LOCK и SPIFFS_UNLOCK. Он возвращает error code напрямую, а не так, как читает SPIFFS_errno.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-63)

  Источник: [spiffs.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-343) · [Адаптер LMX: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451) · [spiffs.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d2d4d784d9a22385).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:373 (spiffs: SPIFFS_probe_fs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451)

- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4435)

  Размонтирует файловую систему. Все file handle будут очищены от всех кэшированных записей и закрыты.

  **Форма вызова [`SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4435):**

  ```lm2
  fs\spiffs\SPIFFS_unmount(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-155)

  Источник: [spiffs.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-396) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424) · [spiffs.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_bc3e2686f725ce0d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:401 (spiffs: SPIFFS_unmount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4410)

  Распечатывает визуализацию файловой системы.

  **Форма вызова [`SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4410):**

  ```lm2
  fs\spiffs\SPIFFS_vis(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1430)

  Источник: [spiffs.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-796) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-800) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9c3719bb0e0fe071).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:800 (spiffs: SPIFFS_vis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-800) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

- [`fs\disk_initialize`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd)

  Прототипы function управления дисками

  **Форма вызова `disk_initialize`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-65)

  Источник: [diskio.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-26) · [Описание LMX: storage_extra_fatfs.lmx:46](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-46) · [diskio.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-29) · [Описание LMX: storage_extra_fatfs.lmx:46](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_294fd1e9db8023cd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500)

  **Форма вызова `disk_ioctl`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-202)

  Источник: [diskio.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-33) · [Описание LMX: storage_extra_fatfs.lmx:47](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-47) · [diskio.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f3e0a702e5211500).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3)

  **Форма вызова `disk_read`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-103)

  Источник: [diskio.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-31) · [Описание LMX: storage_extra_fatfs.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-48) · [diskio.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-105)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_53c49a3680375bd3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_status`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266)

  **Форма вызова `disk_status`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-27)

  Источник: [diskio.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-30) · [Описание LMX: storage_extra_fatfs.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-49) · [diskio.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0445fa7edc9e5266).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_write`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24)

  **Форма вызова `disk_write`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

  **Реализация C:** [diskio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-153)

  Источник: [diskio.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-32) · [Описание LMX: storage_extra_fatfs.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-50) · [diskio.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-155)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_7de8397035465e24).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1805)

  Получить количество свободных кластеров на диске

  **Форма вызова [`f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1805):**

  ```lm2
  fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
  ```

  **Реализация C:** [ff.c:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4944)

  Источник: [ff.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-344) · [Адаптер LMX: fs.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1795) · [ff.c:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4947)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_161f538904957afb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1846)

  Получить метку тома

  **Форма вызова [`f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1846):**

  ```lm2
  fs\fatfs\f_getlabel(input_path input_label input_vsn)
  ```

  **Реализация C:** [ff.c:5507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5507)

  Источник: [ff.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-345) · [Адаптер LMX: fs.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1836) · [ff.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5509)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_eeab82ac7969cd42).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1876)

  Создайте том FAT.

  **Форма вызова [`f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1876):**

  ```lm2
  fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
  ```

  **Реализация C:** [ff.c:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6048)

  Источник: [ff.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-350) · [Адаптер LMX: fs.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1864) · [ff.c:6052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6052)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_3ba4962843481532).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1654)

  Подключить/отключить логический диск

  **Форма вызова [`f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1654):**

  ```lm2
  fs\fatfs\f_mount(input_fs input_path input_opt)
  ```

  **Реализация C:** [ff.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3744)

  Источник: [ff.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-349) · [Адаптер LMX: fs.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1644) · [ff.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3745)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_3d0c9226b48a115f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1941)

  Установить метку тома

  **Форма вызова [`f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1941):**

  ```lm2
  fs\fatfs\f_setlabel(input_label)
  ```

  **Реализация C:** [ff.c:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5608)

  Источник: [ff.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-346) · [Адаптер LMX: fs.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1935) · [ff.c:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5609)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f44ffb14ab3399f1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2822)

  Отформатируйте блочное устройство с помощью Littlefs.

  **Форма вызова [`lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2822):**

  ```lm2
  fs\littlefs\lfs_format(input_lfs input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

  Возвращает отрицательный error code в случае сбоя.

  Публичный API

  </details>

  **Реализация C:** [lfs.c:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5980)

  Источник: [lfs.c:5978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5978) · [lfs.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-477) · [Адаптер LMX: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2813)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d121f19bace7d4eb).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:484 (littlefs: lfs_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-484) · [Адаптер LMX: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2813)

- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3105)

  Попробуйте любую работу по уборке

  **Форма вызова [`lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3105):**

  ```lm2
  fs\littlefs\lfs_fs_gc(input_lfs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это на данный момент:
  1. Вызывает mkconsistent, если он еще не согласован с 2. Сжимает метаданные > compact_thresh
  3.  Заполняет allocator блоков

  Хотя в будущем могут быть добавлены дополнительные работы по уборке.

  Вызов этой function не является обязательным, но может позволить перенести дорогостоящую работу по очистке на менее критичный по времени путь кода.

  Возвращает отрицательный error code в случае сбоя. Ничего не достичь – это не ошибка.

  </details>

  **Реализация C:** [lfs.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6497)

  Источник: [lfs.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-749) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099) · [lfs.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-763) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_44fe64437205c7fa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:763 (littlefs: lfs_fs_gc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-763) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2795)

  Увеличивает файловую систему до нового размера, обновляя суперблок новым количеством блоков.

  **Форма вызова [`lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2795):**

  ```lm2
  fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если определен LFS_SHRINKNONRELOCATING, эта function также примет block_counts меньшего размера, чем текущая конфигурация, после проверки того, что ни один из удаляемых блоков не используется.
  Обратите внимание, что псевдослучайное распределение блоков в Littlefs означает, что в общем случае это вряд ли сработает.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6513)

  Источник: [lfs.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-767) · [Адаптер LMX: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2787) · [lfs.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-777) · [Адаптер LMX: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_a00f8b023b4041c8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:777 (littlefs: lfs_fs_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-777) · [Адаптер LMX: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2787)

- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3111)

  Попытайтесь сделать файловую систему согласованной и готовой к записи.

  **Форма вызова [`lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3111):**

  ```lm2
  fs\littlefs\lfs_fs_mkconsistent(input_lfs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function не является обязательным, согласованность будет неявно обеспечиваться при первой операции записи в файловую систему, но эта function позволяет выполнить работу раньше и без других изменений файловой системы.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6481)

  Источник: [lfs.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-737) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099) · [lfs.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_a1e4e1d35ef5a281).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:745 (littlefs: lfs_fs_mkconsistent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2782)

  Пройти через все блоки, используемые файловой системой.

  **Форма вызова [`lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2782):**

  ```lm2
  fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставленный callback будет вызываться для каждого адреса блока, который в данный момент используется файловой системой. Это можно использовать для определения того, какие блоки используются или какой объем памяти доступен.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6465)

  Источник: [lfs.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-727) · [Адаптер LMX: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2772) · [lfs.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-734) · [Адаптер LMX: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2772)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d281d61542ee7c6e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:734 (littlefs: lfs_fs_traverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-734) · [Адаптер LMX: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2772)

- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2809)

  Попытки перенести предыдущую версию Littlefs

  **Форма вызова [`lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2809):**

  ```lm2
  fs\littlefs\lfs_migrate(input_lfs input_cfg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Работает аналогично function lfs_format. Пытается смонтировать предыдущую версию Littlefs и обновить файловую систему, чтобы ее можно было смонтировать с текущей версией Littlefs.

  Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6529)

  Источник: [lfs.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-782) · [Адаптер LMX: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800) · [lfs.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-793) · [Адаптер LMX: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_be348c9b5fab59dc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:793 (littlefs: lfs_migrate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-793) · [Адаптер LMX: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800)

- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2830)

  Крепится немного

  **Форма вызова [`lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2830):**

  ```lm2
  fs\littlefs\lfs_mount(input_lfs input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Требуется object Littlefs и структура конфигурации. Несколько файловых систем могут быть смонтированы одновременно с несколькими object Littlefs. И lfs, и config должны быть выделены во время монтирования. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6010)

  Источник: [lfs.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-487) · [Адаптер LMX: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2813) · [lfs.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-495) · [Адаптер LMX: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2813)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_aced235de146b953).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:495 (littlefs: lfs_mount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-495) · [Адаптер LMX: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2813)

- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3117)

  Размонтирует немногоfs

  **Форма вызова [`lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3117):**

  ```lm2
  fs\littlefs\lfs_unmount(input_lfs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ничего не делает, кроме освобождения выделенных ресурсов.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6039)

  Источник: [lfs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099) · [lfs.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-501) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d2935483c91c5e03).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:501 (littlefs: lfs_unmount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-501) · [Адаптер LMX: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3099)

<a id="purpose-paths"></a>
## Пути и имена файлов

Путь задаёт положение файла относительно текущего каталога, корня или выбранного хранилища. Получение системных путей и изменение имени выполняют через API соответствующей платформы.

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `newpath`, `oldpath`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Части пути, корень и добавляемый участок либо организация/приложение для системного каталога. Flags/style задают правила нормализации и синтаксис пути. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3796)

  Получите каталог, из которого было запущено приложение.

  **Результат:** абсолютный путь в UTF-8 encoding к каталогу данных приложения. NULL будет возвращен в случае ошибки или, если платформа не реализует эту функцию, вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3796):**

  ```lm2
  fs\sdl\GetBasePath()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SDL кэширует результат этого вызова внутри себя, но первый вызов этой function не обязательно будет быстрым, поэтому планируйте соответствующим образом.

  **Особые function macOS и iOS**: если приложение находится в пакете ".app", эта function возвращает каталог ресурсов (например,
  MyApp.app/Contents/Resources/). Это поведение можно переопределить, добавив свойство в файл Info.plist. Добавление строкового ключа с именем SDL_FILESYSTEM_BASE_DIR_TYPE с поддерживаемым значением изменит поведение.

  Поддерживаемые значения свойства SDL_FILESYSTEM_BASE_DIR_TYPE (для приложения в /Applications/SDLApp/MyApp.app):

  - `resource`: каталог ресурсов пакета (по умолчанию). Например:
  `/Applications/SDLApp/MyApp.app/Contents/Resources`
  - `bundle`:  — каталог Bundle. Например:
  `/Applications/SDLApp/MyApp.app/`
  - `parent`:  — каталог, содержащий пакет. Например:
  `/Applications/SDLApp/`

  **Функциональность, специфичная для Android**: эта function возвращает "./", что позволяет операциям файловой системы использовать внутреннюю память и систему ресурсов.

  **Специальная функциональность Nintendo 3DS**: эта function возвращает каталог "romfs" приложения, поскольку хранение ресурсов вне исполняемого файла встречается редко. Таким образом, это не доступный для записи каталог.

  Возвращаемый путь гарантированно заканчивается разделителем путей ('\\' в Windows, '/' на большинстве других платформ).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPrefPath

  </details>

  **Реализация C:** [SDL_filesystem.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-487)

  Источник: [SDL_filesystem.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-57) · [Адаптер LMX: fs.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3788) · [SDL_filesystem.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-101) · [Адаптер LMX: fs.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97652b340912f89b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetBasePath](https://wiki.libsdl.org/SDL3/SDL_GetBasePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3614)

  Получить информацию о пути к файловой системе.

  **Результат:** true в случае успеха или false, если файл не существует или произошел другой сбой; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3614):**

  ```lm2
  fs\sdl\GetPathInfo(input_path input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Символические ссылки в файловых системах, которые их поддерживают, всегда отслеживаются, поэтому вы всегда получите информацию о том, на что в конечном итоге указывает символическая ссылка, а не о самой символической ссылке.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-130)

  Источник: [SDL_filesystem.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-456) · [Адаптер LMX: fs.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3603) · [SDL_filesystem.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-473) · [Адаптер LMX: fs.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b36a89da1a90c489).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPathInfo](https://wiki.libsdl.org/SDL3/SDL_GetPathInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3506)

  Получите путь для пользователя и приложения, по которому можно записывать файлы.

  **Результат:** string UTF-8  каталога пользователя в нотации, зависящей от платформы. NULL, если возникла проблема (не удалось создать каталог и т. д.). Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3506):**

  ```lm2
  fs\sdl\GetPrefPath(input_org input_app)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите "pref dir". Это место предназначено для того, чтобы пользователи могли писать личные файлы (настройки, сохранения игр и т. д.), специфичные для вашего приложения. Этот каталог уникален для каждого пользователя и каждого приложения.

  Эта function определит подходящее местоположение в собственной файловой системе, при необходимости создаст каталог и вернет string абсолютного пути к каталогу в UTF-8 encoding.

  В Windows string может выглядеть так:

  `C:\\Users\\bob\\AppData\\Roaming\\My Company\\My Program Name\\`

  В Linux string может выглядеть так:

  `/home/bob/.local/share/My Program Name/`

  На macOS string может выглядеть так:

  `/Users/bob/Library/Application Support/My Program Name/`

  Вы должны предположить, что путь, возвращаемый этой function, является единственным безопасным местом для записи файлов (и что SDL_GetBasePath(), хотя он и может быть доступен для записи, или даже родитель возвращаемого пути, не находится там, где вам следует что-то писать).

  string организации и приложения могут стать частью имени каталога, поэтому соблюдайте следующие правила:

  - Попробуйте использовать одну и ту же организационную string (_включая регистр-sensitivity_) для всех приложений, использующих эту function.
  – Всегда используйте уникальную string приложения для каждого приложения и следите за тем, чтобы она никогда не менялась для приложения после того, как вы его выбрали.
  - Символы Юникода разрешены, если они закодированы UTF-8 , но...
  - ...используйте только буквы, цифры и пробелы. Избегайте знаков препинания, таких как «Название игры 2: Месть плохого парня! " ... "Имя игры 2». Достаточно.

  Из-за исторических ошибок `org` может быть NULL или "". В таких случаях SDL будет опускать подкаталог org, в том числе на платформах, где этого не должно быть, а также на платформах, где это может привести к тому, что ваше приложение не пройдет сертификацию для магазина приложений. Новые приложения обязательно должны указывать реальную string для `org`.

  Возвращаемый путь гарантированно заканчивается разделителем путей ('\\' в Windows, '/' на большинстве других платформ).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetBasePath

  </details>

  **Реализация C:** [SDL_filesystem.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-522)

  Источник: [SDL_filesystem.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-103) · [Адаптер LMX: fs.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3497) · [SDL_filesystem.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-164) · [Адаптер LMX: fs.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2af244a456a90e8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPrefPath](https://wiki.libsdl.org/SDL3/SDL_GetPrefPath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3735)

  Получите информацию о пути к файловой системе в контейнере хранения.

  **Результат:** true в случае успеха или false, если файл не существует или произошел другой сбой; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3735):**

  ```lm2
  fs\sdl\GetStoragePathInfo(input_storage input_path input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-387)

  Источник: [SDL_storage.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-611) · [Адаптер LMX: fs.lm2:3722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3722) · [SDL_storage.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-625) · [Адаптер LMX: fs.lm2:3722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_781a7a4ec93efa1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStoragePathInfo](https://wiki.libsdl.org/SDL3/SDL_GetStoragePathInfo) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3524)

  Удалить файл или пустой каталог.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3524):**

  ```lm2
  fs\sdl\RemovePath(input_path)
  ```

  <a id="worked-capi_c7b76c5154df8fd7"></a>
  **Пример на LMX · `SDL_RemovePath`**

  Сохраним ответ `RemovePath` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\RemovePath(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каталоги, которые не пусты, не будут работать; эта function не будет рекурсивно удалять деревья каталогов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-28)

  Источник: [SDL_filesystem.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-371) · [Адаптер LMX: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3510) · [SDL_filesystem.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-385) · [Адаптер LMX: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7b76c5154df8fd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemovePath](https://wiki.libsdl.org/SDL3/SDL_RemovePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3636)

  Удалите файл или пустой каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3636):**

  ```lm2
  fs\sdl\RemoveStoragePath(input_storage input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-321)

  Источник: [SDL_storage.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-567) · [Адаптер LMX: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3619) · [SDL_storage.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-579) · [Адаптер LMX: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f839314b14c1b49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveStoragePath](https://wiki.libsdl.org/SDL3/SDL_RemoveStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3493)

  Переименуйте файл или каталог.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3493):**

  ```lm2
  fs\sdl\RenamePath(input_oldpath input_newpath)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если файл `newpath` уже существует, он будет заменен.

  Обратите внимание, что это не приведет к копированию файлов между файловыми системами/дисками/томами, поскольку это гораздо более сложная (и, возможно, трудоемкая) операция.

  То есть, если эта function завершается сбоем, SDL_CopyFile() во временный файл в том же каталоге, что и `newpath`, затем SDL_RenamePath() из временного файла в `newpath` и SDL_RemovePath() в `oldpath` могут работать для файлов. Однако переименование непустого каталога в разных файловых системах значительно сложнее.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-36)

  Источник: [SDL_filesystem.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-387) · [Адаптер LMX: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3477) · [SDL_filesystem.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-410) · [Адаптер LMX: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_303d15e92f2a2e0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenamePath](https://wiki.libsdl.org/SDL3/SDL_RenamePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3678)

  Переименуйте файл или каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3678):**

  ```lm2
  fs\sdl\RenameStoragePath(input_storage input_oldpath input_newpath)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-339)

  Источник: [SDL_storage.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-581) · [Адаптер LMX: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3659) · [SDL_storage.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-594) · [Адаптер LMX: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d60c14348e5b3d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenameStoragePath](https://wiki.libsdl.org/SDL3/SDL_RenameStoragePath) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L758)

  Определите кодировку, используемую внутри function FilePath. Используйте apr_os_locale_encoding() и/или apr_os_default_encoding(), чтобы получить имя кодировки пути, если оно не UTF-8..

  **Форма вызова [`apr_filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L758):**

  ```lm2
  fs\apr\filepath_encoding(input_style input_p)
  ```

  **Реализация C — варианты исходников:** [unix/filepath.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-306) · [win32/filepath.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-993)

  Источник: [apr_file_info.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-412) · [Адаптер LMX: fs.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-749) · [apr_file_info.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-419) · [Адаптер LMX: fs.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b1a5a55affbcff30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L1003)

  Вернуть путь к файлу по умолчанию (для относительных имен файлов)

  **Форма вызова [`apr_filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L1003):**

  ```lm2
  fs\apr\filepath_get(input_path input_flags input_p)
  ```

  **Реализация C — варианты исходников:** [netware/filesys.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=ru#line-67) · [os2/filesys.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=ru#line-109) · [filepath.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-37) · [win32/filesys.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=ru#line-173)

  Источник: [apr_file_info.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-386) · [Адаптер LMX: fs.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-993) · [apr_file_info.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-393) · [Адаптер LMX: fs.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f433b74409a52857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1040)

  Объединить список компонентов пути поиска в один путь поиска. string emtpy в исходном array игнорируются. разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

  **Форма вызова [`apr_filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1040):**

  ```lm2
  fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
  ```

  **Реализация C — варианты исходников:** [unix/filepath.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-299) · [win32/filepath.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-985)

  Источник: [apr_file_info.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1029) · [apr_file_info.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-382) · [Адаптер LMX: fs.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1029)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ffb64ba2016ab025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L789)

  Разделение пути поиска на отдельные компоненты. Пустые компоненты пути не становятся частью `pathelts.`. Разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

  **Форма вызова [`apr_filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L789):**

  ```lm2
  fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
  ```

  **Реализация C — варианты исходников:** [unix/filepath.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-292) · [win32/filepath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-978)

  Источник: [apr_file_info.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-360) · [Адаптер LMX: fs.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-778) · [apr_file_info.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-369) · [Адаптер LMX: fs.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9095b6d45911e65b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1024)

  Объедините дополнительный путь к файлу с ранее обработанным корневым путем, если задан flag APR_FILEPATH_TRUENAME, а путь добавления содержит подстановочные знаки ('*', '?') на платформах, которые не поддерживают такие символы в именах файлов, пути будут объединены, но код результата будет APR_EPATHWILD, и все последующие сегменты не будут отражать истинные имена файлов, включая подстановочные знаки и последующие сегменты.

  **Форма вызова [`apr_filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1024):**

  ```lm2
  fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
  ```

  **Реализация C — варианты исходников:** [unix/filepath.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-81) · [win32/filepath.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-352)

  Источник: [apr_file_info.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-341) · [Адаптер LMX: fs.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1008) · [apr_file_info.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-354) · [Адаптер LMX: fs.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d5706720145d03e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L369)

  Извлеките корневой путь из заданного пути к файлу при возврате, путь к файлу указывает на первый некорневой символ в данном пути к файлу. В простейшем примере при заданном пути к файлу "/foo" возвращается корневой путь "/", а путь к файлу указывает на "foo".

  **Форма вызова [`apr_filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L369):**

  ```lm2
  fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Извлеките корневой путь из заданного пути к файлу при возврате, путь к файлу указывает на первый некорневой символ в данном пути к файлу. В простейшем примере при заданном пути к файлу "/foo" возвращается корневой путь "/", а путь к файлу указывает на "foo".

  Это гораздо сложнее на других платформах, которые канонизируют корневую форму до согласованного format с учетом flag APR_FILEPATH_TRUENAME, а также проверяют достоверность этого корня (например, что диск d:/ или сетевой ресурс //machine/foovol/). function возвращает APR_ERELATIVE, если путь к файлу не является корневым (ошибка), APR_EINCOMPLETE, если корневой путь неоднозначен (но потенциально законен, например, "/" в Windows является неполным, поскольку не указана буква диска), или APR_EBADPATH, если корень просто недействителен.

  APR_SUCCESS возвращается, если путь к файлу является абсолютным.

  </details>

  **Реализация C — варианты исходников:** [unix/filepath.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-64) · [win32/filepath.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=ru#line-40)

  Источник: [apr_file_info.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-313) · [Адаптер LMX: fs.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-354) · [apr_file_info.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-336) · [Адаптер LMX: fs.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fe4c4aa63578b8c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L421)

  Установите путь к файлу по умолчанию (для относительных имен файлов)

  **Форма вызова [`apr_filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L421):**

  ```lm2
  fs\apr\filepath_set(input_path input_p)
  ```

  **Реализация C — варианты исходников:** [netware/filesys.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=ru#line-98) · [os2/filesys.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=ru#line-137) · [filepath.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=ru#line-56) · [win32/filesys.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=ru#line-206)

  Источник: [apr_file_info.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-396) · [Адаптер LMX: fs.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-413) · [apr_file_info.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-413)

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

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3517)

  Создайте каталог и все отсутствующие родительские каталоги.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3517):**

  ```lm2
  fs\sdl\CreateDirectory(input_path)
  ```

  <a id="worked-capi_d6836e2b5b1f093f"></a>
  **Пример на LMX · `SDL_CreateDirectory`**

  Сохраним ответ `CreateDirectory` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CreateDirectory(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это сообщает об успехе, если `path` уже существует как каталог.

  Если родительские каталоги отсутствуют, они также будут созданы. Обратите внимание: если это не удастся, он не удалит уже созданные родительские каталоги.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-58)

  Источник: [SDL_filesystem.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-288) · [Адаптер LMX: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3510) · [SDL_filesystem.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-304) · [Адаптер LMX: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6836e2b5b1f093f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628)

  Создайте каталог в записываемом контейнере хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628):**

  ```lm2
  fs\sdl\CreateStorageDirectory(input_storage input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-286)

  Источник: [SDL_storage.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-524) · [Адаптер LMX: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3619) · [SDL_storage.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-536) · [Адаптер LMX: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3619)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_211db76e32ca46d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3551)

  Перечислите каталог с помощью callback.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3551):**

  ```lm2
  fs\sdl\EnumerateDirectory(input_path input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предоставляет каждую запись каталога посредством callback, предоставляемого приложением, который вызывается один раз для каждой записи каталога, пока не будут предоставлены все результаты или пока callback не вернет либо SDL_ENUM_SUCCESS, либо SDL_ENUM_FAILURE.

  Это вернет false, если возникла системная проблема в целом или если callback возвращает SDL_ENUM_FAILURE. Успешный возврат означает, что callback вернул SDL_ENUM_SUCCESS для остановки перечисления, или все записи каталога были перечислены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-119)

  Источник: [SDL_filesystem.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-346) · [Адаптер LMX: fs.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3540) · [SDL_filesystem.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-369) · [Адаптер LMX: fs.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_305bc1c363fa4943).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnumerateDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3654)

  Перечислите каталог в контейнере хранения с помощью callback.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3654):**

  ```lm2
  fs\sdl\EnumerateStorageDirectory(input_storage input_path input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предоставляет каждую запись каталога посредством callback, предоставляемого приложением, который вызывается один раз для каждой записи каталога, пока не будут предоставлены все результаты или пока callback не вернет либо SDL_ENUM_SUCCESS, либо SDL_ENUM_FAILURE.

  Это вернет false, если возникла системная проблема в целом или если callback возвращает SDL_ENUM_FAILURE. Успешный возврат означает, что callback вернул SDL_ENUM_SUCCESS для остановки перечисления, или все записи каталога были перечислены.

  Если `path` равен NULL, это рассматривается как запрос на перечисление корня дерева контейнера storage. Для этого также подойдет пустая string.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-304)

  Источник: [SDL_storage.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-538) · [Адаптер LMX: fs.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3641) · [SDL_storage.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-565) · [Адаптер LMX: fs.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_831715042406bdf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_EnumerateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3807)

  Получите то, что система считает "current working directory.".

  **Результат:** string UTF-8  текущего рабочего каталога в нотации, зависящей от платформы. NULL, если есть проблемы. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3807):**

  ```lm2
  fs\sdl\GetCurrentDirectory()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для систем, не имеющих понятия текущего рабочего каталога, это все равно будет попыткой обеспечить что-то разумное.

  SDL не предоставляет средства для _change_ текущего рабочего каталога; для платформ без этой концепции это может вызвать сюрпризы при доступе к файлам за пределами SDL.

  Возвращаемый путь гарантированно заканчивается разделителем путей ('\\' в Windows, '/' на большинстве других платформ).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-537)

  Источник: [SDL_filesystem.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-508) · [Адаптер LMX: fs.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3799) · [SDL_filesystem.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3799)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6d6b69233691886).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentDirectory](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3583)

  Перечислить дерево каталогов, отфильтрованное по шаблону, и вернуть список.

  **Результат:** array string в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3583):**

  ```lm2
  fs\sdl\GlobDirectory(input_path input_pattern input_flags input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файлы отфильтровываются, если они не соответствуют string в `pattern`, которая может содержать подстановочные знаки `*` (соответствует всему) и `?` (соответствует одному символу). Если шаблон — NULL, фильтрация не выполняется и возвращаются все результаты. Подкаталоги разрешены и указываются с помощью разделителя пути `/`. Подстановочные знаки `*` и `?` никогда не совпадают с разделителем пути.

  Для `flags` можно установить значение SDL_GLOB_CASEINSENSITIVE, чтобы сопоставление с образцом не учитывало регистр.

  Возвращаемый array всегда завершается NULL для удобства итерации, но если `count` не NULL, при возврате он будет содержать количество элементов в array, не считая терминатора NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-478)

  Источник: [SDL_filesystem.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-475) · [Адаптер LMX: fs.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3570) · [SDL_filesystem.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a7cbea0d7456677).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GlobDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3699)

  Перечислить дерево каталогов, отфильтрованное по шаблону, и вернуть список.

  **Результат:** array string в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации. Вызывающая сторона должна передать возвращенный pointer на SDL_free, когда закончит с ним. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3699):**

  ```lm2
  fs\sdl\GlobStorageDirectory(input_storage input_path input_pattern input_flags input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файлы отфильтровываются, если они не соответствуют string в `pattern`, которая может содержать подстановочные знаки `*` (соответствует всему) и `?` (соответствует одному символу). Если шаблон — NULL, фильтрация не выполняется и возвращаются все результаты. Подкаталоги разрешены и указываются с помощью разделителя путей '/'. Подстановочные знаки `*` и `?` никогда не совпадают с разделителем пути.

  Для `flags` можно установить значение SDL_GLOB_CASEINSENSITIVE, чтобы сопоставление с образцом не учитывало регистр.

  Возвращаемый array всегда завершается NULL для удобства итерации, но если `count` не NULL, при возврате он будет содержать количество элементов в array, не считая терминатора NULL.

  Если `path` равен NULL, это рассматривается как запрос на перечисление корня дерева контейнера storage. Для этого также подойдет пустая string.

  thread-safe: эту function можно безопасно вызывать из любого thread, при условии, что object `storage` является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_storage.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-434)

  Источник: [SDL_storage.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:3683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3683) · [SDL_storage.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-678) · [Адаптер LMX: fs.lm2:3683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea66b209feff787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GlobStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobStorageDirectory) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L4060)

  Открывает файл по указанной записи каталога. В целях оптимизации при обходе файловой системы с помощью SPIFFS_readdir обычному SPIFFS_open потребуется снова пройти через файловую систему, чтобы найти файл, в то время как SPIFFS_open_by_dirent уже знает, где находится файл.

  **Форма вызова [`SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L4060):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
  ```

  **Реализация C:** [spiffs_hydrogen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-290)

  Источник: [spiffs.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-422) · [Адаптер LMX: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044) · [spiffs.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-435) · [Адаптер LMX: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_e73c615f884b2035).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:435 (spiffs: SPIFFS_open_by_dirent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-435) · [Адаптер LMX: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044)

- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1051)

  закрыть указанный каталог.

  **Форма вызова [`apr_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1051):**

  ```lm2
  fs\apr\dir_close(input_thedir)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-54) · [unix/dir.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-109) · [win32/dir.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-106)

  Источник: [apr_file_info.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-248) · [Адаптер LMX: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1045) · [apr_file_info.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-252) · [Адаптер LMX: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_520432253d0f410c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L280)

  Создайте новый каталог в файловой системе.

  **Форма вызова [`apr_dir_make`](../../docs/core_catalog/bindings/fs.lm2#L280):**

  ```lm2
  fs\apr\dir_make(input_path input_perm input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-133) · [unix/dir.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-297) · [win32/dir.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-289)

  Источник: [apr_file_io.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-895) · [Адаптер LMX: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-270) · [apr_file_io.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-901) · [Адаптер LMX: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d0740ae945ca9a98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L289)

  Создает новый каталог в файловой системе, но ведет себя как «mkdir -p». Создает промежуточные каталоги по мере необходимости. Об ошибке не будет сообщено, если PATH уже существует.

  **Форма вызова [`apr_dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L289):**

  ```lm2
  fs\apr\dir_make_recursive(input_path input_perm input_pool)
  ```

  **Реализация C — варианты исходников:** [dir_make_recurse.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir_make_recurse.c&lang=ru#line-63) · [unix/dir.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-310) · [win32/dir.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-342)

  Источник: [apr_file_io.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-904) · [Адаптер LMX: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-270) · [apr_file_io.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-911) · [Адаптер LMX: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9f33f97e584c1b1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L804)

  Откройте указанный каталог.

  **Форма вызова [`apr_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L804):**

  ```lm2
  fs\apr\dir_open(input_new_dir input_dirname input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-32) · [unix/dir.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-75) · [win32/dir.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-48)

  Источник: [apr_file_info.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-238) · [Адаптер LMX: fs.lm2:794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-794) · [apr_file_info.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-244) · [Адаптер LMX: fs.lm2:794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_58d3f8992031c0ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L682)

  Прочитайте следующую запись из указанного каталога. Никакой порядок прочитанных записей не гарантируется.

  **Форма вызова [`apr_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L682):**

  ```lm2
  fs\apr\dir_read(input_finfo input_wanted input_thedir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если возвращается `APR_INCOMPLETE`, все field в `finfo` могут быть не заполнены, и вам необходимо проверить bitmask `finfo`->valid, чтобы убедиться, что там есть то, что вы ищете. Если больше нет доступных записей, возвращается APR_ENOENT.

  </details>

  **Реализация C — варианты исходников:** [os2/dir.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-71) · [unix/dir.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-142) · [win32/dir.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-112)

  Источник: [apr_file_info.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-254) · [Адаптер LMX: fs.lm2:672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-672) · [apr_file_info.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-267) · [Адаптер LMX: fs.lm2:672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4ed769e871310094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L434)

  Удалить каталог из файловой системы. Удаление используемого каталога (например, текущего рабочего каталога, или во время apr_dir_read, или с открытым файлом) не является переносимым.

  **Форма вызова [`apr_dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L434):**

  ```lm2
  fs\apr\dir_remove(input_path input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-140) · [unix/dir.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-343) · [win32/dir.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-381)

  Источник: [apr_file_io.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-915) · [Адаптер LMX: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-425) · [apr_file_io.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-922) · [Адаптер LMX: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_be557cc404fa2da8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1057)

  Перемотка каталога к первой записи.

  **Форма вызова [`apr_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1057):**

  ```lm2
  fs\apr\dir_rewind(input_thedir)
  ```

  **Реализация C — варианты исходников:** [os2/dir.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=ru#line-126) · [unix/dir.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=ru#line-291) · [win32/dir.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=ru#line-274)

  Источник: [apr_file_info.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-270) · [Адаптер LMX: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1045) · [apr_file_info.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-274) · [Адаптер LMX: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8e52ae2a98e41d7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L395)

  Найдите существующий каталог, подходящий в качестве места временного хранения.

  **Форма вызова [`apr_temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L395):**

  ```lm2
  fs\apr\temp_dir_get(input_temp_dir input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует алгоритм для поиска каталога, который приложение может использовать для временного хранения.

  </details>

  **Реализация C:** [tempdir.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ftempdir.c&lang=ru#line-40)

  Источник: [apr_file_io.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-987) · [Адаптер LMX: fs.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-387) · [apr_file_io.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-996) · [Адаптер LMX: fs.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2fc657f8e04622e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1962)

  Изменить текущий каталог

  **Форма вызова [`f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1962):**

  ```lm2
  fs\fatfs\f_chdir(input_path)
  ```

  **Реализация C:** [ff.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4362)

  Источник: [ff.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-341) · [Адаптер LMX: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1956) · [ff.c:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4363)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_f577d9c0633b09c8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1968)

  Изменить текущий диск

  **Форма вызова [`f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1968):**

  ```lm2
  fs\fatfs\f_chdrive(input_path)
  ```

  **Реализация C:** [ff.c:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4340)

  Источник: [ff.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-342) · [Адаптер LMX: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1956) · [ff.c:4341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4341)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_bd2f150a1217df5d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1626)

  Найти первый файл

  **Форма вызова [`f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1626):**

  ```lm2
  fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
  ```

  **Реализация C:** [ff.c:4880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4880)

  Источник: [ff.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-333) · [Адаптер LMX: fs.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1615) · [ff.c:4881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4881)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_8ec1ca3dd8b399b6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1603)

  Найти следующий файл

  **Форма вызова [`f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1603):**

  ```lm2
  fs\fatfs\f_findnext(input_dp input_fno)
  ```

  **Реализация C:** [ff.c:4855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4855)

  Источник: [ff.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-334) · [Адаптер LMX: fs.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1595) · [ff.c:4856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4856)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_b63876a51434d249).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1974)

  Создать подкаталог

  **Форма вызова [`f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1974):**

  ```lm2
  fs\fatfs\f_mkdir(input_path)
  ```

  **Реализация C:** [ff.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5181)

  Источник: [ff.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-335) · [Адаптер LMX: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1956) · [ff.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5182)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_749028598b9b9a9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2843)

  Закрыть каталог

  **Форма вызова [`lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2843):**

  ```lm2
  fs\littlefs\lfs_dir_close(input_lfs input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает все выделенные ресурсы.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6365)

  Источник: [lfs.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-676) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835) · [lfs.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-680) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_888448bad9b79919).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:680 (littlefs: lfs_dir_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-680) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835)

- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2877)

  Открыть каталог

  **Форма вызова [`lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2877):**

  ```lm2
  fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После открытия каталога его можно использовать с чтением для перебора файлов.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6350)

  Источник: [lfs.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-670) · [Адаптер LMX: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2867) · [lfs.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-674) · [Адаптер LMX: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2867)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d228af52ecc9100b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:674 (littlefs: lfs_dir_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-674) · [Адаптер LMX: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2867)

- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2907)

  Прочитать запись в каталоге

  **Форма вызова [`lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2907):**

  ```lm2
  fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполняет информационную structure на основе указанного файла или каталога.
  Возвращает положительное значение в случае успеха, 0 в конце каталога или отрицательный error code в случае неудачи.

  </details>

  **Реализация C:** [lfs.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6379)

  Источник: [lfs.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-682) · [Адаптер LMX: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2897) · [lfs.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-687) · [Адаптер LMX: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2897)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_45e9f601871c8e69).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:687 (littlefs: lfs_dir_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-687) · [Адаптер LMX: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2897)

- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2850)

  Измените положение каталога на начало каталога

  **Форма вызова [`lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2850):**

  ```lm2
  fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6423)

  Источник: [lfs.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-705) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835) · [lfs.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-708) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6ee038a45fe40691).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:708 (littlefs: lfs_dir_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-708) · [Адаптер LMX: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2835)

- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2892)

  Изменить положение каталога

  **Форма вызова [`lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2892):**

  ```lm2
  fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новое значение off должно быть значением, полученным ранее из команды Tell, и задает абсолютное offset при поиске в каталоге.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6394)

  Источник: [lfs.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-689) · [Адаптер LMX: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2882) · [lfs.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-695) · [Адаптер LMX: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2882)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_83d833cf91e17ead).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:695 (littlefs: lfs_dir_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-695) · [Адаптер LMX: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2882)

- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2862)

  Вернуть позицию каталога

  **Форма вызова [`lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2862):**

  ```lm2
  fs\littlefs\lfs_dir_tell(input_lfs input_dir)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенное offset предназначено только для использования поиском и может не иметь смысла, но указывает текущую позицию в итерации каталога.

  Возвращает позицию каталога или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6409)

  Источник: [lfs.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-697) · [Адаптер LMX: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2854) · [lfs.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-703) · [Адаптер LMX: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2854)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_da313469df66e007).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:703 (littlefs: lfs_dir_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-703) · [Адаптер LMX: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2854)

- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2678)

  Создать каталог

  **Форма вызова [`lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2678):**

  ```lm2
  fs\littlefs\lfs_mkdir(input_lfs input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6335)

  Источник: [lfs.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-664) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670) · [lfs.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6236ae4923d8b151).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:667 (littlefs: lfs_mkdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670)

<a id="purpose-handles"></a>
## Открытие и закрытие

Открытие связывает путь, режим доступа и дескриптор. Файл, каталог и объект storage имеют разные типы и операции закрытия; перед закрытием завершают зависимые чтения и записи.

### Потоки стандартного ввода-вывода и pipes

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Концы pipe, режим ожидания и выбранный стандартный поток. Пулы памяти задают время жизни дескрипторов APR. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L266)

  Создайте именованный канал.

  **Форма вызова [`apr_file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L266):**

  ```lm2
  fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
  ```

  **Реализация C — варианты исходников:** [netware/pipe.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-232) · [os2/pipe.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-166) · [unix/pipe.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-280) · [win32/pipe.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-228)

  Источник: [apr_file_io.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-760) · [Адаптер LMX: fs.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-256) · [apr_file_io.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-766) · [Адаптер LMX: fs.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-256)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62db23e9835d74ca).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L820)

  открыть стандартную ошибку в виде pointer файла APR с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L820):**

  ```lm2
  fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
  См. примечания к apr_file_open_stderr().

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-225) · [unix/open.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-333) · [win32/open.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-679)

  Источник: [apr_file_io.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809) · [apr_file_io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-390) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_60246772f8fee89f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L829)

  откройте стандартный ввод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L829):**

  ```lm2
  fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
  См. примечания к apr_file_open_stderr().

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-245) · [unix/open.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-351) · [win32/open.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-717)

  Источник: [apr_file_io.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-415) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809) · [apr_file_io.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-432) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e9c73078a15e3a1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L838)

  откройте стандартный вывод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Форма вызова [`apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L838):**

  ```lm2
  fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
  См. примечания к apr_file_open_stderr().

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-235) · [unix/open.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-342) · [win32/open.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-698)

  Источник: [apr_file_io.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-394) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809) · [apr_file_io.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-411) · [Адаптер LMX: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4690aacf9a0e88a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L900)

  Открыть стандартную ошибку как pointer файла apr. Единственная причина существования function apr_file_open_std* заключается в том, что в Windows не всегда есть stderr/out/in. Обычно это проблема новых версий Windows и служб.

  **Форма вызова [`apr_file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L900):**

  ```lm2
  fs\apr\file_open_stderr(input_thefile input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Другая проблема заключается в том, что function библиотеки C обычно работают по-разному в Windows и Unix.  Таким образом, используя function apr_file_open_std*, вы можете получить handle структуры APR, которая работает с function APR, которые должны работать одинаково на всех платформах.

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-255) · [unix/open.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-360) · [win32/open.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-736)

  Источник: [apr_file_io.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-335) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890) · [apr_file_io.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-350) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_31b5660a33f5ad6b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L907)

  откройте стандартный ввод как pointer файла apr. См. примечания к apr_file_open_stderr().

  **Форма вызова [`apr_file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L907):**

  ```lm2
  fs\apr\file_open_stdin(input_thefile input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-267) · [unix/open.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-372) · [win32/open.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-746)

  Источник: [apr_file_io.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-363) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890) · [apr_file_io.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-370) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9ad779bc6b9d0370).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L914)

  откройте стандартный вывод как pointer файла apr. См. примечания к apr_file_open_stderr().

  **Форма вызова [`apr_file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L914):**

  ```lm2
  fs\apr\file_open_stdout(input_thefile input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-261) · [unix/open.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-366) · [win32/open.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-741)

  Источник: [apr_file_io.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-353) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890) · [apr_file_io.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-360) · [Адаптер LMX: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-890)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fb0dab6eaaeb4e6c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L988)

  Создайте анонимный канал. По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение.

  **Форма вызова [`apr_file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L988):**

  ```lm2
  fs\apr\file_pipe_create(input_in input_out input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_file_pipe_create_pools()

  </details>

  **Реализация C — варианты исходников:** [netware/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-197) · [os2/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-127) · [unix/pipe.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-244) · [win32/pipe.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-66)

  Источник: [apr_file_io.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-691) · [Адаптер LMX: fs.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-976) · [apr_file_io.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-704) · [Адаптер LMX: fs.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7a96ecbcbc374075).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L951)

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение.

  **Форма вызова [`apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L951):**

  ```lm2
  fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение.

  Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

  устарел: @see apr_file_pipe_create_pools()

  </details>

  **Реализация C — варианты исходников:** [netware/pipe.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-202) · [os2/pipe.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-134) · [unix/pipe.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-250) · [win32/pipe.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-74)

  Источник: [apr_file_io.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-708) · [Адаптер LMX: fs.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-937) · [apr_file_io.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-728) · [Адаптер LMX: fs.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-937)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cc8a7d22733b4991).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L971)

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout, помещая каждую сторону канала в отдельный пул. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset().

  **Форма вызова [`apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L971):**

  ```lm2
  fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout, помещая каждую сторону канала в отдельный пул. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset().

  Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение. Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

  </details>

  **Реализация C — варианты исходников:** [netware/pipe.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-218) · [os2/pipe.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-149) · [unix/pipe.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-266) · [win32/pipe.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-82)

  Источник: [apr_file_io.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-733) · [Адаптер LMX: fs.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-956) · [apr_file_io.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-754) · [Адаптер LMX: fs.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0901a5455c854fd6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2219)

  **Форма вызова [`gb_file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2219):**

  ```lm2
  fs\gb\file_get_standard(input_std)
  ```

  <a id="worked-capi_a8680cfcf445858e"></a>
  **Пример на LMX · `gb_file_get_standard`**

  Соберём входные данные для `file_get_standard` в одном описании метода.

  ```lm2
  ReadFileGetStandard:
      fs\gb\gbFileStandardType: std
      return: const: @fs\gb\gbFile
      run:
          return: fs\gb\file_get_standard(std)
  ```

  При вызове `run` получим значение типа `gbFile_ptr_const`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке — варианты исходников:** [gb.h:7823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7823) · [Адаптер LMX: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214) · [gb.h:7873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7873) · [Адаптер LMX: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)

  Источник: [gb.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2020) · [Адаптер LMX: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8680cfcf445858e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2020 (gb: gb_file_get_standard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2020) · [Адаптер LMX: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2214)

### Объекты storage и системные каталоги

| Аргументы | Назначение и использование |
| --- | --- |
| `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | Параметры SDL storage, реализация интерфейса и её userdata. Org/app выбирают пользовательский каталог, folder — один из системных каталогов. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3832)

  Закрывает и освобождает контейнер для хранения.

  **Результат:** true, если контейнер был освобожден без ошибок, в противном случае — false; вызовите SDL_GetError() для получения дополнительной информации. Даже если function вернет ошибку, данные контейнера будут освобождены; ошибка носит исключительно информационный характер.

  **Форма вызова [`SDL_CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3832):**

  ```lm2
  fs\sdl\CloseStorage(input_storage)
  ```

  <a id="worked-capi_f851946feb817339"></a>
  **Пример на LMX · `SDL_CloseStorage`**

  Сохраним ответ `CloseStorage` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CloseStorage(storage)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_OpenFileStorage
  са: SDL_OpenStorage
  са: SDL_OpenTitleStorage
  са: SDL_OpenUserStorage

  </details>

  **Реализация C:** [SDL_storage.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-204)

  Источник: [SDL_storage.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-434) · [Адаптер LMX: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3823) · [SDL_storage.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-450) · [Адаптер LMX: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f851946feb817339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CloseStorage](https://wiki.libsdl.org/SDL3/SDL_CloseStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3400)

  Находит наиболее подходящую папку пользователя для конкретной цели.

  **Результат:** либо string C с нулевым завершением, содержащая полный путь к папке, либо NULL, если произошла ошибка.

  **Форма вызова [`SDL_GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3400):**

  ```lm2
  fs\sdl\GetUserFolder(input_folder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многие операционные системы предоставляют определенные стандартные папки для определенных целей, например, для хранения изображений, музыки или видео для определенного пользователя. Эта function дает путь ко многим из этих особых мест.

  Эта function предназначена специально для папок _user_, которые предназначены для доступа и управления пользователем. Информацию о папках приложения, предназначенных для хранения данных, которыми приложение может управлять, см. в SDL_GetBasePath() и SDL_GetPrefPath().

  Возвращаемый путь гарантированно заканчивается разделителем путей ('\\' в Windows, '/' на большинстве других платформ).

  Если возвращается NULL, ошибку можно получить с помощью SDL_GetError().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-498)

  Источник: [SDL_filesystem.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-211) · [Адаптер LMX: fs.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3393) · [SDL_filesystem.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-236) · [Адаптер LMX: fs.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccbd93bc0c53f339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetUserFolder](https://wiki.libsdl.org/SDL3/SDL_GetUserFolder) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3535)

  Открывает контейнер для хранения локальной файловой системы.

  **Результат:** контейнер хранения файловой системы в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3535):**

  ```lm2
  fs\sdl\OpenFileStorage(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это предусмотрено для разработки и инструментов. Портативные приложения должны использовать SDL_OpenTitleStorage() для доступа к игровым данным и SDL_OpenUserStorage() для доступа к пользовательским данным.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseStorage
  са: SDL_GetStorageFileSize
  са: SDL_GetStorageSpaceRemaining
  са: SDL_OpenTitleStorage
  са: SDL_OpenUserStorage
  са: SDL_ReadStorageFile
  са: SDL_WriteStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-177)

  Источник: [SDL_storage.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-381) · [Адаптер LMX: fs.lm2:3528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3528) · [SDL_storage.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-403) · [Адаптер LMX: fs.lm2:3528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3528)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56af0fa2cf883a5a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenFileStorage](https://wiki.libsdl.org/SDL3/SDL_OpenFileStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3784)

  Открывает контейнер, используя интерфейс storage, предоставленный клиентом.

  **Результат:** контейнер хранения в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3784):**

  ```lm2
  fs\sdl\OpenStorage(input_iface input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложениям не нужно использовать эту function, если они не предоставляют собственную реализацию SDL_Storage. Если вам просто нужен SDL_Storage, вам следует использовать встроенные реализации в SDL, например SDL_OpenTitleStorage() или SDL_OpenUserStorage().

  Эта function создает копию `iface`, и вызывающему объекту не нужно сохранять ее после этого вызова.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseStorage
  са: SDL_GetStorageFileSize
  са: SDL_GetStorageSpaceRemaining
  са: SDL_INIT_INTERFACE
  са: SDL_ReadStorageFile
  са: SDL_StorageReady
  са: SDL_WriteStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-182)

  Источник: [SDL_storage.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-405) · [Адаптер LMX: fs.lm2:3774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3774) · [SDL_storage.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-432) · [Адаптер LMX: fs.lm2:3774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da91d02b23e15b1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenStorage](https://wiki.libsdl.org/SDL3/SDL_OpenStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3565)

  Открывает контейнер файловой системы приложения, доступный read-only.

  **Результат:** контейнер для хранения титров в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3565):**

  ```lm2
  fs\sdl\OpenTitleStorage(input_override input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию SDL_OpenTitleStorage использует общую реализацию storage.
  Если переопределение пути не указано, универсальная реализация будет использовать выходные данные SDL_GetBasePath в качестве базового пути.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseStorage
  са: SDL_GetStorageFileSize
  са: SDL_OpenUserStorage
  са: SDL_ReadStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-89)

  Источник: [SDL_storage.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-334) · [Адаптер LMX: fs.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3556) · [SDL_storage.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-353) · [Адаптер LMX: fs.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_141aba106bb0a091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenTitleStorage](https://wiki.libsdl.org/SDL3/SDL_OpenTitleStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3598)

  Открывает контейнер для уникальной файловой системы пользователя для чтения/записи.

  **Результат:** контейнер пользовательского storage в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3598):**

  ```lm2
  fs\sdl\OpenUserStorage(input_org input_app input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хотя storage титров обычно может оставаться открытым на протяжении всего времени выполнения, пользовательское storage следует открывать только тогда, когда клиент готов читать/записывать файлы.
  Это позволяет серверной части правильно выполнять пакетные операции с файлами и сбрасывать их после закрытия контейнера; обеспечение безопасного и оптимального сохранения ввода-вывода.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CloseStorage
  са: SDL_GetStorageFileSize
  са: SDL_GetStorageSpaceRemaining
  са: SDL_OpenTitleStorage
  са: SDL_ReadStorageFile
  са: SDL_StorageReady
  са: SDL_WriteStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-133)

  Источник: [SDL_storage.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-355) · [Адаптер LMX: fs.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3588) · [SDL_storage.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-379) · [Адаптер LMX: fs.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c73bd0d00f7320bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_OpenUserStorage](https://wiki.libsdl.org/SDL3/SDL_OpenUserStorage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

### Открытие, создание, закрытие и копирование дескриптора

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filename`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Режим открытия/права, исходный и новый дескриптор при dup, шаблон временного имени и конфигурация файлового буфера. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4090)

  Закрывает дескриптор файла. Если есть ожидающие операции записи, они завершаются перед закрытием.

  **Форма вызова [`SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4090):**

  ```lm2
  fs\spiffs\SPIFFS_close(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-894)

  Источник: [spiffs.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-531) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-536) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_173f1b6ea97c8787).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:536 (spiffs: SPIFFS_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-536) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4446)

  Закрывает stream каталога

  **Форма вызова [`SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4446):**

  ```lm2
  fs\spiffs\SPIFFS_closedir(input_d)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1140)

  Источник: [spiffs.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-587) · [Адаптер LMX: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440) · [spiffs.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-591) · [Адаптер LMX: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d1d0605692f34462).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:591 (spiffs: SPIFFS_closedir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-591) · [Адаптер LMX: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440)

- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L4012)

  Создает новый файл.

  **Форма вызова [`SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L4012):**

  ```lm2
  fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
  ```

  **Реализация C:** [spiffs_hydrogen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-184)

  Источник: [spiffs.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-403) · [Адаптер LMX: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002) · [spiffs.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-409) · [Адаптер LMX: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_3b805087fd28709b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:409 (spiffs: SPIFFS_creat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-409) · [Адаптер LMX: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002)

- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3997)

  Открывает/создает файл.

  **Форма вызова [`SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3997):**

  ```lm2
  fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
  ```

  **Реализация C:** [spiffs_hydrogen.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-209)

  Источник: [spiffs.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-411) · [Адаптер LMX: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984) · [spiffs.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-420) · [Адаптер LMX: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_7828c9983e54fee1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:420 (spiffs: SPIFFS_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-420) · [Адаптер LMX: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984)

- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4297)

  Открывает файл по заданному index страницы. В целях оптимизации файл открывается путем прямого указания index страницы во флэш-памяти spi. Если index страницы не указывает на заголовок файла, возвращается SPIFFS_ERR_NOT_A_FILE.

  **Форма вызова [`SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4297):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
  ```

  **Реализация C:** [spiffs_hydrogen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-323)

  Источник: [spiffs.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-437) · [Адаптер LMX: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282) · [spiffs.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-451) · [Адаптер LMX: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_6b5a3d4c7e487728).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:451 (spiffs: SPIFFS_open_by_page)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-451) · [Адаптер LMX: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282)

- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3964)

  Открывает stream каталога, соответствующий данному имени. stream располагается в первой записи каталога. В водородных сборках argument имени игнорируется, поскольку водородные сборки всегда соответствуют плоской файловой structure — без каталогов.

  **Форма вызова [`SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3964):**

  ```lm2
  fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1045)

  Источник: [spiffs.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-576) · [Адаптер LMX: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952) · [spiffs.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-585) · [Адаптер LMX: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9455808d5c3552c4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:585 (spiffs: SPIFFS_opendir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-585) · [Адаптер LMX: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952)

- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L1080)

  Закройте указанный файл.

  **Форма вызова [`apr_file_close`](../../docs/core_catalog/bindings/fs.lm2#L1080):**

  ```lm2
  fs\apr\file_close(input_file)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-122) · [unix/open.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-253) · [win32/open.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-493)

  Источник: [apr_file_io.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-254) · [Адаптер LMX: fs.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1074) · [apr_file_io.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-258) · [Адаптер LMX: fs.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1074)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4fc11637ae78cc36).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L875)

  Дублируйте указанный file descriptor. *new_file должен указывать на действительный apr_file_t или указывать на NULL.

  **Форма вызова [`apr_file_dup`](../../docs/core_catalog/bindings/fs.lm2#L875):**

  ```lm2
  fs\apr\file_dup(input_new_file input_old_file input_p)
  ```

  **Реализация C — варианты исходников:** [os2/filedup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-66) · [unix/filedup.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-128) · [win32/filedup.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-26)

  Источник: [apr_file_io.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-617) · [Адаптер LMX: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-865) · [apr_file_io.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-624) · [Адаптер LMX: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c0b7800318bdd098).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L607)

  Дублируйте указанный file descriptor и закройте исходный new_file, который должен указывать на действительный apr_file_t. Это не может быть NULL.

  **Форма вызова [`apr_file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L607):**

  ```lm2
  fs\apr\file_dup2(input_new_file input_old_file input_p)
  ```

  **Реализация C — варианты исходников:** [os2/filedup.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-78) · [unix/filedup.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-134) · [win32/filedup.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-69)

  Источник: [apr_file_io.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-628) · [Адаптер LMX: fs.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-597) · [apr_file_io.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ec633c45883679ca).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L932)

  Открыть временный файл

  **Форма вызова [`apr_file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L932):**

  ```lm2
  fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует уникальное имя временного файла из шаблона.
  Последние шесть символов шаблона должны быть XXXXXX, и они заменяются string, которая делает имя файла уникальным. Поскольку шаблон будет изменен, он не должен быть строковой константой, а должен быть объявлен как array символов.

  </details>

  **Реализация C — варианты исходников:** [netware/mktemp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fmktemp.c&lang=ru#line-26) · [unix/mktemp.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fmktemp.c&lang=ru#line-176)

  Источник: [apr_file_io.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-966) · [Адаптер LMX: fs.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-919) · [apr_file_io.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-983) · [Адаптер LMX: fs.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d52131b97f4ac852).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L860)

  Откройте указанный файл. #APR_FOPEN_READ открыт для чтения #APR_FOPEN_WRITE открыт для записи #APR_FOPEN_CREATE создать файл, если его нет #APR_FOPEN_APPEND ptr файла устанавливается на конец перед всеми операциями записи #APR_FOPEN_TRUNCATE установить длину в ноль, если файл существует #APR_FOPEN_BINARY не текстовый файл #APR_FOPEN_BUFFERED буферизируйте данные.

  **Форма вызова [`apr_file_open`](../../docs/core_catalog/bindings/fs.lm2#L860):**

  ```lm2
  fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте указанный файл. #APR_FOPEN_READ открыт для чтения #APR_FOPEN_WRITE открыт для записи #APR_FOPEN_CREATE создать файл, если его нет #APR_FOPEN_APPEND ptr файла устанавливается на конец перед всеми операциями записи #APR_FOPEN_TRUNCATE установить длину в ноль, если файл существует #APR_FOPEN_BINARY не текстовый файл #APR_FOPEN_BUFFERED буферизируйте данные.

  По умолчанию — без буферизации #APR_FOPEN_EXCL возвращает ошибку, если #APR_FOPEN_CREATE и файл существует #APR_FOPEN_DELONCLOSE удалить файл после закрытия #APR_FOPEN_XTHREAD Платформо-зависимый тег для открытия файла для использования в нескольких thread #APR_FOPEN_SHARELOCK Платформо-зависимая поддержка для блокировки чтения/записи более высокого уровня для поддержки записи между процессом/машинами #APR_FOPEN_NOCLEANUP Не регистрировать очистку с пулом, переданным в argument `pool` (см. ниже). #APR_FOPEN_SENDFILE_ENABLED Открыть с соответствующей семантикой платформы для операции отправки файла.

  Только рекомендация, apr_socket_sendfile не проверяет этот flag #APR_FOPEN_LARGEFILE flag зависимости от платформы для включения поддержки больших файлов, см. предупреждение ниже #APR_FOPEN_SPARSE flag зависимости от платформы для включения поддержки разреженных файлов, см. предупреждение ниже #APR_FOPEN_NONBLOCK flag зависимости от платформы для включения неблокирующего файла io Если параметр #APR_FPROT_OS_DEFAULT и файл создается, соответствующий будут использоваться разрешения по умолчанию.

  По умолчанию возвращаемый file descriptor не будет наследоваться дочерними процессами, созданными apr_proc_create(). Это можно изменить с помощью apr_file_inherit_set().

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-33) · [unix/open.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-90) · [win32/open.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-321)

  Источник: [apr_file_io.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-212) · [Адаптер LMX: fs.lm2:843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-843) · [apr_file_io.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-250) · [Адаптер LMX: fs.lm2:843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d1827ef6050e00ff).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L1918)

  Закрыть открытый файловый object

  **Форма вызова [`f_close`](../../docs/core_catalog/bindings/fs.lm2#L1918):**

  ```lm2
  fs\fatfs\f_close(input_fp)
  ```

  <a id="worked-capi_40d9de916f340e83"></a>
  **Пример на LMX · `f_close`**

  Соберём входные данные для `f_close` в одном описании метода.

  ```lm2
  ReadFClose:
      @fs\fatfs\FIL: fp
      return: fs\fatfs\FRESULT
      run:
          return: fs\fatfs\f_close(fp)
  ```

  При вызове `run` получим значение типа `FRESULT`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [ff.c:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4304)

  Источник: [ff.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-324) · [Адаптер LMX: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1912) · [ff.c:4305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4305)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_40d9de916f340e83).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1907)

  Закрыть открытый каталог

  **Форма вызова [`f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1907):**

  ```lm2
  fs\fatfs\f_closedir(input_dp)
  ```

  **Реализация C:** [ff.c:4786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4786)

  Источник: [ff.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-331) · [Адаптер LMX: fs.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1901) · [ff.c:4787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_1ba4f53c16859693).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L1748)

  Открыть или создать файл

  **Форма вызова [`f_open`](../../docs/core_catalog/bindings/fs.lm2#L1748):**

  ```lm2
  fs\fatfs\f_open(input_fp input_path input_mode)
  ```

  **Реализация C:** [ff.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3804)

  Источник: [ff.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-323) · [Адаптер LMX: fs.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1738) · [ff.c:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3805)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_9e5d0e73fde725df).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1639)

  Открыть каталог

  **Форма вызова [`f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1639):**

  ```lm2
  fs\fatfs\f_opendir(input_dp input_path)
  ```

  **Реализация C:** [ff.c:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4724)

  Источник: [ff.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-330) · [Адаптер LMX: fs.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1631) · [ff.c:4725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_8f202c6ecdab47c7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L2488)

  **Форма вызова [`gb_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2488):**

  ```lm2
  fs\gb\file_close(input_file)
  ```

  **Реализация в заголовке:** [gb.h:7714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7714) · [Адаптер LMX: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)

  Источник: [gb.h:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2034) · [Адаптер LMX: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8d2ef6134158117).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2034 (gb: gb_file_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2034) · [Адаптер LMX: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2483)

- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L2294)

  **Форма вызова [`gb_file_create`](../../docs/core_catalog/bindings/fs.lm2#L2294):**

  ```lm2
  fs\gb\file_create(input_file input_filename)
  ```

  **Реализация в заголовке:** [gb.h:7794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7794) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

  Источник: [gb.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2022) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_03e369028914cfcf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2022 (gb: gb_file_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2022) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L2300)

  **Форма вызова [`gb_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2300):**

  ```lm2
  fs\gb\file_open(input_file input_filename)
  ```

  **Реализация в заголовке:** [gb.h:7799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7799) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

  Источник: [gb.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2023) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_02cce8b6e229675f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2023 (gb: gb_file_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2023) · [Адаптер LMX: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2287)

- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2378)

  **Форма вызова [`gb_file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2378):**

  ```lm2
  fs\gb\file_open_mode(input_file input_mode input_filename)
  ```

  **Реализация в заголовке:** [gb.h:7701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7701) · [Адаптер LMX: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)

  Источник: [gb.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2024) · [Адаптер LMX: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b59661983b80b74f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2024 (gb: gb_file_open_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2024) · [Адаптер LMX: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2369)

- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2920)

  Закрыть файл

  **Форма вызова [`lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2920):**

  ```lm2
  fs\littlefs\lfs_file_close(input_lfs input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любые ожидающие записи записываются в storage, как если бы была вызвана синхронизация, и освобождают все выделенные ресурсы.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6187)

  Источник: [lfs.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-596) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912) · [lfs.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-602) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fac298f7bfa02e40).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:602 (littlefs: lfs_file_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-602) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2970)

  Открыть файл

  **Форма вызова [`lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2970):**

  ```lm2
  fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6150)

  Источник: [lfs.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-569) · [Адаптер LMX: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2958) · [lfs.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-575) · [Адаптер LMX: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2958)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_690940a9fd865800).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:575 (littlefs: lfs_file_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-575) · [Адаптер LMX: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2958)

- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2990)

  Открыть файл с дополнительной конфигурацией

  **Форма вызова [`lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2990):**

  ```lm2
  fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

  Структура конфигурации предоставляет дополнительные параметры конфигурации для каждого файла, как описано выше. Структура конфигурации должна оставаться выделенной, пока файл открыт, а структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6167)

  Источник: [lfs.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-582) · [Адаптер LMX: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2975) · [lfs.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-592) · [Адаптер LMX: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2975)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6e8b268b535e49a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:592 (littlefs: lfs_file_opencfg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-592) · [Адаптер LMX: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2975)

### Буферы, свойства и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `fname`, `filename`, `from_path`, `to_path` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | Буферизация и пользовательские данные файла, callback очистки/события, права и маска изменяемых атрибутов. Offset/bytes задают перемещение позиции. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4144)

  Регистрирует callback, которая отслеживает операции с заголовками файлов.

  **Форма вызова [`SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4144):**

  ```lm2
  fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Регистрирует callback, которая отслеживает операции с заголовками файлов. Обратите внимание, что этот callback вызывается из внутренних механизмов spiffs. Любые операции с фактической файловой системой, из которой выполняется callback в этом callback, наверняка все испортят - не делайте этого. Это можно использовать для отслеживания местонахождения файлов и их перемещения во время garbage collection, что, в свою очередь, можно использовать для построения таблиц местоположений в оперативной памяти. При использовании совместно с SPIFFS_open_by_page это может повысить производительность при открытии большого количества файлов. Должен быть вызван после монтирования.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1286)

  Источник: [spiffs.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-700) · [Адаптер LMX: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133) · [spiffs.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-714) · [Адаптер LMX: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_f1174040a3d05cbb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:714 (spiffs: SPIFFS_set_file_callback_func)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-714) · [Адаптер LMX: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133)

- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L324)

  Добавить указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости. Обратите внимание, что расширенные разрешения файловой системы, такие как списки ACL, не дублируются этим API. Целевые разрешения (включая дублирование разрешений исходного файла) назначаются только в том случае, если целевой файл еще не существует.

  **Форма вызова [`apr_file_append`](../../docs/core_catalog/bindings/fs.lm2#L324):**

  ```lm2
  fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
  ```

  **Реализация C:** [copy.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=ru#line-110)

  Источник: [apr_file_io.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-308) · [Адаптер LMX: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-309) · [apr_file_io.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-323) · [Адаптер LMX: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_81ded4b79e7ab9c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L238)

  Установить атрибуты указанного файла. #APR_FILE_ATTR_READONLY — сделать файл доступным только для чтения. #APR_FILE_ATTR_EXECUTABLE — сделать файл исполняемым. #APR_FILE_ATTR_HIDDEN — сделать файл скрытым. Эту function следует использовать вместо явного манипулирования разрешениями файла, поскольку операции по предоставлению этих атрибутов зависят от платформы и могут включать в себя нечто большее, чем просто установку bit разрешений.

  **Форма вызова [`apr_file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L238):**

  ```lm2
  fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: платформы, которые не реализуют эту функцию, вернутся
  #APR_ENOTIMPL.

  </details>

  **Реализация C — варианты исходников:** [netware/filestat.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-141) · [os2/filestat.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-180) · [unix/filestat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-184) · [win32/filestat.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-796)

  Источник: [apr_file_io.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-862) · [Адаптер LMX: fs.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-224) · [apr_file_io.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-878) · [Адаптер LMX: fs.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b082afbc4ce7eb92).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L637)

  Дать указанному file handle apr новый buffer. Можно добавить buffer к ранее небуферизованным file handle, flag #APR_FOPEN_BUFFERED будет добавлен к flag file handle. Аналогично, с argument buffer=NULL и bufsize=0 можно сделать ранее буферизованный file handle небуферизованным.

  **Форма вызова [`apr_file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L637):**

  ```lm2
  fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
  ```

  **Реализация C — варианты исходников:** [os2/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=ru#line-20) · [unix/buffer.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=ru#line-21) · [win32/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=ru#line-20)

  Источник: [apr_file_io.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-655) · [Адаптер LMX: fs.lm2:625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-625) · [apr_file_io.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-666) · [Адаптер LMX: fs.lm2:625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac9e30e222cf1ef1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L773)

  Возвращает данные, связанные с текущим файлом.

  **Форма вызова [`apr_file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L773):**

  ```lm2
  fs\apr\file_data_get(input_data input_key input_file)
  ```

  **Реализация C:** [fileacc.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-108)

  Источник: [apr_file_io.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-816) · [Адаптер LMX: fs.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-763) · [apr_file_io.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-822) · [Адаптер LMX: fs.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9492d6c0968a0290).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L574)

  Установите данные, связанные с текущим файлом.

  **Форма вызова [`apr_file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L574):**

  ```lm2
  fs\apr\file_data_set(input_file input_data input_key input_cleanup)
  ```

  **Реализация C:** [fileacc.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-114)

  Источник: [apr_file_io.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-825) · [Адаптер LMX: fs.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-562) · [apr_file_io.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-832) · [Адаптер LMX: fs.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1b34cac6d3ac8dda).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1070)

  Получите flag, которые были переданы в apr_file_open() при открытии файла.

  **Результат:** apr_int32_t flag

  **Форма вызова [`apr_file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1070):**

  ```lm2
  fs\apr\file_flags_get(input_f)
  ```

  <a id="worked-capi_1046752e221e8a0b"></a>
  **Пример на LMX · `apr_file_flags_get`**

  Соберём входные данные для `file_flags_get` в одном описании метода.

  ```lm2
  ReadFileFlagsGet:
      @fs\apr\apr_file_t: f
      return: fs\apr\apr_int32_t
      run:
          return: fs\apr\file_flags_get(f)
  ```

  При вызове `run` получим значение типа `apr_int32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fileacc.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-29)

  Источник: [apr_file_io.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-943) · [Адаптер LMX: fs.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1062) · [apr_file_io.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-948) · [Адаптер LMX: fs.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1062)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1046752e221e8a0b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L382)

  вернуть имя текущего файла.

  **Форма вызова [`apr_file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L382):**

  ```lm2
  fs\apr\file_name_get(input_new_path input_thefile)
  ```

  **Реализация C:** [fileacc.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=ru#line-22)

  Источник: [apr_file_io.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-808) · [Адаптер LMX: fs.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-374) · [apr_file_io.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-813) · [Адаптер LMX: fs.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-374)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5bd3395cb8ed3871).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L251)

  установить bit разрешения указанного файла.

  **Форма вызова [`apr_file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L251):**

  ```lm2
  fs\apr\file_perms_set(input_fname input_perms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: некоторые платформы могут быть не в состоянии применить все доступные bit разрешений; #APR_INCOMPLETE будет возвращен, если указаны некоторые разрешения, которые невозможно установить.

  предупреждение: платформы, которые не реализуют эту функцию, вернутся
  #APR_ENOTIMPL.

  </details>

  **Реализация C — варианты исходников:** [netware/filestat.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-131) · [os2/filestat.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-128) · [unix/filestat.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-174) · [win32/filestat.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-567)

  Источник: [apr_file_io.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-847) · [Адаптер LMX: fs.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-243) · [apr_file_io.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-859) · [Адаптер LMX: fs.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57f929965ebd4766).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L885)

  Переместить указанный file descriptor в новый пул. В отличие от apr_file_dup2(), эта function не выполняет операцию OS dup() над базовым descriptor; он просто перемещает оболочку descriptor apr_file_t в новый пул. Новый пул не обязательно должен быть предком пула old_file. После вызова этой function old_file использовать нельзя.

  **Форма вызова [`apr_file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L885):**

  ```lm2
  fs\apr\file_setaside(input_new_file input_old_file input_p)
  ```

  **Реализация C — варианты исходников:** [os2/filedup.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=ru#line-85) · [unix/filedup.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=ru#line-140) · [win32/filedup.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=ru#line-189)

  Источник: [apr_file_io.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-865) · [apr_file_io.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-651) · [Адаптер LMX: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_27b8c0e3e4ff41ed).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L468)

  Усечь длину файла до указанного offset. offset файла для чтения/записи изменяется на offset.

  **Форма вызова [`apr_file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L468):**

  ```lm2
  fs\apr\file_trunc(input_fp input_offset)
  ```

  **Реализация C — варианты исходников:** [os2/seek.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=ru#line-107) · [unix/seek.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=ru#line-99) · [win32/seek.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=ru#line-157)

  Источник: [apr_file_io.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-935) · [Адаптер LMX: fs.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-460) · [apr_file_io.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-941) · [Адаптер LMX: fs.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c74c947e0c5d767e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1551)

  Разделите физический диск на несколько разделов

  **Форма вызова [`f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1551):**

  ```lm2
  fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
  ```

  **Реализация C:** [ff.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6554)

  Источник: [ff.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-351) · [Адаптер LMX: fs.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1541) · [ff.c:6555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_ac57f737ccf36558).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1492)

  Установить текущую кодовую страницу

  **Форма вызова [`f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1492):**

  ```lm2
  fs\fatfs\f_setcp(input_cp)
  ```

  **Реализация C:** [ff.c:7232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7232)

  Источник: [ff.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-352) · [Адаптер LMX: fs.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1486) · [ff.c:7233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7233)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_162b2d1a5b8bec64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2516)

  **Форма вызова [`gb_file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2516):**

  ```lm2
  fs\gb\file_free_contents(input_fc)
  ```

  **Реализация в заголовке:** [gb.h:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8063) · [Адаптер LMX: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)

  Источник: [gb.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2053) · [Адаптер LMX: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_761b154322dc8fd6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2053 (gb: gb_file_free_contents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2053) · [Адаптер LMX: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2512)

- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2470)

  **Форма вызова [`gb_file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2470):**

  ```lm2
  fs\gb\file_has_changed(input_file)
  ```

  **Реализация в заголовке:** [gb.h:7806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7806) · [Адаптер LMX: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)

  Источник: [gb.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2040) · [Адаптер LMX: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dee8d3e8285f6394).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2040 (gb: gb_file_has_changed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2040) · [Адаптер LMX: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2465)

- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L2085)

  **Форма вызова [`gb_file_move`](../../docs/core_catalog/bindings/fs.lm2#L2085):**

  ```lm2
  fs\gb\file_move(input_existing_filename input_new_filename)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7950) · [Адаптер LMX: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079) · [gb.h:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8018) · [Адаптер LMX: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)

  Источник: [gb.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2060) · [Адаптер LMX: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_474004d76d4a09e4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2060 (gb: gb_file_move)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2060) · [Адаптер LMX: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2079)

- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L2479)

  **Форма вызова [`gb_file_name`](../../docs/core_catalog/bindings/fs.lm2#L2479):**

  ```lm2
  fs\gb\file_name(input_file)
  ```

  **Реализация в заголовке:** [gb.h:7804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7804) · [Адаптер LMX: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)

  Источник: [gb.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2038) · [Адаптер LMX: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ec3d9848c7b259b0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2038 (gb: gb_file_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2038) · [Адаптер LMX: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2474)

- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L2364)

  **Форма вызова [`gb_file_new`](../../docs/core_catalog/bindings/fs.lm2#L2364):**

  ```lm2
  fs\gb\file_new(input_file input_fd input_ops input_filename)
  ```

  **Реализация в заголовке:** [gb.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7684) · [Адаптер LMX: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)

  Источник: [gb.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2025) · [Адаптер LMX: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c4b9bf1c4e91af21).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2025 (gb: gb_file_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2025) · [Адаптер LMX: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2353)

- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2390)

  **Форма вызова [`gb_file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2390):**

  ```lm2
  fs\gb\file_skip(input_file input_bytes)
  ```

  **Реализация в заголовке:** [gb.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7777) · [Адаптер LMX: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)

  Источник: [gb.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2032) · [Адаптер LMX: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6e2ddd6689a36a24).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2032 (gb: gb_file_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2032) · [Адаптер LMX: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2383)

<a id="purpose-reading"></a>
## Чтение и позиционирование

При чтении учитывают фактическое число полученных байтов: оно может быть меньше запрошенного. Позиционирование меняет текущую позицию файла; конец файла и ошибку проверяют по контракту выбранного API.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Буфер назначения и запрошенное число байтов. Bytes_read/br или счётчик API принимает фактически прочитанный объём, который может быть меньше запроса. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Смещение и основание seek, либо место для одного символа. Zero_terminate выбирает добавление NUL в соответствующем варианте чтения строки. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3769)

  Синхронно прочитать файл из контейнера хранения в buffer, предоставленный клиентом.

  **Результат:** true, если файл был прочитан, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3769):**

  ```lm2
  fs\sdl\ReadStorageFile(input_storage input_path input_destination input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `length` должно точно соответствовать длине файла; вызовите SDL_GetStorageFileSize(), чтобы получить это значение. Это поведение может быть смягчено в будущем выпуске.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetStorageFileSize
  са: SDL_StorageReady
  са: SDL_WriteStorageFile

  </details>

  **Реализация C:** [SDL_storage.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-244)

  Источник: [SDL_storage.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-483) · [Адаптер LMX: fs.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3756) · [SDL_storage.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-504) · [Адаптер LMX: fs.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa12b3b3e250ad1a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadStorageFile](https://wiki.libsdl.org/SDL3/SDL_ReadStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3839)

  Проверяет, готов ли контейнер для хранения к использованию.

  **Результат:** true, если контейнер готов, и false в противном случае.

  **Форма вызова [`SDL_StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3839):**

  ```lm2
  fs\sdl\StorageReady(input_storage)
  ```

  <a id="worked-capi_6408e5f648424621"></a>
  **Пример на LMX · `SDL_StorageReady`**

  Сохраним ответ `StorageReady` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\StorageReady(storage)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function следует вызывать через регулярные промежутки времени, пока она не вернет true, однако не рекомендуется ждать этого вызова, поскольку серверная часть может зависеть от синхронного цикла сообщений. Вместо этого вы можете опросить это в основном цикле игры при обработке событий и рисовании экрана загрузки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_storage.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-217)

  Источник: [SDL_storage.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-452) · [Адаптер LMX: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3823) · [SDL_storage.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-465) · [Адаптер LMX: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6408e5f648424621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StorageReady](https://wiki.libsdl.org/SDL3/SDL_StorageReady) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4097)

  Проверьте, достиг ли EOF.

  **Форма вызова [`SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4097):**

  ```lm2
  fs\spiffs\SPIFFS_eof(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1238)

  Источник: [spiffs.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-686) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-691) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cb9acf17835425ae).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:691 (spiffs: SPIFFS_eof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-691) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4246)

  Перемещает offset файла чтения/записи. Результирующее offset возвращается или отрицательное в случае ошибки. Таким образом, lseek(fs, fd, 0, SPIFFS_SEEK_CUR)  вернет текущее offset.

  **Форма вызова [`SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4246):**

  ```lm2
  fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
  ```

  **Реализация C:** [spiffs_hydrogen.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-599)

  Источник: [spiffs.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-473) · [Адаптер LMX: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231) · [spiffs.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-483) · [Адаптер LMX: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5cc8653fdc3557d3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:483 (spiffs: SPIFFS_lseek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-483) · [Адаптер LMX: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231)

- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4177)

  Читает из заданного дескриптора файла.

  **Результат:** количество прочитанных byte или -1 в случае ошибки

  **Форма вызова [`SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4177):**

  ```lm2
  fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
  ```

  **Реализация C:** [spiffs_hydrogen.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-424)

  Источник: [spiffs.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-453) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164) · [spiffs.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-461) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5066c634cb8c45e1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:461 (spiffs: SPIFFS_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-461) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3905)

  Считывает каталог в заданную структуру spifs_dirent.

  **Результат:** null, если ошибка или конец stream, иначе возвращается указанный адрес

  **Форма вызова [`SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3905):**

  ```lm2
  fs\spiffs\SPIFFS_readdir(input_d input_e)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1103)

  Источник: [spiffs.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-593) · [Адаптер LMX: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896) · [spiffs.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-599) · [Адаптер LMX: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_b4ad350957b1335f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:599 (spiffs: SPIFFS_readdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-599) · [Адаптер LMX: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896)

- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4128)

  Получить позицию в файле.

  **Форма вызова [`SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4128):**

  ```lm2
  fs\spiffs\SPIFFS_tell(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1262)

  Источник: [spiffs.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-693) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-698) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_fd1061728c57b3a0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:698 (spiffs: SPIFFS_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-698) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1090)

  Мы находимся в конце файла. Возвращает #APR_EOF, если мы находимся в конце файла, в противном случае — #APR_SUCCESS.

  **Форма вызова [`apr_file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1090):**

  ```lm2
  fs\apr\file_eof(input_fptr)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-216) · [unix/open.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-325) · [win32/open.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-671)

  Источник: [apr_file_io.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-328) · [Адаптер LMX: fs.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1084) · [apr_file_io.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-333) · [Адаптер LMX: fs.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1084)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac8f030924868b5c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L744)

  Прочитать символ из указанного файла.

  **Форма вызова [`apr_file_getc`](../../docs/core_catalog/bindings/fs.lm2#L744):**

  ```lm2
  fs\apr\file_getc(input_ch input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-249) · [unix/readwrite.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-301) · [win32/readwrite.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-557)

  Источник: [apr_file_io.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-567) · [Адаптер LMX: fs.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-736) · [apr_file_io.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-572) · [Адаптер LMX: fs.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-736)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_19695abc2f106907).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L731)

  Прочитать строку из указанного файла. buffer будет завершен NUL, если в нем сохранены какие-либо символы. Новая строка в конце строки не будет удалена.

  **Форма вызова [`apr_file_gets`](../../docs/core_catalog/bindings/fs.lm2#L731):**

  ```lm2
  fs\apr\file_gets(input_str input_len input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-317) · [unix/readwrite.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-413) · [win32/readwrite.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-583)

  Источник: [apr_file_io.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-581) · [Адаптер LMX: fs.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-720) · [apr_file_io.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-589) · [Адаптер LMX: fs.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d47bd9b96bb6d82a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L592)

  Считать данные из указанного файла. apr_file_read() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, считываются все доступные данные. Третий argument изменен, чтобы отразить количество прочитанных byte. Если char был возвращен в stream через ungetc, это будет первый возвращенный символ.

  **Форма вызова [`apr_file_read`](../../docs/core_catalog/bindings/fs.lm2#L592):**

  ```lm2
  fs\apr\file_read(input_thefile input_buf input_nbytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Невозможно прочитать оба byte и вернуть #APR_EOF или другую ошибку.  #APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [os2/readwrite.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-27) · [unix/readwrite.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-85) · [win32/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-227)

  Источник: [apr_file_io.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-436) · [Адаптер LMX: fs.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-579) · [apr_file_io.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-453) · [Адаптер LMX: fs.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7316e6875aa50689).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L557)

  Считайте данные из указанного файла, гарантируя, что buffer заполнен перед возвратом. apr_file_read_full() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, процесс/поток будет заблокирован до тех пор, пока они не станут доступны или не будет достигнут EOF. Если char был возвращен в поток через ungetc, это будет первый возвращенный символ.

  **Форма вызова [`apr_file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L557):**

  ```lm2
  fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возможно чтение обоих byte и возврат ошибки.  А если *bytes_read меньше нбайт, возвращается сопутствующая ошибка _always_.

  #APR_EINTR никогда не возвращается.

  </details>

  **Реализация C:** [fullrw.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-20)

  Источник: [apr_file_io.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-493) · [Адаптер LMX: fs.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-542) · [apr_file_io.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-513) · [Адаптер LMX: fs.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df6e4d6aaea5281c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L485)

  Переместить offset файла чтения/записи на указанный byte внутри файла. #APR_SET — установить offset на offset #APR_CUR — добавить offset к текущей позиции #APR_END — добавить offset к текущему размеру файла Третий argument изменяется и становится offset, на которое фактически переместился pointer.

  **Форма вызова [`apr_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L485):**

  ```lm2
  fs\apr\file_seek(input_thefile input_where input_offset)
  ```

  **Реализация C — варианты исходников:** [os2/seek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=ru#line-56) · [unix/seek.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=ru#line-52) · [win32/seek.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=ru#line-72)

  Источник: [apr_file_io.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-676) · [Адаптер LMX: fs.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-473) · [apr_file_io.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-687) · [Адаптер LMX: fs.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12cbfb044421a2ec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L219)

  Поместите символ обратно в указанный stream.

  **Форма вызова [`apr_file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L219):**

  ```lm2
  fs\apr\file_ungetc(input_ch input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-242) · [unix/readwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-295) · [win32/readwrite.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-551)

  Источник: [apr_file_io.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-574) · [Адаптер LMX: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-204) · [apr_file_io.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-579) · [Адаптер LMX: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_077f3893eb90d63e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1761)

  Получить текущий каталог

  **Форма вызова [`f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1761):**

  ```lm2
  fs\fatfs\f_getcwd(input_buff input_len)
  ```

  **Реализация C:** [ff.c:4424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4424)

  Источник: [ff.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-343) · [Адаптер LMX: fs.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1753) · [ff.c:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4425)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_7191cb83e00d0cab).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1776)

  Получить string из файла

  **Форма вызова [`f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1776):**

  ```lm2
  fs\fatfs\f_gets(input_buff input_len input_fp)
  ```

  **Реализация C:** [ff.c:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6594)

  Источник: [ff.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-356) · [Адаптер LMX: fs.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1766) · [ff.c:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0f9485a2f0b0de64).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1667)

  Переместить pointer файла файлового object

  **Форма вызова [`f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1667):**

  ```lm2
  fs\fatfs\f_lseek(input_fp input_ofs)
  ```

  **Реализация C:** [ff.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4560)

  Источник: [ff.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-327) · [Адаптер LMX: fs.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1659) · [ff.c:4561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4561)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_52fdb19ad85e85a2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L1733)

  Чтение данных из файла

  **Форма вызова [`f_read`](../../docs/core_catalog/bindings/fs.lm2#L1733):**

  ```lm2
  fs\fatfs\f_read(input_fp input_buff input_btr input_br)
  ```

  **Реализация C:** [ff.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4001)

  Источник: [ff.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-325) · [Адаптер LMX: fs.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1721) · [ff.c:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4005)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_59fbb6e1ff4223b9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1610)

  Чтение элемента каталога

  **Форма вызова [`f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1610):**

  ```lm2
  fs\fatfs\f_readdir(input_dp input_fno)
  ```

  **Реализация C:** [ff.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4816)

  Источник: [ff.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-332) · [Адаптер LMX: fs.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1595) · [ff.c:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4817)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_4d5f0efef7654c48).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L2426)

  **Форма вызова [`gb_file_read`](../../docs/core_catalog/bindings/fs.lm2#L2426):**

  ```lm2
  fs\gb\file_read(input_file input_buffer input_size)
  ```

  **Реализация в заголовке:** [gb.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7790) · [Адаптер LMX: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)

  Источник: [gb.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2035) · [Адаптер LMX: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_144a5a6b55ac0d77).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2035 (gb: gb_file_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2035) · [Адаптер LMX: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2417)

- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2442)

  **Форма вызова [`gb_file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2442):**

  ```lm2
  fs\gb\file_read_at(input_file input_buffer input_size input_offset)
  ```

  **Реализация в заголовке:** [gb.h:7754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7754) · [Адаптер LMX: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)

  Источник: [gb.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2028) · [Адаптер LMX: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6df142cd4568c230).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2028 (gb: gb_file_read_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2028) · [Адаптер LMX: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2431)

- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2460)

  **Форма вызова [`gb_file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2460):**

  ```lm2
  fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
  ```

  **Реализация в заголовке:** [gb.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7743) · [Адаптер LMX: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)

  Источник: [gb.h:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2026) · [Адаптер LMX: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4266d094b7a15631).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2026 (gb: gb_file_read_at_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2026) · [Адаптер LMX: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2447)

- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2282)

  **Форма вызова [`gb_file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2282):**

  ```lm2
  fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
  ```

  **Реализация в заголовке:** [gb.h:8040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8040) · [Адаптер LMX: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)

  Источник: [gb.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2052) · [Адаптер LMX: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_116d1014a0058092).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2052 (gb: gb_file_read_contents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2052) · [Адаптер LMX: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2273)

- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2401)

  **Форма вызова [`gb_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2401):**

  ```lm2
  fs\gb\file_seek(input_file input_offset)
  ```

  **Реализация в заголовке:** [gb.h:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7762) · [Адаптер LMX: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)

  Источник: [gb.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2030) · [Адаптер LMX: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_50077bcd4d58b0e3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2030 (gb: gb_file_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2030) · [Адаптер LMX: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2394)

- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2497)

  **Форма вызова [`gb_file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2497):**

  ```lm2
  fs\gb\file_seek_to_end(input_file)
  ```

  **Реализация в заголовке:** [gb.h:7769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7769) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  Источник: [gb.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2031) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0aaf7e7296ef4ae3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2031 (gb: gb_file_seek_to_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2031) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2507)

  **Форма вызова [`gb_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2507):**

  ```lm2
  fs\gb\file_tell(input_file)
  ```

  **Реализация в заголовке:** [gb.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7784) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  Источник: [gb.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2033) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_bc5e55abee7354fd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2033 (gb: gb_file_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2033) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3056)

  Чтение данных из файла

  **Форма вызова [`lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3056):**

  ```lm2
  fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Принимает buffer и размер, указывающий, где хранить считанные данные.
  Возвращает количество прочитанных byte или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6219)

  Источник: [lfs.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-610) · [Адаптер LMX: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3044) · [lfs.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-614) · [Адаптер LMX: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3044)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_10fd33f8982a93bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:614 (littlefs: lfs_file_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-614) · [Адаптер LMX: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3044)

- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2927)

  Измените положение файла на начало файла

  **Форма вызова [`lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2927):**

  ```lm2
  fs\littlefs\lfs_file_rewind(input_lfs input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
  . Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6305)

  Источник: [lfs.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-648) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912) · [lfs.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-652) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_1ce652a11d5ec996).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:652 (littlefs: lfs_file_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-652) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3039)

  Изменить положение файла

  **Форма вызова [`lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3039):**

  ```lm2
  fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Изменение позиции определяется flag offset и откуда.
  Возвращает новую позицию файла или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6255)

  Источник: [lfs.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-628) · [Адаптер LMX: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3027) · [lfs.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-632) · [Адаптер LMX: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fd0262a1d612a677).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:632 (littlefs: lfs_file_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-632) · [Адаптер LMX: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3027)

- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2953)

  Вернуть позицию файла

  **Форма вызова [`lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2953):**

  ```lm2
  fs\littlefs\lfs_file_tell(input_lfs input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
  Возвращает позицию файла или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6290)

  Источник: [lfs.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-642) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938) · [lfs.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-646) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_695b3e309f358952).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:646 (littlefs: lfs_file_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-646) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938)

<a id="example-capi_5066c634cb8c45e1"></a>
### Пример на LMX · `SPIFFS_read`

В смонтированной SPIFFS откроем для чтения файл `LMX` из трёх байтов. Предоставим трёхбайтовый буфер и начнём с позиции 0.

```lm2
ReadThreeBytes:
    @fs\spiffs\spiffs: filesystem
    fs\spiffs\spiffs_file: file
    @: buffer
    return: fs\spiffs\s32_t
    run:
        fs\spiffs\s32_t: count := 3
        return: fs\spiffs\SPIFFS_read(filesystem file buffer count)
```

Функция возвращает 3, то есть фактически прочитанную длину. Буфер содержит буквы L, M и X.

[`SPIFFS_read`](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5066c634cb8c45e1) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L76) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L100)

**Практические примеры**

- [Сохранить файл SPIFFS в модели флеш-памяти](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#scenario-more_data_spiffs_remount)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Пример на LMX · `f_read`

Файл FatFs содержит три байта `LMX`. С начала файла запросим четыре байта, предоставив буфер этого размера и место для счётчика.

```lm2
ReadShortFile:
    @fs\fatfs\FIL: file
    @: buffer
    @fs\fatfs\UINT: bytesRead
    return: fs\fatfs\FRESULT
    run:
        fs\fatfs\UINT: capacity := 4
        return: fs\fatfs\f_read(file buffer capacity bytesRead)
```

Код `FR_OK` (0) подтверждает успех. В `bytesRead` записано 3, потому что достигнут конец файла. Обрабатывать следует только эти три байта.

[`f_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_59fbb6e1ff4223b9) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L77) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L108)

**Практические примеры**

- [Сохранить файл FAT на диске в памяти](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#scenario-more_data_fatfs_memory_disk)

<a id="purpose-writing"></a>
## Запись и изменение файлов

Запись передаёт байты в файл и сообщает результат. Flush или sync сохраняет буферизованные изменения; изменение размера, переименование и удаление выполняются отдельными операциями.

| Аргументы | Назначение и использование |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Исходные байты и их число; bytes_written/bf принимает реально записанный объём. Vec/nvec задаёт массив буферов для writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Позиция записи или новый размер файла; format/varargs и str/ch задают форматируемый текст, строку или символ. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3485)

  Скопируйте файл.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3485):**

  ```lm2
  fs\sdl\CopyFile(input_oldpath input_newpath)
  ```

  <a id="worked-capi_488ec7a9ef294808"></a>
  **Пример на LMX · `SDL_CopyFile`**

  Сохраним ответ `CopyFile` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CopyFile(oldpath newpath)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если файл по адресу `newpath` уже существует, он будет перезаписан содержимым файла по адресу `oldpath`.

  Эта function будет блокироваться до завершения копирования, что может занять значительное время для больших файлов на медленных дисках. На некоторых платформах копия может быть передана самому OS, но на других SDL может просто открыть оба пути, читать по одному и записывать в другой.

  Обратите внимание, что это не atomic операция! Если что-то попытается прочитать из `newpath` во время копирования, оно увидит неполную копию данных, а если вызывающий thread завершится (или отключится питание) во время копирования, предыдущее содержимое `newpath` исчезнет, ​​заменившись неполной копией данных. Чтобы избежать этого риска, рекомендуется скопировать приложение во временный файл в том же каталоге, что и `newpath`, и если копирование прошло успешно, используйте SDL_RenamePath(), чтобы заменить `newpath` временным файлом. Это гарантирует, что при чтении `newpath` будет либо видна полная копия данных, либо состояние перед копированием `newpath`.

  Эта function пытается синхронизировать вновь скопированные данные на диск перед возвратом, если платформа это позволяет, чтобы при переименовании не возникало проблем при сбое системы или сбое питания, когда файл можно было переименовать, но его содержимое так и не попало из cache системных файлов на физический диск.

  Если копирование по какой-либо причине завершается неудачно, состояние `newpath` не определено. Это может быть половина копии, это могут быть нетронутые данные того, что уже было, или это может быть нулевой файл и т. д.

  безопасность thread: эту function можно безопасно вызывать из любого thread, но эта операция не является atomic, поэтому при необходимости приложению может потребоваться защитить доступ к определенным путям от других thread, если это необходимо.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_filesystem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=ru#line-47)

  Источник: [SDL_filesystem.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-412) · [Адаптер LMX: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3477) · [SDL_filesystem.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=ru#line-454) · [Адаптер LMX: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_488ec7a9ef294808).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CopyFile](https://wiki.libsdl.org/SDL3/SDL_CopyFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3669)

  Скопируйте файл в записываемый контейнер для хранения.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3669):**

  ```lm2
  fs\sdl\CopyStorageFile(input_storage input_oldpath input_newpath)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-363)

  Источник: [SDL_storage.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-596) · [Адаптер LMX: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3659) · [SDL_storage.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-609) · [Адаптер LMX: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_591e50dac0874ec8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CopyStorageFile](https://wiki.libsdl.org/SDL3/SDL_CopyStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3717)

  Синхронно записать файл из memory клиента в контейнер хранения.

  **Результат:** true, если файл был записан, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3717):**

  ```lm2
  fs\sdl\WriteStorageFile(input_storage input_path input_source input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetStorageSpaceRemaining
  са: SDL_ReadStorageFile
  са: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-265)

  Источник: [SDL_storage.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3704) · [SDL_storage.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-522) · [Адаптер LMX: fs.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3704)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95b9256cd3268895).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteStorageFile](https://wiki.libsdl.org/SDL3/SDL_WriteStorageFile) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4104)

  Сбрасывает все ожидающие операции записи из cache для данного файла.

  **Форма вызова [`SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4104):**

  ```lm2
  fs\spiffs\SPIFFS_fflush(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-877)

  Источник: [spiffs.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-524) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbcbaa717885764c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:529 (spiffs: SPIFFS_fflush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4111)

  Удаляет файл по дескриптору файла

  **Форма вызова [`SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4111):**

  ```lm2
  fs\spiffs\SPIFFS_fremove(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-694)

  Источник: [spiffs.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-492) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_b0f084af325fcfbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:497 (spiffs: SPIFFS_fremove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4262)

  Усекает файл до заданного размера

  **Результат:** 0 в случае успеха, в противном случае — error code.

  **Форма вызова [`SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4262):**

  ```lm2
  fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
  ```

  **Реализация C:** [spiffs_hydrogen.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-729)

  Источник: [spiffs.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-499) · [Адаптер LMX: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251) · [spiffs.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_00062190d14f2844).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:506 (spiffs: SPIFFS_ftruncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251)

- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3918)

  Удаляет файл по пути

  **Форма вызова [`SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3918):**

  ```lm2
  fs\spiffs\SPIFFS_remove(input_fs input_path)
  ```

  **Реализация C:** [spiffs_hydrogen.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-651)

  Источник: [spiffs.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-485) · [Адаптер LMX: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910) · [spiffs.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-490) · [Адаптер LMX: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_d73c4f68368b6d7d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:490 (spiffs: SPIFFS_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-490) · [Адаптер LMX: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910)

- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3932)

  Переименовывает файл

  **Форма вызова [`SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3932):**

  ```lm2
  fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
  ```

  **Реализация C:** [spiffs_hydrogen.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-915)

  Источник: [spiffs.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-538) · [Адаптер LMX: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923) · [spiffs.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-544) · [Адаптер LMX: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_4fdf5f03beb3949b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:544 (spiffs: SPIFFS_rename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-544) · [Адаптер LMX: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923)

- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4187)

  Записывает в заданный дескриптор файла.

  **Результат:** количество записанных byte или -1 в случае ошибки

  **Форма вызова [`SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4187):**

  ```lm2
  fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
  ```

  **Реализация C:** [spiffs_hydrogen.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-458)

  Источник: [spiffs.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-463) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164) · [spiffs.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-471) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9d3ee9e9dc17d877).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:471 (spiffs: SPIFFS_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-471) · [Адаптер LMX: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

  <a id="scenario-more_data_spiffs_remount"></a>
  **Сохранить файл SPIFFS в модели флеш-памяти**

  Подключим SPIFFS к массиву памяти через обработчики чтения, программирования и стирания. Первое монтирование сообщает, что пустое устройство ещё не содержит файловой системы; после этого его можно форматировать.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_spiffs.lm2"

  SpiffsRemount:
      return: int
      run:
          fs\spiffs\spiffs: filesystem
          fs\spiffs\spiffs_config: options
          fs\spiffs\spiffs_file: file
          [512]uint8_t: work
          [6]char: output
          Standard\memset(@output[0], 0, 6)
          @:
              descriptors := Standard\malloc(4096)
              cache := Standard\malloc(4096)
          Standard\assert(descriptors != 0 && cache != 0)
          Standard\memset(@filesystem, 0, sizeof(filesystem))
          Standard\memset(@options, 0, sizeof(options))
          SpiffsNative\resetMemoryDevice()
          options\phys_size := SpiffsNative\memoryDeviceSize()
          options\phys_erase_block := 4096
          options\log_block_size := 4096
          options\log_page_size := 256
          options\hal_read_f := SpiffsNative\readCallback()
          options\hal_write_f := SpiffsNative\writeCallback()
          options\hal_erase_f := SpiffsNative\eraseCallback()
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_ERR_NOT_A_FS())
          Standard\assert(fs\SPIFFS_format(@filesystem) = SpiffsNative\SPIFFS_OK())
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
          file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_CREAT() | SpiffsNative\SPIFFS_RDWR(), 0)
          Standard\assert(file >= 0)
          Standard\assert(fs\SPIFFS_write(@filesystem, file, "flash", 5) = 5)
          Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
          fs\SPIFFS_unmount(@filesystem)
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
          file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_RDONLY(), 0)
          Standard\assert(file >= 0)
          Standard\assert(fs\SPIFFS_read(@filesystem, file, @output[0], 5) = 5 && Standard\strcmp(@output[0], "flash") = 0)
          Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
          fs\SPIFFS_unmount(@filesystem)
          Standard\free(cache)
          Standard\free(descriptors)
          Standard\puts("SPIFFS after remount: flash")
          return: 0
  ```

  Запишем flash, размонтируем устройство и прочитаем то же значение после нового монтирования. Буферы дескрипторов и кэша выделяются с подходящим выравниванием через malloc и освобождаются после размонтирования.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.lm3&lang=ru&ref=main#line-1)

- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L335)

  Скопируйте указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости.

  **Форма вызова [`apr_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L335):**

  ```lm2
  fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если новый файл уже существует, его содержимое будет перезаписано.

  </details>

  **Реализация C:** [copy.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=ru#line-99)

  Источник: [apr_file_io.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-291) · [Адаптер LMX: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-309) · [apr_file_io.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-303) · [Адаптер LMX: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_622f6a0911a2975c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1110)

  Перенесите все измененные данные файла на диск.

  **Форма вызова [`apr_file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1110):**

  ```lm2
  fs\apr\file_datasync(input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-312) · [unix/readwrite.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-377) · [win32/readwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-729)

  Источник: [apr_file_io.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-611) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104) · [apr_file_io.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-615) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a844364560d5893).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1116)

  Очистите buffer файла.

  **Форма вызова [`apr_file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1116):**

  ```lm2
  fs\apr\file_flush(input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-284) · [unix/readwrite.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-338) · [win32/readwrite.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-689)

  Источник: [apr_file_io.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-599) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104) · [apr_file_io.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-603) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_16b398c43792622f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L199)

  Создайте жесткую ссылку на указанный файл. Оба файла должны находиться на одном устройстве.

  **Форма вызова [`apr_file_link`](../../docs/core_catalog/bindings/fs.lm2#L199):**

  ```lm2
  fs\apr\file_link(input_from_path input_to_path)
  ```

  **Реализация C — варианты исходников:** [unix/open.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-409) · [win32/open.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-588)

  Источник: [apr_file_io.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-282) · [Адаптер LMX: fs.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-192) · [apr_file_io.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-288) · [Адаптер LMX: fs.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_7a67f89a6fdcaa8e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7)

  Запишите string в файл, используя format printf. ... Значения, подставляемые в string format

  **Результат:** Количество записанных byte

  **Форма вызова `apr_file_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C — варианты исходников:** [os2/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-353) · [unix/readwrite.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-512) · [win32/readwrite.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-752)

  Источник: [apr_file_io.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-836) · [Описание LMX: platform_extra_apr.lmx:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-378) · [apr_file_io.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-843) · [Описание LMX: platform_extra_apr.lmx:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6556b8497bfb4ee7).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L212)

  Записать символ в указанный файл.

  **Форма вызова [`apr_file_putc`](../../docs/core_catalog/bindings/fs.lm2#L212):**

  ```lm2
  fs\apr\file_putc(input_ch input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-222) · [unix/readwrite.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-288) · [win32/readwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-544)

  Источник: [apr_file_io.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-560) · [Адаптер LMX: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-204) · [apr_file_io.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-565) · [Адаптер LMX: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dabc8e32d904d8aa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L408)

  Запишите string в указанный файл.

  **Форма вызова [`apr_file_puts`](../../docs/core_catalog/bindings/fs.lm2#L408):**

  ```lm2
  fs\apr\file_puts(input_str input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-275) · [unix/readwrite.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-308) · [win32/readwrite.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-576)

  Источник: [apr_file_io.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-592) · [Адаптер LMX: fs.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-400) · [apr_file_io.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-597) · [Адаптер LMX: fs.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8b179abc63941d00).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L441)

  Удалить указанный файл. Если файл открыт, он не будет удален, пока не будут закрыты все instance.

  **Форма вызова [`apr_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L441):**

  ```lm2
  fs\apr\file_remove(input_path input_pool)
  ```

  **Реализация C — варианты исходников:** [os2/open.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-154) · [unix/open.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-258) · [win32/open.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-508)

  Источник: [apr_file_io.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-260) · [Адаптер LMX: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-425) · [apr_file_io.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-267) · [Адаптер LMX: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70800fd3450d4b86).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L349)

  Переименуйте указанный файл.

  **Форма вызова [`apr_file_rename`](../../docs/core_catalog/bindings/fs.lm2#L349):**

  ```lm2
  fs\apr\file_rename(input_from_path input_to_path input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если файл существует в новом месте, он будет перезаписан.  Перемещение файлов или каталогов между устройствами может оказаться невозможным.

  </details>

  **Реализация C — варианты исходников:** [os2/open.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=ru#line-162) · [unix/open.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=ru#line-268) · [win32/open.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=ru#line-531)

  Источник: [apr_file_io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-269) · [Адаптер LMX: fs.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-340) · [apr_file_io.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-278) · [Адаптер LMX: fs.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_03437c3735bb5f9b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1122)

  Перенесите все измененные данные и метаданные файла на диск.

  **Форма вызова [`apr_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1122):**

  ```lm2
  fs\apr\file_sync(input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/readwrite.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-307) · [unix/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-353) · [win32/readwrite.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-714)

  Источник: [apr_file_io.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-605) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104) · [apr_file_io.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-609) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2eba101bfc2753c6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L522)

  Записать данные в указанный файл. apr_file_write() будет записывать указанное количество byte, но не больше. Если OS не может записать столько byte, он запишет столько, сколько сможет. Третий argument изменен, чтобы отразить * количество записанных byte.

  **Форма вызова [`apr_file_write`](../../docs/core_catalog/bindings/fs.lm2#L522):**

  ```lm2
  fs\apr\file_write(input_thefile input_buf input_nbytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возможна запись как byte, так и возврат ошибки.  #APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [os2/readwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-125) · [unix/readwrite.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-147) · [win32/readwrite.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-368)

  Источник: [apr_file_io.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-456) · [Адаптер LMX: fs.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-510) · [apr_file_io.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-471) · [Адаптер LMX: fs.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb33ed27d5708a6e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L505)

  Запишите данные в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_write_full() будет записывать указанное количество byte, но не больше. Если OS не может записать такое количество byte, процесс/thread будет заблокирован до тех пор, пока они не смогут быть записаны. Исключительная ошибка, такая как "out of space" или "pipe closed", завершится ошибкой.

  **Форма вызова [`apr_file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L505):**

  ```lm2
  fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возможна запись как byte, так и возврат ошибки.  А если *bytes_written меньше нбайт, возвращается сопутствующая ошибка _always_.

  #APR_EINTR никогда не возвращается.

  </details>

  **Реализация C:** [fullrw.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-42)

  Источник: [apr_file_io.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-517) · [Адаптер LMX: fs.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-490) · [apr_file_io.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-537) · [Адаптер LMX: fs.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_defbdecafd6ab312).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L656)

  Записать данные из array iovec в указанный файл. Возможна запись как byte, так и возврат ошибки. #APR_EINTR никогда не возвращается.

  **Форма вызова [`apr_file_writev`](../../docs/core_catalog/bindings/fs.lm2#L656):**

  ```lm2
  fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  apr_file_writev() доступен, даже если базовая операционная система не поддерживает writev().

  </details>

  **Реализация C — варианты исходников:** [os2/readwrite.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=ru#line-198) · [unix/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=ru#line-227) · [win32/readwrite.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=ru#line-521)

  Источник: [apr_file_io.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-474) · [Адаптер LMX: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-642) · [apr_file_io.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-489) · [Адаптер LMX: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3886f11bc50ef52a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L667)

  Запишите данные из array iovec в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_writev_full() доступен, даже если базовая операционная система не поддерживает writev().

  **Форма вызова [`apr_file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L667):**

  ```lm2
  fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
  ```

  **Реализация C:** [fullrw.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=ru#line-65)

  Источник: [apr_file_io.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-543) · [Адаптер LMX: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-642) · [apr_file_io.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-556) · [Адаптер LMX: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_263aea955ed78401).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1682)

  Выделить файлу непрерывный блок

  **Форма вызова [`f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1682):**

  ```lm2
  fs\fatfs\f_expand(input_fp input_fsz input_opt)
  ```

  **Реализация C:** [ff.c:5731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5731)

  Источник: [ff.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-348) · [Адаптер LMX: fs.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1672) · [ff.c:5732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5732)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_d54c3636327add94).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1716)

  Пересылать данные в stream

  **Форма вызова [`f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1716):**

  ```lm2
  fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
  ```

  **Реализация C:** [ff.c:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5827)

  Источник: [ff.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-347) · [Адаптер LMX: fs.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1704) · [ff.c:5831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5831)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_b164a46a855ab0ee).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_printf`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba)

  Поместите форматированную string в файл

  **Форма вызова `f_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [ff.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7063)

  Источник: [ff.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-355) · [Описание LMX: storage_extra_fatfs.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-73) · [ff.c:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7064)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_2dd15c3e258451ba).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1577)

  Поместить символ в файл

  **Форма вызова [`f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1577):**

  ```lm2
  fs\fatfs\f_putc(input_c input_fp)
  ```

  **Реализация C:** [ff.c:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6900)

  Источник: [ff.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-353) · [Адаптер LMX: fs.lm2:1569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1569) · [ff.c:6901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6901)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_0a164f301bf89b8c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1818)

  Поместите string в файл

  **Форма вызова [`f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1818):**

  ```lm2
  fs\fatfs\f_puts(input_str input_cp)
  ```

  **Реализация C:** [ff.c:6920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6920)

  Источник: [ff.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-354) · [Адаптер LMX: fs.lm2:1810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1810) · [ff.c:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6922)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_d1566d0689001688).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1952)

  Переименовать/переместить файл или каталог

  **Форма вызова [`f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1952):**

  ```lm2
  fs\fatfs\f_rename(input_path_old input_path_new)
  ```

  **Реализация C:** [ff.c:5266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5266)

  Источник: [ff.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-337) · [Адаптер LMX: fs.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1945) · [ff.c:5268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5268)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_88250c5e2d917287).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1924)

  Очистить кэшированные данные записывающего файла

  **Форма вызова [`f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1924):**

  ```lm2
  fs\fatfs\f_sync(input_fp)
  ```

  **Реализация C:** [ff.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4223)

  Источник: [ff.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-329) · [Адаптер LMX: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1912) · [ff.c:4224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_70c715ab40f8b4d8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1930)

  Обрезать файл

  **Форма вызова [`f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1930):**

  ```lm2
  fs\fatfs\f_truncate(input_fp)
  ```

  **Реализация C:** [ff.c:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5041)

  Источник: [ff.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-328) · [Адаптер LMX: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1912) · [ff.c:5042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5042)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_414c58f1bb7b512d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1980)

  Удалить существующий файл или каталог

  **Форма вызова [`f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1980):**

  ```lm2
  fs\fatfs\f_unlink(input_path)
  ```

  **Реализация C:** [ff.c:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5092)

  Источник: [ff.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-336) · [Адаптер LMX: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1956) · [ff.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5093)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_cb32b6184aa1540f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L1699)

  Записать данные в файл

  **Форма вызова [`f_write`](../../docs/core_catalog/bindings/fs.lm2#L1699):**

  ```lm2
  fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
  ```

  **Реализация C:** [ff.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4102)

  Источник: [ff.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-326) · [Адаптер LMX: fs.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1687) · [ff.c:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4105)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_39ebf2fc77beda30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

  <a id="scenario-more_data_fatfs_memory_disk"></a>
  **Сохранить файл FAT на диске в памяти**

  Отформатируем массив как FAT-том и подключим его через обработчики секторов. Каждый сектор занимает 512 байтов; проверки границ ограничивают доступ выделенным диском.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_fatfs.lm2"

  FatfsMemoryDisk:
      return: int
      run:
          fs\fatfs\FATFS: filesystem
          fs\fatfs\FIL: file
          FatfsNative\FormatOptions: options
          Standard\memset(@options, 0, sizeof(options))
          [4096]uint8_t: work
          [6]char: output
          Standard\memset(@output[0], 0, 6)
          uint: transferred := 0
          options\fmt := FatfsNative\FM_FAT() | FatfsNative\FM_SFD()
          FatfsNative\resetMemoryDisk()
          Standard\assert(fs\f_mkfs("0:", @options, @work[0], 4096) = FatfsNative\FR_OK())
          Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
          Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_CREATE_ALWAYS() | FatfsNative\FA_WRITE()) = FatfsNative\FR_OK())
          Standard\assert(fs\f_write(@file, "hello", 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
          Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
          Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
          Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_READ()) = FatfsNative\FR_OK())
          Standard\assert(fs\f_read(@file, @output[0], 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
          Standard\assert(Standard\strcmp(@output[0], "hello") = 0)
          Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
          Standard\puts("FAT memory disk VALUE.TXT: hello")
          return: 0
  ```

  Запишем hello в VALUE.TXT, повторно смонтируем том и прочитаем пять байтов. Число переданных байтов проверяется отдельно от кода успешной операции.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.lm3&lang=ru&ref=main#line-1)

- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2268)

  **Форма вызова [`gb_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2268):**

  ```lm2
  fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7931) · [Адаптер LMX: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260) · [gb.h:7998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7998) · [Адаптер LMX: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)

  Источник: [gb.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2059) · [Адаптер LMX: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1559058ac8a22cb6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2059 (gb: gb_file_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2059) · [Адаптер LMX: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2260)

- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2094)

  **Форма вызова [`gb_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2094):**

  ```lm2
  fs\gb\file_remove(input_filename)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7969) · [Адаптер LMX: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089) · [gb.h:8025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8025) · [Адаптер LMX: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)

  Источник: [gb.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2061) · [Адаптер LMX: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a60b72607ee02635).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2061 (gb: gb_file_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2061) · [Адаптер LMX: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2089)

- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2412)

  **Форма вызова [`gb_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2412):**

  ```lm2
  fs\gb\file_truncate(input_file input_size)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7841) · [Адаптер LMX: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405) · [gb.h:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7894) · [Адаптер LMX: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)

  Источник: [gb.h:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2039) · [Адаптер LMX: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7fa0e0d40894c993).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2039 (gb: gb_file_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2039) · [Адаптер LMX: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2405)

- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L2314)

  **Форма вызова [`gb_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2314):**

  ```lm2
  fs\gb\file_write(input_file input_buffer input_size)
  ```

  **Реализация в заголовке:** [gb.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7791) · [Адаптер LMX: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)

  Источник: [gb.h:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2036) · [Адаптер LMX: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e49789aceb5d7098).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2036 (gb: gb_file_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2036) · [Адаптер LMX: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2305)

- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2330)

  **Форма вызова [`gb_file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2330):**

  ```lm2
  fs\gb\file_write_at(input_file input_buffer input_size input_offset)
  ```

  **Реализация в заголовке:** [gb.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7758) · [Адаптер LMX: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)

  Источник: [gb.h:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2029) · [Адаптер LMX: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_96319c4b6766be36).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2029 (gb: gb_file_write_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2029) · [Адаптер LMX: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2319)

- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2348)

  **Форма вызова [`gb_file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2348):**

  ```lm2
  fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
  ```

  **Реализация в заголовке:** [gb.h:7748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7748) · [Адаптер LMX: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)

  Источник: [gb.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2027) · [Адаптер LMX: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_24ae88842ef7d9bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2027 (gb: gb_file_write_at_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2027) · [Адаптер LMX: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2335)

- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2934)

  Синхронизировать файл в storage

  **Форма вызова [`lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2934):**

  ```lm2
  fs\littlefs\lfs_file_sync(input_lfs input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любые ожидающие записи записываются в storage.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6203)

  Источник: [lfs.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-604) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912) · [lfs.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-608) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_fbd86351756b9f08).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:608 (littlefs: lfs_file_sync)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-608) · [Адаптер LMX: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2912)

- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L3022)

  Усекает размер файла до указанного размера

  **Форма вызова [`lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L3022):**

  ```lm2
  fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6273)

  Источник: [lfs.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3012) · [lfs.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-639) · [Адаптер LMX: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3012)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_aaa6f67f738228e6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:639 (littlefs: lfs_file_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-639) · [Адаптер LMX: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3012)

- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L3007)

  Записать данные в файл

  **Форма вызова [`lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L3007):**

  ```lm2
  fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Принимает buffer и размер, указывающие данные для записи. Фактически файл не будет обновляться в storage до тех пор, пока не будет вызвана синхронизация или закрытие.

  Возвращает количество записанных byte или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6237)

  Источник: [lfs.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-618) · [Адаптер LMX: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2995) · [lfs.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-624) · [Адаптер LMX: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2995)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9de086690de004a7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:624 (littlefs: lfs_file_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-624) · [Адаптер LMX: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2995)

  <a id="scenario-more_data_littlefs_remount"></a>
  **Сохранить файл littlefs после повторного монтирования**

  Создадим littlefs на модели флеш-памяти в обычном массиве байтов. Обработчики чтения, записи и стирания проверяют границы; программирование меняет биты только из единицы в нуль.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_littlefs.lm2"

  LittlefsRemount:
      return: int
      run:
          fs\littlefs\lfs_t: filesystem
          fs\littlefs\lfs_file_t: file
          [7]char: output
          Standard\memset(@output[0], 0, 7)
          LittlefsNative\resetMemoryDevice()
          Standard\assert(fs\lfs_format(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_CREAT() | LittlefsNative\LFS_O_WRONLY()) = 0)
          Standard\assert(fs\lfs_file_write(@filesystem, @file, "abc123", 6) = 6)
          Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
          Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_RDONLY()) = 0)
          Standard\assert(fs\lfs_file_read(@filesystem, @file, @output[0], 6) = 6 && Standard\strcmp(@output[0], "abc123") = 0)
          Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
          Standard\puts("littlefs after remount: abc123")
          return: 0
  ```

  После записи abc123 размонтируем и заново смонтируем файловую систему. Чтение возвращает те же шесть байтов, что подтверждает сохранение данных в модели устройства.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.lm3&lang=ru&ref=main#line-1)

- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2685)

  Удаляет файл или каталог

  **Форма вызова [`lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2685):**

  ```lm2
  fs\littlefs\lfs_remove(input_lfs input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При удалении каталога он должен быть пустым.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6054)

  Источник: [lfs.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670) · [lfs.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-510) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_7e16810b5cc7fb9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:510 (littlefs: lfs_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-510) · [Адаптер LMX: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2670)

- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2729)

  Удаляет пользовательский атрибут

  **Форма вызова [`lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2729):**

  ```lm2
  fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если атрибут не найден, ничего не происходит.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6134)

  Источник: [lfs.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-557) · [Адаптер LMX: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2719) · [lfs.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-562) · [Адаптер LMX: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2719)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_605604dc0f4d5f20).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:562 (littlefs: lfs_removeattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-562) · [Адаптер LMX: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2719)

- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2699)

  Переименуйте или переместите файл или каталог

  **Форма вызова [`lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2699):**

  ```lm2
  fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если пункт назначения существует, он должен соответствовать type источника.
  Если местом назначения является каталог, он должен быть пустым.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6070)

  Источник: [lfs.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690) · [lfs.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-520) · [Адаптер LMX: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_165f07a9105c62e7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:520 (littlefs: lfs_rename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-520) · [Адаптер LMX: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690)

<a id="purpose-metadata"></a>
## Атрибуты, права и сведения о файлах

Метаданные описывают размер, тип, права и временные отметки файла. Блокировки управляют совместным доступом, а сведения о буфере относятся к открытому дескриптору.

| Аргументы | Назначение и использование |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `path`, `filepath`, `fname`, `name` | Путь объекта; old/new или from/to различают источник и назначение перемещения/копирования. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | Метаданные/атрибуты файла и маска запрашиваемых полей; mtime задаёт время изменения, total/used получают ёмкость и занятый объём хранилища. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3751)

  Запрос размера файла в контейнере хранения.

  **Результат:** true, если файл может быть запрошен, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3751):**

  ```lm2
  fs\sdl\GetStorageFileSize(input_storage input_path input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ReadStorageFile
  са: SDL_StorageReady

  </details>

  **Реализация C:** [SDL_storage.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=ru#line-227)

  Источник: [SDL_storage.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-467) · [Адаптер LMX: fs.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3740) · [SDL_storage.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=ru#line-481) · [Адаптер LMX: fs.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12abf134a1feb7ab).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetStorageFileSize](https://wiki.libsdl.org/SDL3/SDL_GetStorageFileSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4226)

  Получает статус файла по дескриптору файла

  **Форма вызова [`SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4226):**

  ```lm2
  fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
  ```

  **Реализация C:** [spiffs_hydrogen.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-817)

  Источник: [spiffs.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-516) · [Адаптер LMX: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216) · [spiffs.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-522) · [Адаптер LMX: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_5234e69ce0b9efd2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:522 (spiffs: SPIFFS_fstat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-522) · [Адаптер LMX: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216)

- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4159)

  Обновляет метаданные файла

  **Форма вызова [`SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4159):**

  ```lm2
  fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1011)

  Источник: [spiffs.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-555) · [Адаптер LMX: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149) · [spiffs.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-561) · [Адаптер LMX: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_460b0907e5239997).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:561 (spiffs: SPIFFS_fupdate_meta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-561) · [Адаптер LMX: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149)

- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4077)

  Возвращает общее количество доступных byte и количество использованных byte. Это приблизительная оценка, которая зависит от того, много ли файлов с небольшим количеством данных или мало файлов с большим количеством данных. NB: Если использованное количество byte превышает общее количество byte, должен запуститься SPIFFS_check. Это указывает на потерю мощности в разгар событий. В худшем случае (повторяющиеся сбои питания при исправлении или сборке мусора) вам, возможно, придется удалить некоторые файлы.

  **Форма вызова [`SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4077):**

  ```lm2
  fs\spiffs\SPIFFS_info(input_fs input_total input_used)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1174)

  Источник: [spiffs.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-607) · [Адаптер LMX: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065) · [spiffs.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-619) · [Адаптер LMX: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_2736da3112d6b159).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:619 (spiffs: SPIFFS_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-619) · [Адаптер LMX: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065)

- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3979)

  Получает статус файла по пути

  **Форма вызова [`SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3979):**

  ```lm2
  fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
  ```

  **Реализация C:** [spiffs_hydrogen.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-795)

  Источник: [spiffs.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-508) · [Адаптер LMX: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969) · [spiffs.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_3e398e7ee15d5ca2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:514 (spiffs: SPIFFS_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969)

- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3947)

  Обновляет метаданные файла

  **Форма вызова [`SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3947):**

  ```lm2
  fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
  ```

  **Реализация C:** [spiffs_hydrogen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-971)

  Источник: [spiffs.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-547) · [Адаптер LMX: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937) · [spiffs.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-553) · [Адаптер LMX: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_ecabda1cb65f9601).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:553 (spiffs: SPIFFS_update_meta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-553) · [Адаптер LMX: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937)

- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1100)

  Получить размер любого buffer для указанного file handle apr.

  **Форма вызова [`apr_file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1100):**

  ```lm2
  fs\apr\file_buffer_size_get(input_thefile)
  ```

  **Реализация C — варианты исходников:** [os2/buffer.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=ru#line-56) · [unix/buffer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=ru#line-57) · [win32/buffer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=ru#line-62)

  Источник: [apr_file_io.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-670) · [Адаптер LMX: fs.lm2:1094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1094) · [apr_file_io.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-674) · [Адаптер LMX: fs.lm2:1094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2e8365ad0dce8f9f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L697)

  получить статистику указанного файла.

  **Форма вызова [`apr_file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L697):**

  ```lm2
  fs\apr\file_info_get(input_finfo input_wanted input_thefile)
  ```

  **Реализация C — варианты исходников:** [netware/filestat.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-107) · [os2/filestat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-89) · [unix/filestat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-151) · [win32/filestat.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-486)

  Источник: [apr_file_io.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-924) · [Адаптер LMX: fs.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-687) · [apr_file_io.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-930) · [Адаптер LMX: fs.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_52bf3629dbf4a40b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L537)

  Установить lock указанного открытого файла. lock может быть рекомендательной или принудительной, по усмотрению платформы. lock применяется к файлу в целом, а не к определенному диапазону. lock устанавливаются для каждого thread/процесса; вторая lock того же thread не будет блокироваться.

  **Форма вызова [`apr_file_lock`](../../docs/core_catalog/bindings/fs.lm2#L537):**

  ```lm2
  fs\apr\file_lock(input_thefile input_type)
  ```

  **Реализация C — варианты исходников:** [netware/flock.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=ru#line-21) · [os2/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=ru#line-19) · [unix/flock.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=ru#line-26) · [win32/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=ru#line-19)

  Источник: [apr_file_io.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-789) · [Адаптер LMX: fs.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-527) · [apr_file_io.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-798) · [Адаптер LMX: fs.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a143e04bc1047cbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L304)

  Установите время указанного файла.

  **Форма вызова [`apr_file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L304):**

  ```lm2
  fs\apr\file_mtime_set(input_fname input_mtime input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: платформы, которые не реализуют эту функцию, вернутся
  #APR_ENOTIMPL.

  </details>

  **Реализация C — варианты исходников:** [netware/filestat.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-376) · [os2/filestat.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-225) · [unix/filestat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-240) · [win32/filestat.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-868)

  Источник: [apr_file_io.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-883) · [Адаптер LMX: fs.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-294) · [apr_file_io.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-891) · [Адаптер LMX: fs.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bdefca3781d3a09d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L620)

  Получите значение timeout для канала или управляйте состоянием блокировки.

  **Форма вызова [`apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L620):**

  ```lm2
  fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
  ```

  **Реализация C — варианты исходников:** [netware/pipe.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-90) · [os2/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-197) · [unix/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-127) · [win32/pipe.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-58)

  Источник: [apr_file_io.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-770) · [Адаптер LMX: fs.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-612) · [apr_file_io.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-775) · [Адаптер LMX: fs.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_12df88ef2f19ba88).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L455)

  Установите значение timeout для канала или управляйте состоянием блокировки.

  **Форма вызова [`apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L455):**

  ```lm2
  fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
  ```

  **Реализация C — варианты исходников:** [netware/pipe.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=ru#line-71) · [os2/pipe.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=ru#line-174) · [unix/pipe.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=ru#line-108) · [win32/pipe.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=ru#line-38)

  Источник: [apr_file_io.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-778) · [Адаптер LMX: fs.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-446) · [apr_file_io.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-784) · [Адаптер LMX: fs.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dab7da466f853bde).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1128)

  Удалите все недействующие lock файла.

  **Форма вызова [`apr_file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1128):**

  ```lm2
  fs\apr\file_unlock(input_thefile)
  ```

  **Реализация C — варианты исходников:** [netware/flock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=ru#line-33) · [os2/flock.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=ru#line-30) · [unix/flock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=ru#line-85) · [win32/flock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=ru#line-65)

  Источник: [apr_file_io.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-800) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104) · [apr_file_io.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=ru#line-804) · [Адаптер LMX: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bb8e3cd0d573fbdb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L715)

  получить статистику указанного файла. Файл указывается по имени вместо использования предварительно открытого файла.

  **Форма вызова [`apr_stat`](../../docs/core_catalog/bindings/fs.lm2#L715):**

  ```lm2
  fs\apr\stat(input_finfo input_fname input_wanted input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если возвращается `APR_INCOMPLETE`, все field в `finfo` могут быть не заполнены, и вам необходимо проверить bitmask `finfo`->valid, чтобы убедиться, что там есть то, что вы ищете.

  </details>

  **Реализация C — варианты исходников:** [netware/filestat.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=ru#line-313) · [os2/filestat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=ru#line-134) · [unix/filestat.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=ru#line-284) · [win32/filestat.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=ru#line-573)

  Источник: [apr_file_info.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-215) · [Адаптер LMX: fs.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-702) · [apr_file_info.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=ru#line-229) · [Адаптер LMX: fs.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_87070d34a5343c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1790)

  Изменить атрибут файла/каталога

  **Форма вызова [`f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1790):**

  ```lm2
  fs\fatfs\f_chmod(input_path input_attr input_mask)
  ```

  **Реализация C:** [ff.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5390)

  Источник: [ff.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-339) · [Адаптер LMX: fs.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1781) · [ff.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5392)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_cede3b1efc930057).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1831)

  Получить статус файла

  **Форма вызова [`f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1831):**

  ```lm2
  fs\fatfs\f_stat(input_path input_fno)
  ```

  **Реализация C:** [ff.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4907)

  Источник: [ff.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-338) · [Адаптер LMX: fs.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1823) · [ff.c:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4909)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_04909a77c6946780).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1859)

  Изменить timestamp файла/каталога

  **Форма вызова [`f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1859):**

  ```lm2
  fs\fatfs\f_utime(input_path input_fno)
  ```

  **Реализация C:** [ff.c:5439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5439)

  Источник: [ff.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-340) · [Адаптер LMX: fs.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1851) · [ff.c:5441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_423a51211db1ed86).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2104)

  Должны ли они иметь разные имена, поскольку они не принимают gbFile * ???

  **Форма вызова [`gb_file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2104):**

  ```lm2
  fs\gb\file_exists(input_filepath)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7853) · [Адаптер LMX: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098) · [gb.h:7901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7901) · [Адаптер LMX: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)

  Источник: [gb.h:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2056) · [Адаптер LMX: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098) · [gb.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2057) · [Адаптер LMX: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3a32827dc94ed59b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2057 (gb: gb_file_exists)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2057) · [Адаптер LMX: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2098)

- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2113)

  **Форма вызова [`gb_file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2113):**

  ```lm2
  fs\gb\file_last_write_time(input_filepath)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7909) · [Адаптер LMX: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108) · [gb.h:7986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7986) · [Адаптер LMX: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)

  Источник: [gb.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2058) · [Адаптер LMX: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b14ce91ae27718ea).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2058 (gb: gb_file_last_write_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2058) · [Адаптер LMX: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2108)

- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L2502)

  **Форма вызова [`gb_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2502):**

  ```lm2
  fs\gb\file_size(input_file)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7835) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492) · [gb.h:7885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-7885) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  Источник: [gb.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2037) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a7fae2b54f384058).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2037 (gb: gb_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2037) · [Адаптер LMX: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2492)

- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1886)

  function RTC (предоставляется пользователем)

  **Форма вызова [`get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1886):**

  ```lm2
  fs\fatfs\get_fattime()
  ```

  Источник: [ff.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-376) · [Адаптер LMX: fs.lm2:1880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1880) · [ff.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-378) · [Адаптер LMX: fs.lm2:1880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1880)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_6ece739b2b358b5c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2946)

  Вернуть размер файла

  **Форма вызова [`lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2946):**

  ```lm2
  fs\littlefs\lfs_file_size(input_lfs input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
  Возвращает размер файла или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6319)

  Источник: [lfs.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-654) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938) · [lfs.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-658) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_184f71b945ba3346).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:658 (littlefs: lfs_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-658) · [Адаптер LMX: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2938)

- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3127)

  Находит текущий размер файловой системы

  **Форма вызова [`lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3127):**

  ```lm2
  fs\littlefs\lfs_fs_size(input_lfs)
  ```

  <a id="worked-capi_2b2c64b0a60be730"></a>
  **Пример на LMX · `lfs_fs_size`**

  Соберём входные данные для `lfs_fs_size` в одном описании метода.

  ```lm2
  ReadLfsFsSize:
      @fs\littlefs\lfs_t: lfs
      return: fs\littlefs\lfs_ssize_t
      run:
          return: fs\littlefs\lfs_fs_size(lfs)
  ```

  При вызове `run` получим значение типа `lfs_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Результат — это лучшее из возможного. Если файлы имеют общую structure COW, возвращаемый размер может быть больше, чем фактический размер файловой системы.

  Возвращает количество выделенных блоков или отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6451)

  Источник: [lfs.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-719) · [Адаптер LMX: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3121) · [lfs.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-725) · [Адаптер LMX: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3121)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2b2c64b0a60be730).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:725 (littlefs: lfs_fs_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-725) · [Адаптер LMX: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3121)

- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3069)

  Операции файловой системы на уровне файловой системы

  **Форма вызова [`lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3069):**

  ```lm2
  fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Найдите на диске информацию о файловой системе

  Заполняет structure fsinfo на основе файловой системы, найденной на диске.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6437)

  Источник: [lfs.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-711) · [Адаптер LMX: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3061) · [lfs.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-717) · [Адаптер LMX: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3061)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_d3841decb195e8a7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:717 (littlefs: lfs_fs_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-717) · [Адаптер LMX: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3061)

- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2767)

  Получить пользовательский атрибут

  **Форма вызова [`lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2767):**

  ```lm2
  fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если при чтении сохраненный атрибут меньше buffer, он будет дополнен нулями. Если сохраненный атрибут больше, он будет автоматически усечен. Если атрибут не найден, возвращается ошибка LFS_ERR_NOATTR и buffer заполняется нулями.

  Возвращает размер атрибута или отрицательный error code в случае сбоя.
  Обратите внимание: возвращаемый размер — это размер атрибута на диске, независимо от размера buffer. Это можно использовать для динамического выделения buffer или проверки его существования.

  </details>

  **Реализация C:** [lfs.c:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6099)

  Источник: [lfs.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2753) · [lfs.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-541) · [Адаптер LMX: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2753)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_980354c31342d150).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:541 (littlefs: lfs_getattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-541) · [Адаптер LMX: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2753)

- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2748)

  Установить пользовательские атрибуты

  **Форма вызова [`lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2748):**

  ```lm2
  fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если атрибут не найден, он будет создан неявно.

  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6116)

  Источник: [lfs.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-545) · [Адаптер LMX: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2734) · [lfs.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-552) · [Адаптер LMX: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2734)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9c2b2494b2cf7a90).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:552 (littlefs: lfs_setattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-552) · [Адаптер LMX: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2734)

- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2714)

  Найти информацию о файле или каталоге

  **Форма вызова [`lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2714):**

  ```lm2
  fs\littlefs\lfs_stat(input_lfs input_path input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполняет информационную structure на основе указанного файла или каталога.
  Возвращает отрицательный error code в случае сбоя.

  </details>

  **Реализация C:** [lfs.c:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6085)

  Источник: [lfs.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-523) · [Адаптер LMX: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2704) · [lfs.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-527) · [Адаптер LMX: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_627816752992aa9c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:527 (littlefs: lfs_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-527) · [Адаптер LMX: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2704)

<a id="purpose-support"></a>
## Буферы, память и преобразования

Вспомогательные функции рассчитывают память дескрипторов и cache, сопоставляют индексы с байтами и читают ошибки. Размер буфера и число обработанных байтов остаются отдельными значениями.

| Аргументы | Назначение и использование |
| --- | --- |
| `fs`, `fh` | Файловая система, storage или открытый файл/каталог. Дескриптор продолжают использовать с тем API, которое его открыло. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Размеры/выравнивание служебных областей, карта страниц и диапазон байтов либо преобразуемый символ кодовой страницы. CRC получает байты и предыдущее состояние суммы. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4366)

  Возвращает количество byte, необходимое для buffer cache, учитывая количество страниц cache.

  **Форма вызова [`SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4366):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
  ```

  **Реализация C:** [spiffs_hydrogen.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-20)

  Источник: [spiffs.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-811) · [Адаптер LMX: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358) · [spiffs.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-815) · [Адаптер LMX: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_987d276ada44983a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:815 (spiffs: SPIFFS_buffer_bytes_for_cache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-815) · [Адаптер LMX: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358)

- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4354)

  Возвращает количество byte, необходимое для buffer file descriptor при заданном количестве file descriptor.

  **Форма вызова [`SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4354):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-16)

  Источник: [spiffs.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-804) · [Адаптер LMX: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346) · [spiffs.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-808) · [Адаптер LMX: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbd45b4bc8c53f12).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:808 (spiffs: SPIFFS_buffer_bytes_for_filedescs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-808) · [Адаптер LMX: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346)

- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4327)

  Служебная function для получения количества записей spiffs_page_ix, которые должен содержать buffer карты, чтобы сопоставить заданный объем данных файла в byte. См. function SPIFFS_ix_map и SPIFFS_ix_map_entries_to_bytes.

  **Результат:** необходимое количество элементов в array spiffs_page_ix, необходимое для отображения заданного количества byte в файле

  **Форма вызова [`SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4327):**

  ```lm2
  fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
  ```

  <a id="worked-capi_faad740fc7c28d8f"></a>
  **Пример на LMX · `SPIFFS_bytes_to_ix_map_entries`**

  Для участка файла длиной 4096 байт подготовлена таблица из 32 номеров страниц. Проверим её размер до заполнения.

  ```lm2
  fs\spiffs\u32_t: byteCount := 4096
  fs\spiffs\s32_t: entries := fs\spiffs\SPIFFS_bytes_to_ix_map_entries(volume byteCount)
  int: fits := entries > 0 && entries <= 32
  ```

  Функция учитывает размер страницы и запас на смещение внутри неё. Если `fits` равно 1, выделенных мест достаточно.

  **Реализация C:** [spiffs_hydrogen.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1416)

  Источник: [spiffs.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-770) · [Адаптер LMX: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317) · [spiffs.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-779) · [Адаптер LMX: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_faad740fc7c28d8f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:779 (spiffs: SPIFFS_bytes_to_ix_map_entries)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-779) · [Адаптер LMX: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317)

- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4429)

  Удаляет последнюю ошибку.

  **Форма вызова [`SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4429):**

  ```lm2
  fs\spiffs\SPIFFS_clearerr(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-179)

  Источник: [spiffs.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-570) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424) · [spiffs.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-574) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_cbb5602700c22c54).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:574 (spiffs: SPIFFS_clearerr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-574) · [Адаптер LMX: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4398)

  Возвращает последнюю ошибку последней операции с файлом.

  **Форма вызова [`SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4398):**

  ```lm2
  fs\spiffs\SPIFFS_errno(input_fs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-175)

  Источник: [spiffs.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-564) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-568) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_064dc8b54420982e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:568 (spiffs: SPIFFS_errno)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-568) · [Адаптер LMX: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4211)

  Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array.

  **Форма вызова [`SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4211):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array.

  Можно сопоставить весь файл или только его части. Карта index будет охватывать содержимое файла от offset argument до argument (offset+длина) включительно. Допустимо отображать более длинный диапазон, чем текущий размер файла.

  Карта будет заполняться по мере роста файла. При сборке мусора и перемещении страниц данных файла array карт будет автоматически обновляться. Не изменяйте array карты, поскольку он содержит ссылки на страницы данных.

  Изменение его извне приведет к повреждению любых будущих показаний с использованием этого file descriptor. Карта больше не будет использоваться, когда file descriptor закрыт или файл не сопоставлен. Это может быть полезно для получения более быстрого и более детерминированного времени при чтении больших файлов или при поиске и чтении большого количества файлов в файле.

  </details>

  **Реализация C:** [spiffs_hydrogen.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1296)

  Источник: [spiffs.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-718) · [Адаптер LMX: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192) · [spiffs.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_e299f66c1cbf6e30).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:745 (spiffs: SPIFFS_ix_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192)

- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4342)

  Служебная function для количества byte данных файла, которые могут быть сопоставлены при сопоставлении файла с buffer, имеющим заданное количество записей spiffs_page_ix. См. function SPIFFS_ix_map и SPIFFS_bytes_to_ix_map_entries.

  **Результат:** количество данных файла в byte, которые могут быть сопоставлены с учетом buffer карты, имеющего заданное количество записей spiffs_page_ix

  **Форма вызова [`SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4342):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1422)

  Источник: [spiffs.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-781) · [Адаптер LMX: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331) · [spiffs.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-790) · [Адаптер LMX: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_fd36db41e0b707f7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:790 (spiffs: SPIFFS_ix_map_entries_to_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-790) · [Адаптер LMX: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331)

- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4277)

  Перемещает offset для карты index, заданной в function SPIFFS_ix_map. Части или весь buffer карты будут перезаселены.

  **Форма вызова [`SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4277):**

  ```lm2
  fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1353)

  Источник: [spiffs.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-761) · [Адаптер LMX: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266) · [spiffs.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-768) · [Адаптер LMX: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_9164d3b0c2a61b3a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:768 (spiffs: SPIFFS_ix_remap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-768) · [Адаптер LMX: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266)

- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4121)

  Отменяет поиск по index из этого дескриптора файла. Все последующие чтения будут проходить как обычно, требуя чтения index первого уровня с физического носителя. Карта и buffer карты, заданные в function SPIFFS_ix_map, больше не будут ссылаться на spiffs. Нет строгой необходимости отменять сопоставление файла перед его закрытием, поскольку закрытие файла автоматически отменяет сопоставление.

  **Форма вызова [`SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4121):**

  ```lm2
  fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
  ```

  **Реализация C:** [spiffs_hydrogen.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1330)

  Источник: [spiffs.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-748) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-759) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#method-capi_0a84ba82c555a96d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:759 (spiffs: SPIFFS_ix_unmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-759) · [Адаптер LMX: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1457)

  Выделить блок memory

  **Форма вызова [`ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1457):**

  ```lm2
  fs\fatfs\ff_memalloc(input_msize)
  ```

  **Реализация C:** [ffsystem.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-17)

  Источник: [ff.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-394) · [Адаптер LMX: fs.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1451) · [ffsystem.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_16f5f86e9828ccbc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1896)

  Свободный блок memory

  **Форма вызова [`ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1896):**

  ```lm2
  fs\fatfs\ff_memfree(input_mblock)
  ```

  **Реализация C:** [ffsystem.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-25)

  Источник: [ff.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-395) · [Адаптер LMX: fs.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1891) · [ffsystem.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_db041e9eb754e70b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1515)

  Создать object синхронизации

  **Форма вызова [`ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1515):**

  ```lm2
  fs\fatfs\ff_mutex_create(input_vol)
  ```

  **Реализация C:** [ffsystem.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-79)

  Источник: [ff.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-398) · [Адаптер LMX: fs.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1509) · [ffsystem.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-80)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_70763e2c8a569165).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1530)

  Удаление object синхронизации

  **Форма вызова [`ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1530):**

  ```lm2
  fs\fatfs\ff_mutex_delete(input_vol)
  ```

  **Реализация C:** [ffsystem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-120)

  Источник: [ff.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-399) · [Адаптер LMX: fs.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1525) · [ffsystem.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_20112cada1e07768).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1536)

  Разблокировать object синхронизации

  **Форма вызова [`ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1536):**

  ```lm2
  fs\fatfs\ff_mutex_give(input_vol)
  ```

  **Реализация C:** [ffsystem.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-185)

  Источник: [ff.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1525) · [ffsystem.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_c9bc79d5ae9498a9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1521)

  Заблокировать object синхронизации

  **Форма вызова [`ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1521):**

  ```lm2
  fs\fatfs\ff_mutex_take(input_vol)
  ```

  **Реализация C:** [ffsystem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-152)

  Источник: [ff.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-400) · [Адаптер LMX: fs.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1509) · [ffsystem.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_399423854342c596).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1590)

  function поддержки LFN (определены в ffunicode.c)

  **Форма вызова [`ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1590):**

  ```lm2
  fs\fatfs\ff_oem2uni(input_oem input_cp)
  ```

  **Реализация C:** [ffunicode.c:10758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10758)

  Источник: [ff.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-382) · [Адаптер LMX: fs.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1582) · [ff.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-385) · [Адаптер LMX: fs.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1582)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_a0eb8380a2094c06).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1564)

  Преобразование кода Unicode в OEM

  **Форма вызова [`ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1564):**

  ```lm2
  fs\fatfs\ff_uni2oem(input_uni input_cp)
  ```

  **Реализация C:** [ffunicode.c:10735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10735)

  Источник: [ff.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-386) · [Адаптер LMX: fs.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1556) · [ffunicode.c:10737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10737)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_97db878b74e3c424).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1338)

  Преобразование верхнего регистра Юникода

  **Форма вызова [`ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1338):**

  ```lm2
  fs\fatfs\ff_wtoupper(input_uni)
  ```

  **Реализация C:** [ffunicode.c:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10780)

  Источник: [ff.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-387) · [Адаптер LMX: fs.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1332) · [ffunicode.c:10781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10781)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#method-capi_234f37c346faef77).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3242)

  Выровнять по ближайшему размеру, кратному размеру

  **Форма вызова [`lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3242):**

  ```lm2
  fs\littlefs\lfs_aligndown(input_a input_alignment)
  ```

  **Реализация в заголовке:** [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

  Источник: [lfs_util.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-134) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235) · [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_c67498f5d593b974).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:135 (littlefs: lfs_aligndown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3248)

  **Форма вызова [`lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3248):**

  ```lm2
  fs\littlefs\lfs_alignup(input_a input_alignment)
  ```

  **Реализация в заголовке:** [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

  Источник: [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_736ce293ff8efd3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:139 (littlefs: lfs_alignup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3235)

- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3084)

  Программная реализация CRC с небольшой справочной таблицей

  **Форма вызова [`lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3084):**

  ```lm2
  fs\littlefs\lfs_crc(input_crc input_buffer input_size)
  ```

  **Реализация C:** [lfs_util.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-17)

  **Реализация в заголовке:** [lfs_util.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-234) · [Адаптер LMX: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3074)

  Источник: [lfs_util.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-16) · [lfs_util.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-238) · [Адаптер LMX: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3074)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_f288d7d026fe4d39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:238 (littlefs: lfs_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-238) · [Адаптер LMX: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3074)

- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3197)

  Подсчитайте количество конечных двоичных нулей в lfs_ctz(0) , может быть неопределенным.

  **Форма вызова [`lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3197):**

  ```lm2
  fs\littlefs\lfs_ctz(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-159) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191) · [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2d0092af553b87ec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:161 (littlefs: lfs_ctz)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3094)

  Освободить memory, используется только в том случае, если buffer не предоставлены Littlefs.

  **Форма вызова [`lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3094):**

  ```lm2
  fs\littlefs\lfs_free(input_p)
  ```

  **Реализация в заголовке:** [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3089)

  Источник: [lfs_util.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-256) · [Адаптер LMX: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3089) · [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3089)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_9cca701c6004bf99).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:257 (littlefs: lfs_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3089)

- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3203)

  Преобразование между 32-битным прямым порядком байтов и собственным порядком

  **Форма вызова [`lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3203):**

  ```lm2
  fs\littlefs\lfs_frombe32(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-209) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191) · [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_bd152e8b78fa2fcd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:210 (littlefs: lfs_frombe32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3209)

  Преобразование между 32-битным прямым порядком байтов и собственным порядком

  **Форма вызова [`lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3209):**

  ```lm2
  fs\littlefs\lfs_fromle32(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-186) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191) · [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_58291d026c5bef02).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:187 (littlefs: lfs_fromle32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3138)

  Выделить memory, используется только в том случае, если для Littlefs не предоставлены buffer.

  **Форма вызова [`lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3138):**

  ```lm2
  fs\littlefs\lfs_malloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Littlefs current не имеет требований к alignment, поскольку он выделяет только buffer на уровне byte.

  </details>

  **Реализация в заголовке:** [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3132)

  Источник: [lfs_util.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-241) · [Адаптер LMX: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3132) · [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3132)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_e625f27624dd60c8).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:245 (littlefs: lfs_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3132)

- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3260)

  Встроенные function могут быть заменены более эффективными реализациями, специфичными для конкретной цепочки инструментов. LFS_NO_INTRINSICS возвращается к более дорогой базовой реализации C для целей отладки.

  **Форма вызова [`lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3260):**

  ```lm2
  fs\littlefs\lfs_max(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function мин/макс для unsigned 32-битных чисел

  </details>

  **Реализация в заголовке:** [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

  Источник: [lfs_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-121) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252) · [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_685b4aac2078dfa0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:126 (littlefs: lfs_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3266)

  **Форма вызова [`lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3266):**

  ```lm2
  fs\littlefs\lfs_min(input_a input_b)
  ```

  **Реализация в заголовке:** [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

  Источник: [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_2f4bbe1e1dcf2f49).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:130 (littlefs: lfs_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3252)

- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3215)

  Найдите наименьшую степень 2, большую или равную

  **Форма вызова [`lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3215):**

  ```lm2
  fs\littlefs\lfs_npw2(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-143) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191) · [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_3476f2a76bf94a23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:144 (littlefs: lfs_npw2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3221)

  Посчитайте количество двоичных единиц в

  **Форма вызова [`lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3221):**

  ```lm2
  fs\littlefs\lfs_popc(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-169) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191) · [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_809c15c037b7bbfc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:170 (littlefs: lfs_popc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3277)

  Найдите сравнение последовательностей a и b, это расстояние между a и b, игнорируя переполнение.

  **Форма вызова [`lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3277):**

  ```lm2
  fs\littlefs\lfs_scmp(input_a input_b)
  ```

  **Реализация в заголовке:** [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3270)

  Источник: [lfs_util.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-180) · [Адаптер LMX: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3270) · [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3270)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_6e6913024e7ed885).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:182 (littlefs: lfs_scmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3270)

- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3226)

  **Форма вызова [`lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3226):**

  ```lm2
  fs\littlefs\lfs_tobe32(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_c2e9f788e7390168).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:228 (littlefs: lfs_tobe32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3231)

  **Форма вызова [`lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3231):**

  ```lm2
  fs\littlefs\lfs_tole32(input_a)
  ```

  **Реализация в заголовке:** [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  Источник: [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_df9ba43deda98c35).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:205 (littlefs: lfs_tole32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3191)

<a id="example-capi_f288d7d026fe4d39"></a>
### Пример на LMX · `lfs_crc`

Для littlefs начнём CRC с 32 единиц в двоичной записи. Обработаем девять байтов ASCII `123456789`.

```lm2
CrcState:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0xFFFFFFFF
        size_t: count := 9
        return: fs\littlefs\lfs_crc(initial bytes count)
```

Состояние расчёта равно 873187033. Функция оставляет его без завершающей инверсии, поэтому можно продолжить вычисление на следующей порции.

[`lfs_crc`](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#method-capi_f288d7d026fe4d39) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L66) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L82)

**Практические примеры**

- [Сохранить файл littlefs после повторного монтирования](../../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#scenario-more_data_littlefs_remount)
