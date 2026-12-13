# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4542) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4655) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5550) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L3170) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4322) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5343) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Содержание

- [Выделение и освобождение памяти](#purpose-allocation)
- [Отображение и защита памяти](#purpose-mapping)
- [Копирование и сравнение байтов](#purpose-bytes)
- [Размеры и диагностика памяти](#purpose-status)

<a id="purpose-allocation"></a>
## Выделение и освобождение памяти

Размер и выравнивание относятся к выделяемому блоку; освобождение должно соответствовать способу его создания.

### Обработка памяти

Операции работают с явно заданным диапазоном памяти и размером.

| Аргументы | Назначение и применение |
| --- | --- |
| `mm` | Отображение файла APR, которое apr_mmap_delete снимает с памяти. |
| `m` | Сегмент общей памяти APR: apr_shm_delete удаляет связанное с ним имя ресурса и запрещает новые подключения; это не обычное освобождение блока памяти. |

SDL_GetNumAllocations вызывается без аргументов и возвращает число ещё не освобождённых выделений SDL.

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5488)

  Получите количество невыполненных (неосвобожденных) выделений.

  **Результат:** количество выделений или -1, если подсчет выделений отключен.

  **Форма вызова [`SDL_GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5488):**

  ```lm2
  os\memory\sdl\GetNumAllocations()
  ```

  <a id="worked-capi_900cb5182f3b5292"></a>
  **Пример на LMX · `SDL_GetNumAllocations`**

  Сравним результат `GetNumAllocations` с порогом 16, включая саму границу.

  ```lm2
  int: measured := os\memory\sdl\GetNumAllocations()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_malloc.c:6442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6442)

  Источник: [SDL_stdinc.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1625) · [Адаптер LMX: os.lm2:5481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5481) · [SDL_stdinc.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1635) · [Адаптер LMX: os.lm2:5481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_900cb5182f3b5292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumAllocations](https://wiki.libsdl.org/SDL3/SDL_GetNumAllocations) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4050)

  Удалить mmap'ed.

  **Форма вызова [`apr_mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4050):**

  ```lm2
  os\memory\apr\mmap_delete(input_mm)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-167) · [win32/mmap.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-156)

  Источник: [apr_mmap.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-148) · [Адаптер LMX: os.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4044) · [apr_mmap.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e551359168b3cee5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4140)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу.

  **Форма вызова [`apr_shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4140):**

  ```lm2
  os\memory\apr\shm_delete(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-103) · [os2/shm.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-80) · [unix/shm.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-492) · [win32/shm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-264)

  Источник: [apr_shm.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-139) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131) · [apr_shm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_435f3c6374cb57ba).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Выравнивание и размеры

Размер и граница выравнивания определяют допустимое размещение блока.

| Аргументы | Назначение и применение |
| --- | --- |
| `alignment`, `size` | SDL_aligned_alloc получает размер и выравнивание в байтах; возвращённый блок освобождают SDL_aligned_free. |
| `mem` | Блок, ранее полученный SDL_aligned_alloc. |
| `allocator`, `size` | Apr_allocator_align только вычисляет фактический размер с учётом служебного заголовка и выравнивания данного allocator; 0 обозначает переполнение размера. |
| `a`, `size`, `alignment`, `src` | Gb_alloc_align выделяет size байтов через a с выравниванием alignment. Gb_alloc_copy_align дополнительно копирует size входных байтов из src. |
| `pool`, `backing`, `num_blocks`, `block_size`, `block_align` | Pool — заполняемое состояние пула gb. Backing выделяет память для num_blocks блоков, каждый размером block_size байтов и с выравниванием block_align. |

Tlsf_alloc_overhead и tlsf_pool_overhead без аргументов возвращают служебные расходы в байтах на блок и на пул соответственно.

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5518)

  Выделение memory в соответствии с определенным alignment.

  **Результат:** pointer на выровненную memory или NULL, если выделение не удалось.

  **Форма вызова [`SDL_aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5518):**

  ```lm2
  os\memory\sdl\aligned_alloc(input_alignment input_size)
  ```

  <a id="worked-capi_e7412534ed4ce2e3"></a>
  **Пример на LMX · `SDL_aligned_alloc`**

  Сохраним адрес, возвращённый `aligned_alloc`, и проверим его перед обращением к данным.

  ```lm2
  @os\memory\sdl\SDL_MALLOC_void: address := os\memory\sdl\aligned_alloc(alignment size)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory, возвращаемая этой function, должна быть освобождена с помощью SDL_aligned_free(),
  _not_ SDL_free().

  . Если размер `alignment` меньше размера `void *`, он будет увеличен в соответствии с этим размером.

  Возвращаемый адрес memory будет кратен значению alignment, а размер выделенной memory будет кратен значению alignment.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_aligned_free

  </details>

  **Реализация C:** [SDL_stdlib.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-526)

  Источник: [SDL_stdinc.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1583) · [Адаптер LMX: os.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5509) · [SDL_stdinc.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1605) · [Адаптер LMX: os.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7412534ed4ce2e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_aligned_alloc](https://wiki.libsdl.org/SDL3/SDL_aligned_alloc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5498)

  Свободная memory, выделенная SDL_aligned_alloc().

  **Форма вызова [`SDL_aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5498):**

  ```lm2
  os\memory\sdl\aligned_free(input_mem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После этого вызова pointer недействителен; разыменовывать его больше нельзя.

  Если `mem` равен NULL, function ничего не делает.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_aligned_alloc

  </details>

  **Реализация C:** [SDL_stdlib.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-560)

  Источник: [SDL_stdinc.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1607) · [Адаптер LMX: os.lm2:5493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5493) · [SDL_stdinc.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1623) · [Адаптер LMX: os.lm2:5493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1fa6e8c39feaf99).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_aligned_free](https://wiki.libsdl.org/SDL3/SDL_aligned_free) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3468)

  Получите истинный размер, который будет выделен для данного размера (включая заголовок и alignment).

  **Результат:** Выровненный размер (или ноль при переполнении apr_size_t)

  **Форма вызова [`apr_allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3468):**

  ```lm2
  os\memory\apr\allocator_align(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-281)

  Источник: [apr_allocator.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-107) · [Адаптер LMX: os.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3459) · [apr_allocator.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_82781adb4160f8d7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4871)

  Это достойное alignment по умолчанию?

  **Форма вызова [`gb_alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4871):**

  ```lm2
  os\memory\gb\alloc_align(input_a input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4031) · [Адаптер LMX: os.lm2:4861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4861)

  Источник: [gb.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1108) · [Адаптер LMX: os.lm2:4861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4861) · [gb.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:4861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4861)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_84885a0d3159e4fc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1117 (gb: gb_alloc_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:4861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4861)

- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4844)

  **Форма вызова [`gb_alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4844):**

  ```lm2
  os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4041) · [Адаптер LMX: os.lm2:4833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4833)

  Источник: [gb.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:4833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4833)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8f86347cb8ce3ca7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1126 (gb: gb_alloc_copy_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:4833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4833)

- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5160)

  **Форма вызова [`gb_pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5160):**

  ```lm2
  os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
  ```

  **Реализация в заголовке:** [gb.h:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5438) · [Адаптер LMX: os.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5148)

  Источник: [gb.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5148)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a07ee3ae2b9eafa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1211 (gb: gb_pool_init_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5148)

- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5668)

  **Форма вызова [`tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5668):**

  ```lm2
  os\memory\tlsf\tlsf_alloc_overhead()
  ```

  **Реализация C:** [tlsf.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-975)

  Источник: [tlsf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_77116bb8edac684c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5685)

  * Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

  **Форма вызова [`tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5685):**

  ```lm2
  os\memory\tlsf\tlsf_pool_overhead()
  ```

  **Реализация C:** [tlsf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-970)

  Источник: [tlsf.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-965) · [tlsf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_2bbccca5cf0ba6e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

| Аргументы | Назначение и применение |
| --- | --- |
| `nmemb`, `size`, `count` | Malloc получает размер блока в байтах; calloc — число элементов nmemb/count и размер одного элемента size, обнуляя выделенную память. |
| `mem`, `size` | SDL_realloc получает прежний блок mem и новый размер size в байтах; возвращённый указатель может отличаться от mem. |
| `p`, `size`, `file_line` | P — пул APR, которому принадлежит новое выделение size байтов. Pcalloc обнуляет результат; debug-формы дополнительно получают file_line для диагностики места вызова. |
| `rmm`, `reqsize`, `entity` | Rmm — менеджер перемещаемой памяти, reqsize — нужное число байтов. Realloc принимает прежний адрес entity; malloc/calloc/realloc возвращают смещение apr_rmm_off_t, которое переводят в адрес через apr_rmm_addr_get. |
| `a`, `size`, `src` | A — средство выделения gb. Alloc запрашивает size байтов; alloc_copy также читает size байтов src и копирует их в новый блок. |
| `a`, `str`, `len` | Str — входная строка. Alloc_str копирует её до NUL; alloc_str_len задаёт длину len в байтах и записывает NUL в result[len]. Поставляемая реализация читает из str len + 1 байт: этот диапазон должен быть доступен. |
| `data`, `header`, `size` | Служебный заголовок gb относится к участку data. Allocation_header находит его перед data; fill записывает size в header и заполняет маркерами промежуток до data. Эти операции предназначены для блоков соответствующего формата gb. |

- [`os\memory\calloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93)

  Выделите array, инициализированный нулем.

  **Результат:** pointer на выделенный array или NULL, если выделение не удалось.

  **Форма вызова `SDL_calloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory, возвращаемая этой function, должна быть освобождена с помощью SDL_free().

  Если любой из `nmemb` или `size` равен 0, им обоим будет присвоено значение 1.

  Если выделение прошло успешно, возвращаемый pointer гарантированно будет выровнен либо по *фундаментальному alignment* (`alignof(max_align_t)` в C11 и более поздних версиях), либо по `2 * sizeof(void *)`, в зависимости от того, что меньше.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_free
  са: SDL_malloc
  са: SDL_realloc

  </details>

  **Реализация C:** [SDL_malloc.c:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6469)

  Источник: [SDL_stdinc.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1344) · [Описание LMX: platform_extra_sdl3.lmx:6209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6209) · [SDL_stdinc.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1367) · [Описание LMX: platform_extra_sdl3.lmx:6209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6209)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0457dbc035b5e93).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_calloc](https://wiki.libsdl.org/SDL3/SDL_calloc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L5529)

  Выделить неинициализированную memory.

  **Результат:** pointer на выделенную memory или NULL, если выделить memory не удалось.

  **Форма вызова [`SDL_malloc`](../../docs/core_catalog/bindings/os.lm2#L5529):**

  ```lm2
  os\memory\sdl\malloc(input_size)
  ```

  <a id="worked-capi_6b7924152eee87ab"></a>
  **Пример на LMX · `SDL_malloc`**

  Сохраним адрес, возвращённый `malloc`, и проверим его перед обращением к данным.

  ```lm2
  @os\memory\sdl\SDL_MALLOC_void: address := os\memory\sdl\malloc(size)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory, выделенную этой function, необходимо освободить вызовом SDL_free().

  Если `size` равен 0, вместо него используется 1.

  При успешном выделении возвращаемый pointer гарантированно выровнен на меньшую из двух величин: *фундаментальное alignment* (`alignof(max_align_t)` в C11 и более поздних версиях) или `2 * sizeof(void *)`. Если требуется большее alignment, используйте SDL_aligned_alloc().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_free
  См. также: SDL_calloc
  См. также: SDL_realloc
  См. также: SDL_aligned_alloc

  </details>

  **Реализация C:** [SDL_malloc.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6451)

  Источник: [SDL_stdinc.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1316) · [Адаптер LMX: os.lm2:5522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5522) · [SDL_stdinc.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1342) · [Адаптер LMX: os.lm2:5522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7924152eee87ab).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_malloc](https://wiki.libsdl.org/SDL3/SDL_malloc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\realloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15)

  Измените размер выделенной memory.

  **Результат:** pointer на вновь выделенную memory или NULL, если выделение не удалось.

  **Форма вызова `SDL_realloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory, возвращаемая этой function, должна быть освобождена с помощью SDL_free().

  Если `size` равен 0, ему будет присвоено значение 1. Обратите внимание, что это отличается от некоторых других реализаций `realloc` во время выполнения C, которые могут обрабатывать `realloc(mem, 0)` так же, как `free(mem)`.

  Если `mem` равен NULL, поведение этой function эквивалентно SDL_malloc(). В противном случае function может иметь одно из трех возможных значений.
  результаты:

  - Если он возвращает тот же pointer, что и `mem`, это означает, что размер `mem` был изменен на месте без освобождения.
  - Если он возвращает другой pointer, отличный от NULL, это означает, что `mem` был освобожден и больше не может быть разыменован.
  - Если он возвращает NULL (что указывает на ошибку), то `mem` останется действительным и его все равно необходимо освободить с помощью SDL_free().

  Если размер выделения успешно изменен, возвращаемый pointer гарантированно будет выровнен либо по *фундаментальному alignment* (`alignof(max_align_t)` в C11 и более поздних версиях), либо по `2 * sizeof(void *)`, в зависимости от того, что меньше.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_free
  са: SDL_malloc
  са: SDL_calloc

  </details>

  **Реализация C:** [SDL_malloc.c:6488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6488)

  Источник: [SDL_stdinc.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1369) · [Описание LMX: platform_extra_sdl3.lmx:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6321) · [SDL_stdinc.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1407) · [Описание LMX: platform_extra_sdl3.lmx:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08b6082efee87b15).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_realloc](https://wiki.libsdl.org/SDL3/SDL_realloc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3543)

  Выделить блок memory из пула

  **Результат:** Выделенная memory

  **Форма вызова [`apr_palloc`](../../docs/core_catalog/bindings/os.lm2#L3543):**

  ```lm2
  os\memory\apr\palloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-810) · [apr_pools.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2898)

  Источник: [apr_pools.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3534) · [apr_pools.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-430) · [Адаптер LMX: os.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4da0de8c89ad291c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3567)

  Отладочная версия apr_palloc

  **Результат:** См.: apr_palloc.

  **Форма вызова [`apr_palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3567):**

  ```lm2
  os\memory\apr\palloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1793) · [apr_pools.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2844)

  Источник: [apr_pools.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-436) · [Адаптер LMX: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556) · [apr_pools.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-444) · [Адаптер LMX: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e919df55963b99fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3551)

  Выделите блок memory из пула и установите для всей memory значение 0.

  **Результат:** Выделенная memory

  **Форма вызова [`apr_pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3551):**

  ```lm2
  os\memory\apr\pcalloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-904) · [apr_pools.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2906)

  Источник: [apr_pools.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-456) · [Адаптер LMX: os.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3534) · [apr_pools.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-463) · [Адаптер LMX: os.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef2fd7c12939a8ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3576)

  Отладочная версия apr_pcalloc

  **Результат:** См.: apr_pcalloc.

  **Форма вызова [`apr_pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3576):**

  ```lm2
  os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1809) · [apr_pools.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2850)

  Источник: [apr_pools.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-468) · [Адаптер LMX: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556) · [apr_pools.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-476) · [Адаптер LMX: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_721b6d3df265bbf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4430)

  Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

  **Форма вызова [`apr_rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4430):**

  ```lm2
  os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-330)

  Источник: [apr_rmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:4422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422) · [apr_rmm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:4422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_550e422b805d0719).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4437)

  Выделить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4437):**

  ```lm2
  os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-307)

  Источник: [apr_rmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:4422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422) · [apr_rmm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-87) · [Адаптер LMX: os.lm2:4422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_79be1dcd7b38e37c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4465)

  Перераспределить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4465):**

  ```lm2
  os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-354)

  Источник: [apr_rmm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-89) · [Адаптер LMX: os.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4455) · [apr_rmm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:4455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0a88c3024ebeec0).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L4856)

  **Форма вызова [`gb_alloc`](../../docs/core_catalog/bindings/os.lm2#L4856):**

  ```lm2
  os\memory\gb\alloc(input_a input_size)
  ```

  **Реализация в заголовке:** [gb.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4032) · [Адаптер LMX: os.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4849)

  Источник: [gb.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4849)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_640823b8a8b3840e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1118 (gb: gb_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:4849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4849)

- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4828)

  Для gb_resize необходимо ли использовать old_size или только new_size?

  **Форма вызова [`gb_alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4828):**

  ```lm2
  os\memory\gb\alloc_copy(input_a input_src input_size)
  ```

  **Реализация в заголовке:** [gb.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4038) · [Адаптер LMX: os.lm2:4818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4818)

  Источник: [gb.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1123) · [Адаптер LMX: os.lm2:4818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4818) · [gb.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:4818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4818)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7517c7da0606cd9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1125 (gb: gb_alloc_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:4818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4818)

- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4799)

  **Форма вызова [`gb_alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4799):**

  ```lm2
  os\memory\gb\alloc_str(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:4045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4045) · [Адаптер LMX: os.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4792)

  Источник: [gb.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4792)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9d4908fbcd11540b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1127 (gb: gb_alloc_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4792)

- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4813)

  **Форма вызова [`gb_alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4813):**

  ```lm2
  os\memory\gb\alloc_str_len(input_a input_str input_len)
  ```

  **Реализация в заголовке:** [gb.h:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4049) · [Адаптер LMX: os.lm2:4804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4804)

  Источник: [gb.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4804)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b1f3afbd10e3cd9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1128 (gb: gb_alloc_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4804)

- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5181)

  **Форма вызова [`gb_allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5181):**

  ```lm2
  os\memory\gb\allocation_header(input_data)
  ```

  **Реализация в заголовке:** [gb.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5530) · [Адаптер LMX: os.lm2:5176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5176)

  Источник: [gb.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5176)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_547bf89fb8748a84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1225 (gb: gb_allocation_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5176)

- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5045)

  **Форма вызова [`gb_allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5045):**

  ```lm2
  os\memory\gb\allocation_header_fill(input_header input_data input_size)
  ```

  **Реализация в заголовке:** [gb.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5538) · [Адаптер LMX: os.lm2:5037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5037)

  Источник: [gb.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5037)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3cf8fa56d67fb8fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1226 (gb: gb_allocation_header_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5037)

- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4638)

  **Форма вызова [`lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4638):**

  ```lm2
  os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
  ```

  **Реализация C:** [calloc.c:11 (calloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=ru#line-11)

  Источник: [lmx_ea_libc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4631)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_1d19b0ee2943cd26).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Блок SDL для освобождения через SDL_free. |
| `rmm`, `entity` | Rmm — владелец выделения; entity здесь является смещением apr_rmm_off_t, возвращённым выделением RMM, а не адресом. |
| `a`, `ptr` | Gb_free передаёт ptr тому средству a, которое выделило блок. Gb_free_all отправляет a запрос на освобождение всех его блоков; поддержка зависит от реализации a. |
| `arena` | Gb_arena_free освобождает память арены через сохранённое backing-средство, если оно задано; внешняя память арены не получает такого владельца автоматически. |
| `fl`, `start`, `size` | Gb_free_list_init инициализирует свободный список fl на внешней памяти start длиной size байтов. |

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L5504)

  Освободить выделенную memory.

  **Форма вызова [`SDL_free`](../../docs/core_catalog/bindings/os.lm2#L5504):**

  ```lm2
  os\memory\sdl\free(input_mem)
  ```

  <a id="worked-capi_55a93018638c32ca"></a>
  **Пример на LMX · `SDL_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      os\memory\sdl\free(mem)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После этого вызова pointer недействителен; разыменовывать его больше нельзя.

  Если `mem` равен NULL, function ничего не делает.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_malloc
  См. также: SDL_calloc
  См. также: SDL_realloc

  </details>

  **Реализация C:** [SDL_malloc.c:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6506)

  Источник: [SDL_stdinc.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1409) · [Адаптер LMX: os.lm2:5493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5493) · [SDL_stdinc.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1427) · [Адаптер LMX: os.lm2:5493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a93018638c32ca).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_free](https://wiki.libsdl.org/SDL3/SDL_free) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4404)

  Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

  **Форма вызова [`apr_rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4404):**

  ```lm2
  os\memory\apr_util\rmm_free(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-386)

  Источник: [apr_rmm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-104) · [Адаптер LMX: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396) · [apr_rmm.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-109) · [Адаптер LMX: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36ebf50e001f6120).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5205)

  **Форма вызова [`gb_arena_free`](../../docs/core_catalog/bindings/os.lm2#L5205):**

  ```lm2
  os\memory\gb\arena_free(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5328) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

  Источник: [gb.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47c0340f15a3bed5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1169 (gb: gb_arena_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L4882)

  **Форма вызова [`gb_free`](../../docs/core_catalog/bindings/os.lm2#L4882):**

  ```lm2
  os\memory\gb\free(input_a input_ptr)
  ```

  **Реализация в заголовке:** [gb.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4033) · [Адаптер LMX: os.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4876)

  Источник: [gb.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4876)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_964286874dec6ba1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1119 (gb: gb_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4876)

- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L4692)

  **Форма вызова [`gb_free_all`](../../docs/core_catalog/bindings/os.lm2#L4692):**

  ```lm2
  os\memory\gb\free_all(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4034) · [Адаптер LMX: os.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4688)

  Источник: [gb.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4688)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47cf9a5382d7c9db).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1120 (gb: gb_free_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4688)

- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5128)

  **Форма вызова [`gb_free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5128):**

  ```lm2
  os\memory\gb\free_list_init(input_fl input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5553) · [Адаптер LMX: os.lm2:5120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5120)

  Источник: [gb.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5120)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ba7cb8f4fdd48743).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1263 (gb: gb_free_list_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5120)

### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

| Аргументы | Назначение и применение |
| --- | --- |
| `allocator` | В apr_allocator_create это выходной адрес для нового apr_allocator_t*. Остальные APR-методы получают существующее средство для выделения, настройки или уничтожения. |
| `size`, `memnode` | Alloc запрашивает size байтов и возвращает узел памяти. Free получает memnode — начало цепочки узлов с завершающим next = NULL. Max_free_set задаёт порог хранения свободной памяти; size = 0 снимает предел. |
| `mutex`, `pool` | Mutex задаёт блокировку средства APR; pool у owner_set назначает пул-владельца. Соответствующие get-методы возвращают текущие объекты. |
| `newpool`, `parent`, `abort_fn`, `allocator`, `file_line` | Create записывает новый пул через newpool. Parent задаёт родителя, allocator — средство памяти, abort_fn — обработчик ошибки выделения. Core/unmanaged создают неуправляемый пул; debug-формы принимают file_line. |
| `data`, `key`, `pool`, `cleanup` | Userdata_set связывает data с ключом key и необязательной cleanup; get записывает найденный указатель через data. Set копирует ключ, setn сохраняет исходную строку key, которую требуется удерживать вместе с данными до завершения жизни пула. |
| `p`, `data`, `plain_cleanup`, `child_cleanup`, `cleanup` | P выбирает пул регистрации. Обработчики получают data: plain_cleanup выполняется при обычной очистке, child_cleanup — перед exec дочернего процесса. Register/pre_cleanup_register добавляет обработчик, kill снимает его, run снимает и вызывает. |
| `pool`, `abortfunc` | Abort_set назначает пулу обработчик отказа выделения abortfunc; abort_get возвращает установленный обработчик. |
| `pool`, `p`, `file_line`, `mem`, `a`, `b`, `sub`, `flag`, `recurse`, `tag` | P/pool — существующий пул. Clear освобождает его выделения и дочерние пулы, destroy также уничтожает сам пул. Is_ancestor проверяет a относительно b; join связывает время жизни sub с p; find ищет владельца mem. Recurse включает дочерние пулы в подсчёт байтов, tag задаёт метку, file_line — место вызова для диагностики, flag — режим диагностической блокировки пула. |
| `arena`, `fl`, `pool` | Состояние арены, свободного списка или пула gb. Форма *_allocator возвращает интерфейс gbAllocator этого состояния; pool_free освобождает память пула. |
| `backing`, `size`, `num_blocks`, `block_size` | Backing предоставляет память для состояния gb. Size задаёт байты арены/свободного списка; для пула num_blocks и block_size задают число и размер блоков. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | Прямой вызов *_allocator_proc получает состояние allocator_data и вид операции type. Size/alignment задают новые байтовые параметры, old_memory/old_size — прежний блок, flags — флаги выделения. Обычно эти значения передаёт интерфейс gbAllocator. |
| `tlsf`, `mem`, `bytes` | Tlsf — существующий менеджер TLSF. Add_pool подключает внешнюю память mem длиной bytes; create_with_pool размещает в ней и менеджер, и первый пул. Malloc получает число запрашиваемых байтов. Память пулов сохраняют всё время их использования. |
| `ptr`, `size` | Free возвращает ptr менеджеру TLSF; realloc получает прежний ptr и новый размер size в байтах и возвращает новый адрес. |
| `pool`, `walker`, `user` | Pool выбирает пул TLSF. Remove_pool допускается после освобождения всех его блоков. Walk_pool вызывает walker(ptr, size, used, user) для каждого блока; check_pool возвращает 0 при целостном состоянии. |

Методы initialize/terminate/cleanup_for_exec APR и gb_heap_allocator вызываются без аргументов. Очистка пула может вызывать зарегистрированные обработчики.

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3480)

  Выделить блок памяти из allocator

  **Форма вызова [`apr_allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3480):**

  ```lm2
  os\memory\apr\allocator_alloc(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-497)

  Источник: [apr_allocator.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-86) · [Адаптер LMX: os.lm2:3472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3472) · [apr_allocator.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-92) · [Адаптер LMX: os.lm2:3472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_318d11e9d0f69b86).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4187)

  Создать новый allocator

  **Форма вызова [`apr_allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4187):**

  ```lm2
  os\memory\apr\allocator_create(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-181)

  Источник: [apr_allocator.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:4181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4181) · [apr_allocator.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:4181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_875643dd310abb71).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4039)

  Уничтожение allocator. Любые мемноды, не возвращенные allocator до уничтожения, будут _not_ как free()d.

  **Форма вызова [`apr_allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4039):**

  ```lm2
  os\memory\apr\allocator_destroy(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-198)

  Источник: [apr_allocator.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:4034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4034) · [apr_allocator.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-83) · [Адаптер LMX: os.lm2:4034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f3aaa74a489016b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3504)

  Освободите список блоков памяти, вернув их allocator. Список обычно завершается мемнодом со следующим field, установленным в NULL.

  **Форма вызова [`apr_allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3504):**

  ```lm2
  os\memory\apr\allocator_free(input_allocator input_memnode)
  ```

  **Реализация C:** [apr_pools.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-503)

  Источник: [apr_allocator.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3496) · [apr_allocator.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-103) · [Адаптер LMX: os.lm2:3496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_270d86c1591665e0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3491)

  Установите текущий порог, при котором allocator должен начать возвращать блоки в систему.

  **Форма вызова [`apr_allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3491):**

  ```lm2
  os\memory\apr\allocator_max_free_set(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-244)

  Источник: [apr_allocator.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-141) · [Адаптер LMX: os.lm2:3484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3484) · [apr_allocator.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-147) · [Адаптер LMX: os.lm2:3484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_833d8e9dc148ec00).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4030)

  Получить mutex, установленный в данный момент для allocator.

  **Форма вызова [`apr_allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4030):**

  ```lm2
  os\memory\apr\allocator_mutex_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-226)

  Источник: [apr_allocator.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-163) · [Адаптер LMX: os.lm2:4024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4024) · [apr_allocator.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-167) · [Адаптер LMX: os.lm2:4024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4024)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e44fc3456354c4f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3529)

  Установите mutex для использования allocator

  **Форма вызова [`apr_allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3529):**

  ```lm2
  os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
  ```

  **Реализация C:** [apr_pools.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-220)

  Источник: [apr_allocator.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:3522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3522) · [apr_allocator.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-159) · [Адаптер LMX: os.lm2:3522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0b8c6b15c455b603).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4020)

  Получить текущего владельца allocator

  **Форма вызова [`apr_allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4020):**

  ```lm2
  os\memory\apr\allocator_owner_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-239)

  Источник: [apr_allocator.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-134) · [Адаптер LMX: os.lm2:4014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4014) · [apr_allocator.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:4014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4014)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8a0710ee47396f9b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3517)

  XXX: посмотрим, сможем ли мы придумать что-нибудь получше. В настоящее время вы можете сделать пул владельцем, но если пул не использует allocator, он никогда не будет уничтожен.

  **Форма вызова [`apr_allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3517):**

  ```lm2
  os\memory\apr\allocator_owner_set(input_allocator input_pool)
  ```

  **Реализация C:** [apr_pools.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-233)

  Источник: [apr_allocator.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-125) · [Адаптер LMX: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509) · [apr_allocator.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_74411d37e3b45a0f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4116)

  Получите function прерывания, связанную с указанным пулом.

  **Результат:** function прерывания для данного пула.

  **Форма вызова [`apr_pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4116):**

  ```lm2
  os\memory\apr\pool_abort_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2372)

  Источник: [apr_pools.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-502) · [Адаптер LMX: os.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4109) · [apr_pools.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-507) · [Адаптер LMX: os.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b070189d90fa1695).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3405)

  Установите function, которая будет вызываться при возникновении ошибки выделения. Если программа хочет, чтобы APR завершил работу при ошибке memory allocation, то можно вызвать эту function, чтобы установить используемый callback (для выполнения очистки и последующего выхода). Если эта function не вызывается, то APR вернет ошибку и ожидает, что вызывающая программа обработает ее соответствующим образом.

  **Форма вызова [`apr_pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3405):**

  ```lm2
  os\memory\apr\pool_abort_set(input_abortfunc input_pool)
  ```

  **Реализация C:** [apr_pools.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2366)

  Источник: [apr_pools.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-490) · [Адаптер LMX: os.lm2:3395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3395) · [apr_pools.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-498) · [Адаптер LMX: os.lm2:3395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_db2ca0eee6fd6981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4126)

  Найдите allocator пула

  **Форма вызова [`apr_pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4126):**

  ```lm2
  os\memory\apr\pool_allocator_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2389)

  Источник: [apr_pools.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-350) · [Адаптер LMX: os.lm2:4120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4120) · [apr_pools.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:4120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_639abca20c8ad815).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3628)

  Замените дочернюю function очистки ранее зарегистрированной очистки.

  **Форма вызова [`apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3628):**

  ```lm2
  os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В последней зарегистрированной очистке с `p`, имеющей те же значения данных и `plain_cleanup`, зарегистрированная дочерняя function очистки будет заменена на `child_cleanup.`.

  </details>

  **Реализация C:** [apr_pools.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2629)

  Источник: [apr_pools.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-667) · [Адаптер LMX: os.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3617) · [apr_pools.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-679) · [Адаптер LMX: os.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_580a134934c66df9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3991)

  Запустите все зарегистрированные дочерние процессы очистки для подготовки к вызову exec() в разветвленном дочернем элементе - закройте файлы и т. д., но *не* очищайте buffer ввода-вывода, *не* ждите подпроцессов и *не* освобождайте memory.

  **Форма вызова [`apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3991):**

  ```lm2
  os\memory\apr\pool_cleanup_for_exec()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2692) · [apr_pools.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2699)

  Источник: [apr_pools.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-709) · [Адаптер LMX: os.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3985) · [apr_pools.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-715) · [Адаптер LMX: os.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c24379bca1948eb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3642)

  Удалите ранее зарегистрированную function очистки.

  **Форма вызова [`apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3642):**

  ```lm2
  os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка с `p`, имеющая те же значения данных и `cleanup`, будет удалена.

  По какой-то странной причине этой function обрабатывается только plain_cleanup.

  </details>

  **Реализация C:** [apr_pools.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2566)

  Источник: [apr_pools.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-651) · [Адаптер LMX: os.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3633) · [apr_pools.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-663) · [Адаптер LMX: os.lm2:3633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4116059f17dec9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4009)

  Пустая function очистки.

  **Форма вызова [`apr_pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4009):**

  ```lm2
  os\memory\apr\pool_cleanup_null(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передается в apr_pool_cleanup_register(), когда очистка не требуется.

  </details>

  **Реализация C:** [apr_pools.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2716)

  Источник: [apr_pools.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-700) · [Адаптер LMX: os.lm2:4003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4003) · [apr_pools.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-707) · [Адаптер LMX: os.lm2:4003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_386e1f35338c8740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3659)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3659):**

  ```lm2
  os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  **Реализация C:** [apr_pools.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2504)

  Источник: [apr_pools.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-619) · [Адаптер LMX: os.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3647) · [apr_pools.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-628) · [Адаптер LMX: os.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3647)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f79ced5aab73f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3713)

  Немедленно запустите указанную function очистки и отмените ее регистрацию.

  **Форма вызова [`apr_pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3713):**

  ```lm2
  os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка `p`, имеющая те же значения данных и `cleanup`, будет удалена, а `cleanup` будет вызван с `data` в качестве argument.

  </details>

  **Реализация C:** [apr_pools.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2653)

  Источник: [apr_pools.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-685) · [Адаптер LMX: os.lm2:3703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3703) · [apr_pools.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-696) · [Адаптер LMX: os.lm2:3703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a859421a8778e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4087)

  Очистите всю memory в пуле и запустите все очистки. Это также уничтожает все подпулы. На самом деле это не освобождает memory, а просто позволяет пулу повторно использовать эту memory для следующего выделения.

  **Форма вызова [`apr_pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4087):**

  ```lm2
  os\memory\apr\pool_clear(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_pool_destroy()

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-920) · [apr_pools.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2914)

  Источник: [apr_pools.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4081) · [apr_pools.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-365) · [Адаптер LMX: os.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_145dfedb678bf212).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3591)

  Отладочная версия apr_pool_clear. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_clear в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_clear в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_clear напрямую.

  **Форма вызова [`apr_pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3591):**

  ```lm2
  os\memory\apr\pool_clear_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1893) · [apr_pools.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2856)

  Источник: [apr_pools.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-367) · [Адаптер LMX: os.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3581) · [apr_pools.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-380) · [Адаптер LMX: os.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3dd53daabcb4e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L3852)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create`](../../docs/core_catalog/bindings/os.lm2#L3852):**

  ```lm2
  os\memory\apr\pool_create(input_newpool input_parent)
  ```

  Источник: [apr_pools.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-301) · [Адаптер LMX: os.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3841) · [apr_pools.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-314) · [Адаптер LMX: os.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4e896e8777faf2b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4198)

  Создайте новый неуправляемый пул.

  **Форма вызова [`apr_pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4198):**

  ```lm2
  os\memory\apr\pool_create_core(input_newpool)
  ```

  Источник: [apr_pools.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-327) · [Адаптер LMX: os.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4192) · [apr_pools.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_033469b03fb18737).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3796)

  Создайте новый пул.

  **Форма вызова [`apr_pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3796):**

  ```lm2
  os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1131) · [apr_pools.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2948)

  Источник: [apr_pools.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3785) · [apr_pools.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fd68067c798b54f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3824)

  Отладочная версия apr_pool_create_core_ex.

  **Форма вызова [`apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3824):**

  ```lm2
  os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex_debug.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2086) · [apr_pools.c:2877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2877)

  Источник: [apr_pools.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-260) · [Адаптер LMX: os.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3812) · [apr_pools.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-264) · [Адаптер LMX: os.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d9fcf5692234bffe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3895)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3895):**

  ```lm2
  os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1039) · [apr_pools.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2933)

  Источник: [apr_pools.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-181) · [Адаптер LMX: os.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3879) · [apr_pools.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-196) · [Адаптер LMX: os.lm2:3879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c29962c25cfc890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3874)

  Отладочная версия apr_pool_create_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3874):**

  ```lm2
  os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1994) · [apr_pools.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2868)

  Источник: [apr_pools.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:3857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3857) · [apr_pools.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:3857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4c521c3410a9d05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4203)

  **Форма вызова [`apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4203):**

  ```lm2
  os\memory\apr\pool_create_unmanaged(input_newpool)
  ```

  Источник: [apr_pools.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-333) · [Адаптер LMX: os.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a2345c5ec91a6c1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3807)

  Создайте новый неуправляемый пул. Неуправляемый пул — это специальный пул без родительского элемента; он не будет уничтожен при apr_terminate. Его необходимо явно уничтожить, вызвав apr_pool_destroy, чтобы предотвратить утечку memory. Использование этой function не рекомендуется, подумайте дважды, действительно ли она вам нужна.

  **Форма вызова [`apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3807):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: любые дочерние очистки, зарегистрированные в новом пуле или в его подпулах, не будут выполняться во время вызова apr_proc_create(), поэтому ресурсы, созданные в иерархии пула "unmanaged", будут передаваться дочерним процессам.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1138) · [apr_pools.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2961)

  Источник: [apr_pools.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-210) · [Адаптер LMX: os.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3785) · [apr_pools.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-226) · [Адаптер LMX: os.lm2:3785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b48a0a89d83f65c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3836)

  Отладочная версия apr_pool_create_unmanaged_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_unmanaged_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_core_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_core_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3836):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2095) · [apr_pools.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2885)

  Источник: [apr_pools.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3812) · [apr_pools.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-284) · [Адаптер LMX: os.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef36af741f11d7eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4094)

  Уничтожьте бассейн. Это действие аналогично apr_pool_clear(), а затем освобождает всю memory. Это действительно освободит memory

  **Форма вызова [`apr_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4094):**

  ```lm2
  os\memory\apr\pool_destroy(input_p)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-972) · [apr_pools.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2922)

  Источник: [apr_pools.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-389) · [Адаптер LMX: os.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4081) · [apr_pools.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-395) · [Адаптер LMX: os.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_228191a45a91b2fd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3601)

  Отладочная версия apr_pool_destroy. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_destroy в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_destroy в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_debug напрямую.

  **Форма вызова [`apr_pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3601):**

  ```lm2
  os\memory\apr\pool_destroy_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1955) · [apr_pools.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2862)

  Источник: [apr_pools.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3581) · [apr_pools.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:3581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcd8bf9a73c6c582).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L3390)

  Найдите пул из чего-то выделенного в нем.

  **Результат:** Пул, в котором он размещен

  **Форма вызова [`apr_pool_find`](../../docs/core_catalog/bindings/os.lm2#L3390):**

  ```lm2
  os\memory\apr\pool_find(input_mem)
  ```

  **Реализация C:** [apr_pools.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2277)

  Источник: [apr_pools.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-770) · [Адаптер LMX: os.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3383) · [apr_pools.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-775) · [Адаптер LMX: os.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66fe0561c79c44b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3982)

  Настройте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_initialize.

  **Форма вызова [`apr_pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3982):**

  ```lm2
  os\memory\apr\pool_initialize()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-648) · [apr_pools.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1652)

  Источник: [apr_pools.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:3975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3975) · [apr_pools.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-164) · [Адаптер LMX: os.lm2:3975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c90d9119c769e4a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4066)

  Определите, является ли пул a предком пула b. при компиляции с APR_POOL_DEBUG эта function также вернет true, если A является пулом, для которого вызывающая сторона (с использованием apr_pool_join) гарантировала, что lifetime будет не меньше, чем у некоторого предка пула B.

  **Результат:** Истинно, если a является предком b, NULL считается предком всех пулов.

  **Форма вызова [`apr_pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4066):**

  ```lm2
  os\memory\apr\pool_is_ancestor(input_a input_b)
  ```

  **Реализация C:** [apr_pools.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2397)

  Источник: [apr_pools.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-518) · [Адаптер LMX: os.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4055) · [apr_pools.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-529) · [Адаптер LMX: os.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dff6f432232e09d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4077)

  Гарантируйте, что подпул имеет то же lifetime, что и родительский.

  **Форма вызова [`apr_pool_join`](../../docs/core_catalog/bindings/os.lm2#L4077):**

  ```lm2
  os\memory\apr\pool_join(input_p input_sub)
  ```

  **Реализация C:** [apr_pools.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2244)

  Источник: [apr_pools.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-762) · [Адаптер LMX: os.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4070) · [apr_pools.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-767) · [Адаптер LMX: os.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a48199a06c350de9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3698)

  Заблокировать пул

  **Форма вызова [`apr_pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3698):**

  ```lm2
  os\memory\apr\pool_lock(input_pool input_flag)
  ```

  **Реализация C:** [apr_pools.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2321)

  Источник: [apr_pools.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-786) · [Адаптер LMX: os.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3691) · [apr_pools.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-791) · [Адаптер LMX: os.lm2:3691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cd866911a67e0599).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3687)

  Сообщить о количестве byte, находящихся в настоящее время в пуле

  **Результат:** Количество byte

  **Форма вызова [`apr_pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3687):**

  ```lm2
  os\memory\apr\pool_num_bytes(input_p input_recurse)
  ```

  <a id="worked-capi_75531af439b99605"></a>
  **Пример на LMX · `apr_pool_num_bytes`**

  Соберём входные данные для `pool_num_bytes` в одном описании метода.

  ```lm2
  ReadPoolNumBytes:
      @os\memory\apr\apr_pool_t: p
      int: recurse
      return: os\memory\apr\apr_size_t
      run:
          return: os\memory\apr\pool_num_bytes(p recurse)
  ```

  При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_pools.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2306)

  Источник: [apr_pools.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-777) · [Адаптер LMX: os.lm2:3678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3678) · [apr_pools.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-783) · [Адаптер LMX: os.lm2:3678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75531af439b99605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4105)

  Получить родительский пул указанного пула.

  **Результат:** Родитель данного пула.

  **Форма вызова [`apr_pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4105):**

  ```lm2
  os\memory\apr\pool_parent_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2377)

  Источник: [apr_pools.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-510) · [Адаптер LMX: os.lm2:4098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4098) · [apr_pools.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-515) · [Адаптер LMX: os.lm2:4098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ef48c53a5b202c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3673)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3673):**

  ```lm2
  os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от apr_pool_cleanup_register, который регистрирует очистку, вызываемую после уничтожения всех подпулов, эта function регистрирует function, которая будет вызываться перед уничтожением любого из подпулов.

  </details>

  **Реализация C:** [apr_pools.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2536)

  Источник: [apr_pools.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-634) · [Адаптер LMX: os.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3664) · [apr_pools.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-646) · [Адаптер LMX: os.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3664)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d982e928f1b828e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3612)

  Пометить пул (дать ему имя)

  **Форма вызова [`apr_pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3612):**

  ```lm2
  os\memory\apr\pool_tag(input_pool input_tag)
  ```

  **Реализация C:** [apr_pools.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2420)

  Источник: [apr_pools.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-531) · [Адаптер LMX: os.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3605) · [apr_pools.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-536) · [Адаптер LMX: os.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9696868f98f7de64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3998)

  Уничтожьте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_terminate.

  **Форма вызова [`apr_pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3998):**

  ```lm2
  os\memory\apr\pool_terminate()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-711) · [apr_pools.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1733)

  Источник: [apr_pools.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-166) · [Адаптер LMX: os.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3985) · [apr_pools.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-172) · [Адаптер LMX: os.lm2:3985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8b357993637937f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3728)

  Верните данные, связанные с текущим пулом.

  **Форма вызова [`apr_pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3728):**

  ```lm2
  os\memory\apr\pool_userdata_get(input_data input_key input_pool)
  ```

  **Реализация C:** [apr_pools.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2475)

  Источник: [apr_pools.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-594) · [Адаптер LMX: os.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3718) · [apr_pools.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-600) · [Адаптер LMX: os.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3718)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d94cf1f5aa14f77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3437)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3437):**

  ```lm2
  os\memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: данные, которые будут прикреплены к пулу, должны иметь срок жизни, по крайней мере, до тех пор, пока пул, к которому они прикреплены.

  Пользователи APR должны проявлять осторожность при выборе EXTREME при выборе ключа для своих данных.  Можно случайно перезаписать данные, выбрав ключ, который использует другая часть программы.
  Поэтому рекомендуется принять меры для обеспечения постоянного использования уникальных ключей для всех object пользовательских данных в определенном пуле (один и тот же ключ в двух разных пулах или в пуле и одном из его подпулов допускается).  Тщательное добавление префиксов в namespace к именам ключей — типичный способ обеспечить эту уникальность.

  </details>

  **Реализация C:** [apr_pools.c:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2430)

  Источник: [apr_pools.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-544) · [Адаптер LMX: os.lm2:3425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3425) · [apr_pools.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-563) · [Адаптер LMX: os.lm2:3425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_37424d303ceb7aa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3454)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3454):**

  ```lm2
  os\memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: то же, что и apr_pool_userdata_set(), за исключением того, что эта версия не создает копию ключа (эта function полезна, например, когда ключ является строковым литералом)
  предупреждение: это не следует использовать, если ключ может каким-либо образом изменить address между вызовом apr_pool_userdata_setn() и последующим apr_pool_userdata_get() для этого ключа, например, если статическая string используется в качестве ключа пользовательских данных в DSO, а DSO может быть выгружен и перезагружен между _setn() и _get().

  Ты
  в таких случаях необходимо использовать apr_pool_userdata_set().
  предупреждение: в более общем плане ключ и данные, которые будут прикреплены к пулу, должны иметь срок службы, по крайней мере, такой же, как и сам пул.

  </details>

  **Реализация C:** [apr_pools.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2455)

  Источник: [apr_pools.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-569) · [Адаптер LMX: os.lm2:3442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3442) · [apr_pools.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-588) · [Адаптер LMX: os.lm2:3442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2d1f7c8137ac563).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5192)

  type распределения: alloc, free_all, изменение размера.

  **Форма вызова [`gb_arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5192):**

  ```lm2
  os\memory\gb\arena_allocator(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5361) · [Адаптер LMX: os.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5186)

  Источник: [gb.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1176) · [Адаптер LMX: os.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5186) · [gb.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5186)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9cdd0166cb081bb6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1177 (gb: gb_arena_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5186)

- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4959)

  **Форма вызова [`gb_arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4959):**

  ```lm2
  os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_75d91ff128c093e5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1178 (gb: gb_arena_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5058)

  **Форма вызова [`gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5058):**

  ```lm2
  os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5317) · [Адаптер LMX: os.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5050)

  Источник: [gb.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5050)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61a4f0cf7bb3aeeb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1167 (gb: gb_arena_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5050)

- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5216)

  type распределения: выделить, бесплатно, free_all, изменить размер.

  **Форма вызова [`gb_free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5216):**

  ```lm2
  os\memory\gb\free_list_allocator(input_fl)
  ```

  **Реализация в заголовке:** [gb.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5571) · [Адаптер LMX: os.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5210)

  Источник: [gb.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1266) · [Адаптер LMX: os.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5210) · [gb.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5210)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_aef628cdfdcea739).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1267 (gb: gb_free_list_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5210)

- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4970)

  **Форма вызова [`gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4970):**

  ```lm2
  os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ec3ad3398e47f62e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1268 (gb: gb_free_list_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5115)

  **Форма вызова [`gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5115):**

  ```lm2
  os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5564) · [Адаптер LMX: os.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5107)

  Источник: [gb.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5107)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_31e1d7e0b369b0af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1264 (gb: gb_free_list_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5107)

- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5171)

  Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

  **Форма вызова [`gb_heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5171):**

  ```lm2
  os\memory\gb\heap_allocator()
  ```

  **Реализация в заголовке:** [gb.h:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4878) · [Адаптер LMX: os.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5164)

  Источник: [gb.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1142) · [Адаптер LMX: os.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5164) · [gb.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5164)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_37586b9166e0c1d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1144 (gb: gb_heap_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5164)

- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4981)

  **Форма вызова [`gb_heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4981):**

  ```lm2
  os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a0db980c7b2d80e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1145 (gb: gb_heap_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5227)

  type распределения: распределять, бесплатно

  **Форма вызова [`gb_pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5227):**

  ```lm2
  os\memory\gb\pool_allocator(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5476) · [Адаптер LMX: os.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5221)

  Источник: [gb.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1214) · [Адаптер LMX: os.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5221) · [gb.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5221)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2e7399b32ed5df54).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1215 (gb: gb_pool_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5221)

- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4992)

  **Форма вызова [`gb_pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4992):**

  ```lm2
  os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4c14a922abdba5b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1216 (gb: gb_pool_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:4942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4942)

- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5235)

  **Форма вызова [`gb_pool_free`](../../docs/core_catalog/bindings/os.lm2#L5235):**

  ```lm2
  os\memory\gb\pool_free(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5469) · [Адаптер LMX: os.lm2:5231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5231)

  Источник: [gb.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5231)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f411834760b53829).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1212 (gb: gb_pool_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5231)

- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5143)

  **Форма вызова [`gb_pool_init`](../../docs/core_catalog/bindings/os.lm2#L5143):**

  ```lm2
  os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
  ```

  **Реализация в заголовке:** [gb.h:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5434) · [Адаптер LMX: os.lm2:5133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5133)

  Источник: [gb.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5133)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_34a2f3cb2f451f2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1210 (gb: gb_pool_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5133)

- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5610)

  Добавить/удалить пулы memory.

  **Форма вызова [`tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5610):**

  ```lm2
  os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-980)

  Источник: [tlsf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5600) · [tlsf.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_a4a44249e1e80267).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5711)

  **Форма вызова [`tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5711):**

  ```lm2
  os\memory\tlsf\tlsf_check_pool(input_pool)
  ```

  **Реализация C:** [tlsf.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-932)

  Источник: [tlsf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-84) · [Адаптер LMX: os.lm2:5706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5706)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_dbe1c9de6b052ea6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5573)

  **Форма вызова [`tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5573):**

  ```lm2
  os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1097)

  Источник: [tlsf.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-54) · [Адаптер LMX: os.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5566)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_2240c27fdeb3c84b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

  <a id="scenario-more_systems_tlsf_resize"></a>
  **Изменить размер блока в собственном пуле**

  Отдадим TLSF область из 8192 байтов и запишем сообщение в небольшой блок. Пул — область памяти, из которой распределитель выдаёт отдельные блоки.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTlsfResize:
      return: int
      run:
          @: storage := Standard\malloc(8192)
          Standard\assert(storage != 0)
          os\memory\tlsf\tlsf_t: pool := os\memory\tlsf\tlsf_create_with_pool(storage 8192)
          Standard\assert(pool != 0)
          @char: text := os\memory\tlsf\tlsf_malloc(pool 16)
          Standard\assert(text != 0)
          Standard\memcpy(text "saved message" 14)
          @char: larger := os\memory\tlsf\tlsf_realloc(pool text 128)
          Standard\assert(larger != 0 && Standard\strcmp(larger "saved message") = 0)
          Standard\assert(os\memory\tlsf\tlsf_block_size(larger) >= 128)
          os\memory\tlsf\tlsf_free(pool larger)
          Standard\assert(os\memory\tlsf\tlsf_check(pool) = 0)
          os\memory\tlsf\tlsf_destroy(pool)
          Standard\free(storage)
          Standard\puts("TLSF: message preserved after growth")
          return: 0
  ```

  Увеличение до 128 байтов сохраняет сообщение. После освобождения блока проверка внутренних связей пула завершается без ошибок.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.lm3&lang=ru&ref=main#line-1)

- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5595)

  **Форма вызова [`tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5595):**

  ```lm2
  os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
  ```

  **Реализация C:** [tlsf.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1180)

  Источник: [tlsf.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5589)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_31a02f439095fba3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5762)

  **Форма вызова [`tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5762):**

  ```lm2
  os\memory\tlsf\tlsf_get_pool(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1110)

  Источник: [tlsf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5757)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1444dfad5bbe19a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5640)

  malloc/memalign/realloc/free замены.

  **Форма вызова [`tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5640):**

  ```lm2
  os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
  ```

  **Реализация C:** [tlsf.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1115)

  Источник: [tlsf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5632) · [tlsf.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:5632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5632)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_461df9bc6b916efa).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5627)

  Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

  **Форма вызова [`tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5627):**

  ```lm2
  os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

  Функция обрабатывает следующие особые случаи realloc:
  - Ненулевой размер при null pointer приводит к поведению malloc.
  - Нулевой размер при ненулевом pointer приводит к поведению free.
  - Если запрос невозможно удовлетворить, исходный buffer остаётся нетронутым.
  - При увеличении buffer содержимое дополнительно выделенной области не определено.

  </details>

  **Реализация C:** [tlsf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1208)

  Источник: [tlsf.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1195) · [tlsf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-65) · [Адаптер LMX: os.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5614)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_c81c88dc3c771f71).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5584)

  **Форма вызова [`tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5584):**

  ```lm2
  os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
  ```

  **Реализация C:** [tlsf.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1029)

  Источник: [tlsf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5578)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_d7ec2c6ba1a89a6f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5561)

  **Форма вызова [`tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5561):**

  ```lm2
  os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
  ```

  **Реализация C:** [tlsf.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-904)

  Источник: [tlsf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-81) · [Адаптер LMX: os.lm2:5553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5553)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_d07765b0f992f17d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

| Аргументы | Назначение и применение |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create записывает отображение через newmmap: file — открытый файл, offset и size — смещение и длина в байтах, flag — права отображения, cntxt — пул его описания. Dup создаёт описание new_mmap из old_mmap в пуле p. Mmap_offset возвращает через addr адрес на offset байтов от начала mm. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach записывает новое описание сегмента через m; остальные методы получают существующее m. Reqsize — байты нового сегмента, filename — имя ресурса (NULL у create запрашивает анонимный сегмент), pool — владелец описания, flags — маска APR_SHM_*. Detach отключает присоединённый сегмент, destroy уничтожает созданный, remove удаляет именованный ресурс. |
| `ptr` | Блок, ранее выделенный TLSF: block_size возвращает внутренний размер блока в байтах, который может превышать первоначально запрошенный. |

Tlsf_block_size_min/max без аргументов возвращают пределы размера внутренних блоков.

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3765)

  Создайте новый файл mmap из существующего файла APR.

  **Форма вызова [`apr_mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3765):**

  ```lm2
  os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-74) · [win32/mmap.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-68)

  Источник: [apr_mmap.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-120) · [Адаптер LMX: os.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3748) · [apr_mmap.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-133) · [Адаптер LMX: os.lm2:3748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcbf43e70d2837b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3780)

  Дублируйте указанный MMAP.

  **Форма вызова [`apr_mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3780):**

  ```lm2
  os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-153) · [win32/mmap.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-142)

  Источник: [apr_mmap.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3770) · [apr_mmap.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-144) · [Адаптер LMX: os.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c72ae732ffed8e59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3743)

  Переместите pointer в файл, обработанный mmap, на указанное offset.

  **Форма вызова [`apr_mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3743):**

  ```lm2
  os\memory\apr\mmap_offset(input_addr input_mm input_offset)
  ```

  **Реализация C:** [common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fcommon.c&lang=ru#line-33)

  Источник: [apr_mmap.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:3733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3733) · [apr_mmap.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:3733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62eede0a35b0dac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3953)

  Присоединитесь к сегменту общей memory, созданному другим процессом.

  **Форма вызова [`apr_shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3953):**

  ```lm2
  os\memory\apr\shm_attach(input_m input_filename input_pool)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-113) · [os2/shm.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-85) · [unix/shm.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-532) · [win32/shm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-393)

  Источник: [apr_shm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:3942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3942) · [apr_shm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:3942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3942)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_748a7819af53c4c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3971)

  Присоединитесь к сегменту общей memory, созданному другим процессом, с обработкой, зависящей от платформы.

  **Форма вызова [`apr_shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3971):**

  ```lm2
  os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-155) · [os2/shm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-107) · [unix/shm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-666) · [win32/shm.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-351)

  Источник: [apr_shm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-173) · [Адаптер LMX: os.lm2:3958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3958) · [apr_shm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-183) · [Адаптер LMX: os.lm2:3958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08dba13bfc0dc8c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4176)

  Получите базовый адрес сегмента общей memory. Примечание. Этот адрес можно использовать только в address space вызывающего абонента, поскольку этот API не гарантирует, что другие процессы подключения будут поддерживать такое же сопоставление адресов.

  **Результат:** адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4176):**

  ```lm2
  os\memory\apr\shm_baseaddr_get(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-169) · [os2/shm.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-126) · [unix/shm.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-681) · [win32/shm.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-407)

  Источник: [apr_shm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-195) · [Адаптер LMX: os.lm2:4167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4167) · [apr_shm.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-204) · [Адаптер LMX: os.lm2:4167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10a659799c0540d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L3915)

  Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create`](../../docs/core_catalog/bindings/os.lm2#L3915):**

  ```lm2
  os\memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины.

  Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-36) · [os2/shm.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-29) · [unix/shm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-144) · [win32/shm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-243)

  Источник: [apr_shm.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-46) · [Адаптер LMX: os.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3900) · [apr_shm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-70) · [Адаптер LMX: os.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3900)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0448267e7a093da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3937)

  Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3937):**

  ```lm2
  os\memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины.

  Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-74) · [os2/shm.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-59) · [unix/shm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-424) · [win32/shm.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-117)

  Источник: [apr_shm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-90) · [Адаптер LMX: os.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3920) · [apr_shm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-115) · [Адаптер LMX: os.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3920)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d92c691e5e3bb4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4146)

  Уничтожить сегмент общей memory и связанную с ним memory.

  **Форма вызова [`apr_shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4146):**

  ```lm2
  os\memory\apr\shm_destroy(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-83) · [os2/shm.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-68) · [unix/shm.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-502) · [win32/shm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-251)

  Источник: [apr_shm.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131) · [apr_shm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57d7292358fa4c0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4152)

  Отсоединиться от сегмента общей memory, не уничтожая его.

  **Форма вызова [`apr_shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4152):**

  ```lm2
  os\memory\apr\shm_detach(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-163) · [os2/shm.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-115) · [unix/shm.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-674) · [win32/shm.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-400)

  Источник: [apr_shm.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131) · [apr_shm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-193) · [Адаптер LMX: os.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4131)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0ef60bbcc4775e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3420)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его.

  **Форма вызова [`apr_shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3420):**

  ```lm2
  os\memory\apr\shm_remove(input_filename input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-91) · [os2/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-74) · [unix/shm.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-433) · [win32/shm.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-258)

  Источник: [apr_shm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3410) · [apr_shm.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-136) · [Адаптер LMX: os.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_336c214381fd8f9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4163)

  Получить длину сегмента общей memory в byte.

  **Форма вызова [`apr_shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4163):**

  ```lm2
  os\memory\apr\shm_size_get(input_m)
  ```

  <a id="worked-capi_09b93b9ae4b68927"></a>
  **Пример на LMX · `apr_shm_size_get`**

  Соберём входные данные для `shm_size_get` в одном описании метода.

  ```lm2
  ReadShmSizeGet:
      const: @os\memory\apr\apr_shm_t: m
      return: os\memory\apr\apr_size_t
      run:
          return: os\memory\apr\shm_size_get(m)
  ```

  При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [beos/shm.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-174) · [os2/shm.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-131) · [unix/shm.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-686) · [win32/shm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-412)

  Источник: [apr_shm.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4157) · [apr_shm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_09b93b9ae4b68927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5732)

  Возвращает внутренний размер блока, а не исходный размер запроса

  **Форма вызова [`tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5732):**

  ```lm2
  os\memory\tlsf\tlsf_block_size(input_ptr)
  ```

  **Реализация C:** [tlsf.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-921)

  Источник: [tlsf.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-68) · [Адаптер LMX: os.lm2:5726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5726) · [tlsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:5726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5726)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9f2e58c0cf353).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5673)

  **Форма вызова [`tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5673):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_max()
  ```

  **Реализация C:** [tlsf.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-960)

  Источник: [tlsf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9dcc7295e2083).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5678)

  **Форма вызова [`tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5678):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_min()
  ```

  **Реализация C:** [tlsf.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-955)

  Источник: [tlsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_7cae2946c705ca8a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

<a id="purpose-bytes"></a>
## Копирование и сравнение байтов

Операции работают с заданными диапазонами; их длина передаётся явно.

| Аргументы | Назначение и применение |
| --- | --- |
| `malloc_func`, `calloc_func`, `realloc_func`, `free_func` | Входные функции управления памятью SDL. Их устанавливают до первых выделений SDL, чтобы выделение и освобождение использовали совместимый набор. |
| `dst`, `src`, `len`, `dest`, `source`, `size`, `n` | Исходный и выходной диапазоны для копирования; len/size/n — число байтов. Memcpy/memcopy требует неперекрывающиеся диапазоны, memmove допускает перекрытие. |
| `s1`, `s2`, `len`, `size`, `a`, `b`, `n` | Два входных диапазона для побайтового сравнения и их длина в байтах. Знак результата задаёт порядок; 0 означает совпадение. |
| `dst`, `c`, `len`, `val`, `dwords`, `data`, `byte_value`, `size`, `value`, `n` | Memset заполняет байты dst/data значением младшего байта c/value/byte_value; len/size/n — число байтов. SDL_memset4 записывает dwords 32-битных значений val, поэтому dwords считает элементы, а не байты. |
| `i`, `j`, `size` | Два изменяемых участка размером size байтов, содержимое которых gb_memswap меняет местами. |
| `rmm`, `entity` | Менеджер RMM и адрес выделенного им блока entity; offset_get переводит адрес в смещение apr_rmm_off_t. |

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5419)

  Замените function распределения memory SDL на собственный набор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5419):**

  ```lm2
  os\memory\sdl\SetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <a id="worked-capi_d641caaf7fb113a8"></a>
  **Пример на LMX · `SDL_SetMemoryFunctions`**

  Сохраним ответ `SetMemoryFunctions` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\memory\sdl\SetMemoryFunctions(malloc_func calloc_func realloc_func free_func)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Небезопасно вызывать эту function после того, как были сделаны какие-либо выделения, поскольку будущие вызовы SDL_free будут использовать новый allocator, даже если они поступили из SDL_malloc, созданного с использованием старого!

  Если она используется, обычно это должен быть первый вызов библиотеки SDL, если не самое первое, что делается во время запуска программы.

  безопасность thread: эту function можно безопасно вызывать из любого thread, но не следует заменять function memory после выделения memory!

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMemoryFunctions
  са: SDL_GetOriginalMemoryFunctions

  </details>

  **Реализация C:** [SDL_malloc.c:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6417)

  Источник: [SDL_stdinc.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1552) · [Адаптер LMX: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406) · [SDL_stdinc.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1578) · [Адаптер LMX: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d641caaf7fb113a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_SetMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5436)

  Сравните два buffer memory.

  **Результат:** меньше нуля, если s1 равно "less than" s2, больше нуля, если s1 равно "greater than" s2, и ноль, если buffer совпадают точно для byte `len`.

  **Форма вызова [`SDL_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5436):**

  ```lm2
  os\memory\sdl\memcmp(input_s1 input_s2 input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-695)

  Источник: [SDL_stdinc.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2677) · [Адаптер LMX: os.lm2:5424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5424) · [SDL_stdinc.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2691) · [Адаптер LMX: os.lm2:5424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed7d854fd97afc58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memcmp](https://wiki.libsdl.org/SDL3/SDL_memcmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9)

  Скопируйте непересекающуюся memory.

  **Результат:** `dst`.

  **Форма вызова `SDL_memcpy`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Области memory не должны перекрываться. Если да, используйте вместо этого SDL_memmove().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_memmove

  </details>

  **Реализация C:** [SDL_memcpy.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memcpy.c&lang=ru#line-30)

  Источник: [SDL_stdinc.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2487) · [Описание LMX: platform_extra_sdl3.lmx:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6303) · [SDL_stdinc.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2505) · [Описание LMX: platform_extra_sdl3.lmx:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_284709e45d20b3d9).

  **По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memcpy](https://wiki.libsdl.org/SDL3/SDL_memcpy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb)

  Скопируйте диапазоны memory, которые могут перекрываться.

  **Результат:** `dst`.

  **Форма вызова `SDL_memmove`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это нормально, если области memory перекрываются. Если вы уверены, что регионы никогда не перекрываются, использование SDL_memcpy() может улучшить производительность.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_memcpy

  </details>

  **Реализация C:** [SDL_memmove.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memmove.c&lang=ru#line-30)

  Источник: [SDL_stdinc.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2544) · [Описание LMX: platform_extra_sdl3.lmx:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6304) · [SDL_stdinc.h:2561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2561) · [Описание LMX: platform_extra_sdl3.lmx:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1babe0bd421fc5cb).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memmove](https://wiki.libsdl.org/SDL3/SDL_memmove) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da)

  Инициализировать все byte buffer memory определенным значением.

  **Результат:** `dst`.

  **Форма вызова `SDL_memset`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function установит byte `len`, на которые указывает `dst`, в значение, указанное в `c`.

  Несмотря на то, что `c` — это `int`, а не `char`, это работает только с byte; `c` должен быть значением от 0 до 255 включительно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_memset.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=ru#line-30)

  Источник: [SDL_stdinc.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2571) · [Описание LMX: platform_extra_sdl3.lmx:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6305) · [SDL_stdinc.h:2589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2589) · [Описание LMX: platform_extra_sdl3.lmx:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0c24590daabf4da).

  **По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memset](https://wiki.libsdl.org/SDL3/SDL_memset) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5477)

  Инициализируйте все битовые слова 32 buffer memory определенным значением.

  **Результат:** `dst`.

  **Форма вызова [`SDL_memset4`](../../docs/core_catalog/bindings/os.lm2#L5477):**

  ```lm2
  os\memory\sdl\memset4(input_dst input_val input_dwords)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function установит buffer значений `dwords` Uint32, на который указывает `dst`, в значение, указанное в `val`.

  В отличие от SDL_memset, здесь устанавливаются значения bit 32, а не byte, поэтому они не ограничиваются диапазоном 0-255.

  . Обратите внимание, что memset() — это присвоение byte, а это присвоение bit 32, поэтому они не эквивалентны напрямую.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_memset.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=ru#line-83)

  Источник: [SDL_memset.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=ru#line-82) · [SDL_stdinc.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2591) · [Адаптер LMX: os.lm2:5466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12d4447e44a29330).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memset4](https://wiki.libsdl.org/SDL3/SDL_memset4) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4450)

  Вычислить offset перемещаемого выделения memory

  **Форма вызова [`apr_rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4450):**

  ```lm2
  os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-441)

  Источник: [apr_rmm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-119) · [Адаптер LMX: os.lm2:4442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4442) · [apr_rmm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-124) · [Адаптер LMX: os.lm2:4442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c25aa7678e28dd85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L4766)

  **Форма вызова [`gb_memcompare`](../../docs/core_catalog/bindings/os.lm2#L4766):**

  ```lm2
  os\memory\gb\memcompare(input_s1 input_s2 input_size)
  ```

  **Реализация в заголовке:** [gb.h:3938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3938) · [Адаптер LMX: os.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4757)

  Источник: [gb.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4757)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513c04371e168498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:819 (gb: gb_memcompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4757)

- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L4930)

  **Форма вызова [`gb_memcopy`](../../docs/core_catalog/bindings/os.lm2#L4930):**

  ```lm2
  os\memory\gb\memcopy(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3662) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

  Источник: [gb.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b4269e649637d2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:816 (gb: gb_memcopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L4937)

  **Форма вызова [`gb_memmove`](../../docs/core_catalog/bindings/os.lm2#L4937):**

  ```lm2
  os\memory\gb\memmove(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3822) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

  Источник: [gb.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0be80850377bfa5d).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:817 (gb: gb_memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4921)

- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L5032)

  **Форма вызова [`gb_memset`](../../docs/core_catalog/bindings/os.lm2#L5032):**

  ```lm2
  os\memory\gb\memset(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3869) · [Адаптер LMX: os.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5023)

  Источник: [gb.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5023)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e2f57d4c3a035723).

  **По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:818 (gb: gb_memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5023)

- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L5018)

  **Форма вызова [`gb_memswap`](../../docs/core_catalog/bindings/os.lm2#L5018):**

  ```lm2
  os\memory\gb\memswap(input_i input_j input_size)
  ```

  **Реализация в заголовке:** [gb.h:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3956) · [Адаптер LMX: os.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5010)

  Источник: [gb.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5010)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b5a79f907259b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:820 (gb: gb_memswap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5010)

- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4554)

  **Форма вызова [`lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4554):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
  ```

  **Реализация C:** [memcmp.c:3 (memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-37) · [Адаптер LMX: os.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4545)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e3d3c92578b9a147).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4605)

  **Форма вызова [`lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4605):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
  ```

  **Реализация C:** [memcpy.c:49 (memcpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=ru#line-49)

  Источник: [lmx_ea_libc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-34) · [Адаптер LMX: os.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4596)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_195a6386dbe920a8).

  **По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4612)

  **Форма вызова [`lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4612):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
  ```

  **Реализация C:** [memmove.c:3 (memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-35) · [Адаптер LMX: os.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4596)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a801a34c83a6bb99).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4626)

  **Форма вызова [`lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4626):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
  ```

  **Реализация C:** [memset.c:7 (memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-36) · [Адаптер LMX: os.lm2:4617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4617)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_186cf5fad08173b8).

  **По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-status"></a>
## Размеры и диагностика памяти

Запросы сообщают о размерах, выравнивании и состоянии выбранного механизма памяти.

### Обработка памяти

Операции работают с явно заданным диапазоном памяти и размером.

| Аргументы | Назначение и применение |
| --- | --- |
| `malloc_func`, `calloc_func`, `realloc_func`, `free_func` | Выходные указатели для функций памяти SDL: GetMemoryFunctions получает действующий набор, GetOriginalMemoryFunctions — первоначальный. |
| `rmm`, `lock`, `membuf`, `cont`, `memsize` | Init/attach записывает менеджер через rmm и использует внешнюю память membuf; init получает её размер memsize в байтах. Lock — общая блокировка, cont — пул описания менеджера. Detach освобождает локальное описание присоединения. |
| `rmm`, `entity` | Addr_get получает смещение entity в данном rmm и возвращает соответствующий адрес. |
| `arena`, `start`, `size`, `parent_arena` | Arena — заполняемое или проверяемое состояние gb. Init_from_memory использует size внешних байтов start; init_sub получает такой объём из parent_arena. Arena_check проверяет, что не осталось активных временных областей. |
| `data`, `byte_value`, `size`, `src`, `value`, `n` | Входной диапазон и искомый байт; size/n — длина в байтах. Memchr ищет вперёд, memrchr — с конца; результат указывает на найденный байт либо равен NULL. |
| `hay`, `hay_n`, `needle`, `needle_n` | Поиск needle_n байтов образца needle внутри hay длиной hay_n байтов; диапазоны могут содержать NUL. |
| `data`, `size` | Gb_virtual_memory создаёт описание уже существующего диапазона data/size. Сам вызов не выделяет и не отображает память. |

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5452)

  Получите текущий набор function memory SDL.

  **Форма вызова [`SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5452):**

  ```lm2
  os\memory\sdl\GetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: это не удерживает lock, поэтому не вызывайте ее в том маловероятном случае, когда фоновый thread одновременно вызывает SDL_SetMemoryFunctions.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetMemoryFunctions
  са: SDL_GetOriginalMemoryFunctions

  </details>

  **Реализация C:** [SDL_malloc.c:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6398)

  Источник: [SDL_stdinc.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1530) · [Адаптер LMX: os.lm2:5441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5441) · [SDL_stdinc.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1547) · [Адаптер LMX: os.lm2:5441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26abf8a240362665).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5461)

  Получите оригинальный набор function memory SDL.

  **Форма вызова [`SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5461):**

  ```lm2
  os\memory\sdl\GetOriginalMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это то, что SDL_malloc и его друзья будут использовать по умолчанию, если не было вызова SDL_SetMemoryFunctions. Это не обязательно использование function `malloc` среды выполнения C за кулисами! Различные платформы и конфигурации сборки могут делать множество неожиданных вещей.

  Определите это, если вы хотите отслеживать количество активных выделений.
  #define SDL_TRACK_ALLOCATION_COUNT

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_malloc.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6379)

  Источник: [SDL_malloc.c:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6368) · [SDL_stdinc.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1508) · [Адаптер LMX: os.lm2:5441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea6512ccfcdfcb2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetOriginalMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetOriginalMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4417)

  Получить физический адрес перемещаемого выделения memory.

  **Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4417):**

  ```lm2
  os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
  ```

  <a id="worked-capi_1c80865e12352976"></a>
  **Пример на LMX · `apr_rmm_addr_get`**

  Сохраним адрес, возвращённый `rmm_addr_get`, и проверим его перед обращением к данным.

  ```lm2
  @: address := os\memory\apr_util\rmm_addr_get(rmm entity)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_rmm.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-434)

  Источник: [apr_rmm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-111) · [Адаптер LMX: os.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4408) · [apr_rmm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:4408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1c80865e12352976).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4502)

  Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

  **Форма вызова [`apr_rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4502):**

  ```lm2
  os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
  ```

  **Реализация C:** [apr_rmm.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-281)

  Источник: [apr_rmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:4490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4490) · [apr_rmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:4490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e3e9a267d77b5f92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4519)

  Отсоединиться от управляемого блока memory.

  **Форма вызова [`apr_rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4519):**

  ```lm2
  os\memory\apr_util\rmm_detach(input_rmm)
  ```

  **Реализация C:** [apr_rmm.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-301)

  Источник: [apr_rmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507) · [apr_rmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_648e56c36331dad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4485)

  Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

  **Форма вызова [`apr_rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4485):**

  ```lm2
  os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
  ```

  **Реализация C:** [apr_rmm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-213)

  Источник: [apr_rmm.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-45) · [Адаптер LMX: os.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4470) · [apr_rmm.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:4470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4470)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b15de209146a276e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5200)

  **Форма вызова [`gb_arena_check`](../../docs/core_catalog/bindings/os.lm2#L5200):**

  ```lm2
  os\memory\gb\arena_check(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5354) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

  Источник: [gb.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e3651ac62f58b712).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1173 (gb: gb_arena_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5196)

- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5089)

  **Форма вызова [`gb_arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5089):**

  ```lm2
  os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5308) · [Адаптер LMX: os.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5081)

  Источник: [gb.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5081)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b72b7620e31681e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1166 (gb: gb_arena_init_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5081)

- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5102)

  **Форма вызова [`gb_arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5102):**

  ```lm2
  os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
  ```

  **Реализация в заголовке:** [gb.h:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5325) · [Адаптер LMX: os.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5094)

  Источник: [gb.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5094)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0f877d3ef0b5d67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1168 (gb: gb_arena_init_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5094)

- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L4780)

  **Форма вызова [`gb_memchr`](../../docs/core_catalog/bindings/os.lm2#L4780):**

  ```lm2
  os\memory\gb\memchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3994) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

  Источник: [gb.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4a1aef0335fe53ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:821 (gb: gb_memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L4787)

  **Форма вызова [`gb_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4787):**

  ```lm2
  os\memory\gb\memrchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4020) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

  Источник: [gb.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_420b6e009dcbd52d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:822 (gb: gb_memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4771)

- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5005)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5005):**

  ```lm2
  os\memory\gb\virtual_memory(input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Виртуальная memory

  </details>

  **Реализация в заголовке:** [gb.h:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5181) · [Адаптер LMX: os.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4997)

  Источник: [gb.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5175) · [Адаптер LMX: os.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4997) · [gb.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4997)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513f092ec8b81038).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1068 (gb: gb_virtual_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4997)

- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4568)

  **Форма вызова [`lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4568):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
  ```

  **Реализация C:** [memchr.c:13 (memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=ru#line-13)

  Источник: [lmx_ea_libc.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-38) · [Адаптер LMX: os.lm2:4559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4559)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b3ba37911e6f72b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4591)

  **Форма вызова [`lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4591):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
  ```

  **Реализация C:** [memmem.c:34 (memmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=ru#line-34)

  Источник: [lmx_ea_libc.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-40) · [Адаптер LMX: os.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4580)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7d3aad6999a6938d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4575)

  **Форма вызова [`lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4575):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
  ```

  **Реализация C:** [memrchr.c:7 (__memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-39) · [Адаптер LMX: os.lm2:4559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4559)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9aec3123261ce331).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4513)

  Уничтожить управляемый блок memory.

  **Форма вызова [`apr_rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4513):**

  ```lm2
  os\memory\apr_util\rmm_destroy(input_rmm)
  ```

  <a id="worked-capi_4eee75ff7cdc2c0b"></a>
  **Пример на LMX · `apr_rmm_destroy`**

  Вызовем `rmm_destroy` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  os\memory\apr_util\apr_status_t: observed := os\memory\apr_util\rmm_destroy(rmm)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_rmm.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-248)

  Источник: [apr_rmm.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507) · [apr_rmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4eee75ff7cdc2c0b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Выравнивание и размеры

Размер и граница выравнивания определяют допустимое размещение блока.

| Аргументы | Назначение и применение |
| --- | --- |
| `n` | Число планируемых выделений alloc/calloc, для которого apr_rmm_overhead_get рассчитывает дополнительную служебную память. |
| `arena`, `alignment` | Alignment — требуемая степень двойки в байтах. Alignment_of возвращает размер отступа до следующего выровненного адреса арены, size_remaining — оставшиеся байты после этого отступа. |
| `a`, `ptr`, `old_size`, `new_size`, `alignment` | A — средство, выделившее ptr. Old_size и new_size — прежний и новый размеры в байтах; resize_align дополнительно задаёт выравнивание. Используйте возвращённый адрес: блок может переместиться. |
| `alignment_out` | Необязательный выход для гранулярности выравнивания виртуальной памяти. Сам результат — размер страницы в байтах; на Windows гранулярность выделения может отличаться от размера страницы. |
| `tlsf`, `align`, `bytes` | Tlsf_memalign выделяет bytes байтов из данного менеджера с выравниванием align. |

Tlsf_align_size и tlsf_size без аргументов возвращают базовое выравнивание и размер управляющей структуры TLSF в байтах.

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4391)

  Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

  **Форма вызова [`apr_rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4391):**

  ```lm2
  os\memory\apr_util\rmm_overhead_get(input_n)
  ```

  **Реализация C:** [apr_rmm.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-451)

  Источник: [apr_rmm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-126) · [Адаптер LMX: os.lm2:4385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4385) · [apr_rmm.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:4385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eba4e2407d9643f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5070)

  **Форма вызова [`gb_arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5070):**

  ```lm2
  os\memory\gb\arena_alignment_of(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5336) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

  Источник: [gb.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7a5618cf5c23ab0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1171 (gb: gb_arena_alignment_of)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5076)

  **Форма вызова [`gb_arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5076):**

  ```lm2
  os\memory\gb\arena_size_remaining(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5349) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

  Источник: [gb.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7c620084fbf34473).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1172 (gb: gb_arena_size_remaining)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5063)

- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L4898)

  **Форма вызова [`gb_resize`](../../docs/core_catalog/bindings/os.lm2#L4898):**

  ```lm2
  os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
  ```

  **Реализация в заголовке:** [gb.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4035) · [Адаптер LMX: os.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4887)

  Источник: [gb.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4887)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3883ebcaccc40bf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1121 (gb: gb_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4887)

- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L4916)

  **Форма вызова [`gb_resize_align`](../../docs/core_catalog/bindings/os.lm2#L4916):**

  ```lm2
  os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4036) · [Адаптер LMX: os.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4903)

  Источник: [gb.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4903)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_388e80a633a374b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1122 (gb: gb_resize_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:4903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4903)

- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5245)

  **Форма вызова [`gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5245):**

  ```lm2
  os\memory\gb\virtual_memory_page_size(input_alignment_out)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5238) · [Адаптер LMX: os.lm2:5240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5240) · [gb.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5285) · [Адаптер LMX: os.lm2:5240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5240)

  Источник: [gb.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5240)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61547321e61465d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1073 (gb: gb_virtual_memory_page_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5240)

- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5663)

  **Пример LMX:**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  Ожидаемый результат — `8`.

  **Форма вызова [`tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5663):**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  **Реализация C:** [tlsf.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-950)

  Источник: [tlsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3fc7eeb5bb58776d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5654)

  **Форма вызова [`tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5654):**

  ```lm2
  os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
  ```

  **Реализация C:** [tlsf.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1123)

  Источник: [tlsf.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:5645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5645)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_95e289a10228409f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5691)

  Накладные расходы/ограничения внутренних structure.

  **Форма вызова [`tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5691):**

  ```lm2
  os\memory\tlsf\tlsf_size()
  ```

  <a id="worked-capi_3d226a183b34852d"></a>
  **Пример на LMX · `tlsf_size`**

  Сравним результат `tlsf_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := os\memory\tlsf\tlsf_size()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  * Размер structure TLSF в данном блоке memory, передаваемом в
  * tlsf_create, соответствует размеру control_t.

  </details>

  **Реализация C:** [tlsf.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-945)

  Источник: [tlsf.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-941) · [tlsf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-71) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3d226a183b34852d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Пример на LMX · `tlsf_align_size`

Перед размещением пула памяти TLSF узнаем требуемое выравнивание его адреса.

```lm2
PoolAlignment:
    return: size_t
    run:
        return: os\memory\tlsf\tlsf_align_size()
```

В зависимости от разрядности оно равно 4 или 8 байтам. Начальный адрес должен делиться на полученное число без остатка.

[`tlsf_align_size`](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3fc7eeb5bb58776d) · [Исходные данные](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L54)

**Практические примеры**

- [Изменить размер блока в собственном пуле](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#scenario-more_systems_tlsf_resize)

### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Внешняя память для управляющей структуры TLSF: не менее tlsf_size() байтов с выравниванием tlsf_align_size(). Tlsf_create инициализирует структуру на месте; рабочие пулы добавляют отдельно. |
| `tlsf` | Созданный менеджер TLSF. Check возвращает 0 при целостном состоянии. Destroy в поставляемой реализации не освобождает внешнюю память; её владелец завершает использование пулов и освобождает их сам. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5753)

  Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

  **Форма вызова [`tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5753):**

  ```lm2
  os\memory\tlsf\tlsf_check(input_tlsf)
  ```

  <a id="worked-capi_6cd6e0531a558856"></a>
  **Пример на LMX · `tlsf_check`**

  Сверим ответ `tlsf_check` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := os\memory\tlsf\tlsf_check(tlsf)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tlsf.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-844)

  Источник: [tlsf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5747) · [tlsf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-83) · [Адаптер LMX: os.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5747)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_6cd6e0531a558856).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5722)

  Создать/уничтожить пул memory.

  **Форма вызова [`tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5722):**

  ```lm2
  os\memory\tlsf\tlsf_create(input_mem)
  ```

  **Реализация C:** [tlsf.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1076)

  Источник: [tlsf.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-52) · [Адаптер LMX: os.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5716) · [tlsf.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-53) · [Адаптер LMX: os.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5716)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1ee0a5cb384c014b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5770)

  **Форма вызова [`tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5770):**

  ```lm2
  os\memory\tlsf\tlsf_destroy(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1104)

  Источник: [tlsf.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-55) · [Адаптер LMX: os.lm2:5766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5766)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_7f5bb61fc008155c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

[Все группы операторов](../operators.ru.md)
