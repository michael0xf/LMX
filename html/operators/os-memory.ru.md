# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4713) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4824) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5742) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L3287) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4480) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5524) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5680)

  Получите количество невыполненных (неосвобожденных) выделений.

  **Результат:** количество выделений или -1, если подсчет выделений отключен.

  **Форма вызова [`SDL_GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5680):**

  ```lm2
  os\memory\sdl\GetNumAllocations()
  ```

  <a id="worked-capi_900cb5182f3b5292"></a>
  **Пример на LMX · `SDL_GetNumAllocations`**

  Сравним результат `GetNumAllocations` с порогом 16, включая саму границу.

  ```lm2
  int: measured := os\memory\sdl\GetNumAllocations(), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_malloc.c:6442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6442)

  Источник: [SDL_stdinc.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1625) · [Адаптер LMX: os.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5673) · [SDL_stdinc.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1635) · [Адаптер LMX: os.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_900cb5182f3b5292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetNumAllocations](https://wiki.libsdl.org/SDL3/SDL_GetNumAllocations) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4209)

  Удалить mmap'ed.

  **Форма вызова [`apr_mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4209):**

  ```lm2
  os\memory\apr\mmap_delete(input_mm)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-167) · [win32/mmap.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-156)

  Источник: [apr_mmap.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-148) · [Адаптер LMX: os.lm2:4203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4203) · [apr_mmap.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:4203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4203)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e551359168b3cee5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4297)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу.

  **Форма вызова [`apr_shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4297):**

  ```lm2
  os\memory\apr\shm_delete(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-103) · [os2/shm.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-80) · [unix/shm.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-492) · [win32/shm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-264)

  Источник: [apr_shm.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-139) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288) · [apr_shm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288)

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

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5709)

  Выделение memory в соответствии с определенным alignment.

  **Результат:** pointer на выровненную memory или NULL, если выделение не удалось.

  **Форма вызова [`SDL_aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5709):**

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

  Источник: [SDL_stdinc.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1583) · [Адаптер LMX: os.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5701) · [SDL_stdinc.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1605) · [Адаптер LMX: os.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7412534ed4ce2e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_aligned_alloc](https://wiki.libsdl.org/SDL3/SDL_aligned_alloc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5690)

  Свободная memory, выделенная SDL_aligned_alloc().

  **Форма вызова [`SDL_aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5690):**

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

  Источник: [SDL_stdinc.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1607) · [Адаптер LMX: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5685) · [SDL_stdinc.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1623) · [Адаптер LMX: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1fa6e8c39feaf99).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_aligned_free](https://wiki.libsdl.org/SDL3/SDL_aligned_free) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3627)

  Получите истинный размер, который будет выделен для данного размера (включая заголовок и alignment).

  **Результат:** Выровненный размер (или ноль при переполнении apr_size_t)

  **Форма вызова [`apr_allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3627):**

  ```lm2
  os\memory\apr\allocator_align(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-281)

  Источник: [apr_allocator.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-107) · [Адаптер LMX: os.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3618) · [apr_allocator.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3618)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_82781adb4160f8d7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L5055)

  Это достойное alignment по умолчанию?

  **Форма вызова [`gb_alloc_align`](../../docs/core_catalog/bindings/os.lm2#L5055):**

  ```lm2
  os\memory\gb\alloc_align(input_a input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4031) · [Адаптер LMX: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)

  Источник: [gb.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1108) · [Адаптер LMX: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046) · [gb.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_84885a0d3159e4fc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1117 (gb: gb_alloc_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [Адаптер LMX: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5046)

- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L5029)

  **Форма вызова [`gb_alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L5029):**

  ```lm2
  os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4041) · [Адаптер LMX: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)

  Источник: [gb.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8f86347cb8ce3ca7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1126 (gb: gb_alloc_copy_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [Адаптер LMX: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5019)

- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5335)

  **Форма вызова [`gb_pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5335):**

  ```lm2
  os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
  ```

  **Реализация в заголовке:** [gb.h:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5438) · [Адаптер LMX: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)

  Источник: [gb.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a07ee3ae2b9eafa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1211 (gb: gb_pool_init_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [Адаптер LMX: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5325)

- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5859)

  **Форма вызова [`tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5859):**

  ```lm2
  os\memory\tlsf\tlsf_alloc_overhead()
  ```

  **Реализация C:** [tlsf.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-975)

  Источник: [tlsf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_77116bb8edac684c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5876)

  * Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

  **Форма вызова [`tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5876):**

  ```lm2
  os\memory\tlsf\tlsf_pool_overhead()
  ```

  **Реализация C:** [tlsf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-970)

  Источник: [tlsf.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-965) · [tlsf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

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

- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L5720)

  Выделить неинициализированную memory.

  **Результат:** pointer на выделенную memory или NULL, если выделить memory не удалось.

  **Форма вызова [`SDL_malloc`](../../docs/core_catalog/bindings/os.lm2#L5720):**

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

  Источник: [SDL_stdinc.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1316) · [Адаптер LMX: os.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5713) · [SDL_stdinc.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1342) · [Адаптер LMX: os.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5713)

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

- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3702)

  Выделить блок memory из пула

  **Результат:** Выделенная memory

  **Форма вызова [`apr_palloc`](../../docs/core_catalog/bindings/os.lm2#L3702):**

  ```lm2
  os\memory\apr\palloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-810) · [apr_pools.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2898)

  Источник: [apr_pools.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693) · [apr_pools.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-430) · [Адаптер LMX: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4da0de8c89ad291c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3726)

  Отладочная версия apr_palloc

  **Результат:** См.: apr_palloc.

  **Форма вызова [`apr_palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3726):**

  ```lm2
  os\memory\apr\palloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1793) · [apr_pools.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2844)

  Источник: [apr_pools.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-436) · [Адаптер LMX: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3715) · [apr_pools.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-444) · [Адаптер LMX: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e919df55963b99fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3710)

  Выделите блок memory из пула и установите для всей memory значение 0.

  **Результат:** Выделенная memory

  **Форма вызова [`apr_pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3710):**

  ```lm2
  os\memory\apr\pcalloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-904) · [apr_pools.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2906)

  Источник: [apr_pools.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-456) · [Адаптер LMX: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693) · [apr_pools.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-463) · [Адаптер LMX: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef2fd7c12939a8ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3735)

  Отладочная версия apr_pcalloc

  **Результат:** См.: apr_pcalloc.

  **Форма вызова [`apr_pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3735):**

  ```lm2
  os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1809) · [apr_pools.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2850)

  Источник: [apr_pools.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-468) · [Адаптер LMX: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3715) · [apr_pools.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-476) · [Адаптер LMX: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_721b6d3df265bbf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4600)

  Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

  **Форма вызова [`apr_rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4600):**

  ```lm2
  os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-330)

  Источник: [apr_rmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4592) · [apr_rmm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_550e422b805d0719).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4607)

  Выделить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4607):**

  ```lm2
  os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-307)

  Источник: [apr_rmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4592) · [apr_rmm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-87) · [Адаптер LMX: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_79be1dcd7b38e37c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4635)

  Перераспределить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4635):**

  ```lm2
  os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-354)

  Источник: [apr_rmm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-89) · [Адаптер LMX: os.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4625) · [apr_rmm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4625)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0a88c3024ebeec0).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L5041)

  **Форма вызова [`gb_alloc`](../../docs/core_catalog/bindings/os.lm2#L5041):**

  ```lm2
  os\memory\gb\alloc(input_a input_size)
  ```

  **Реализация в заголовке:** [gb.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4032) · [Адаптер LMX: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)

  Источник: [gb.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_640823b8a8b3840e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1118 (gb: gb_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [Адаптер LMX: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5034)

- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L5014)

  Для gb_resize необходимо ли использовать old_size или только new_size?

  **Форма вызова [`gb_alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L5014):**

  ```lm2
  os\memory\gb\alloc_copy(input_a input_src input_size)
  ```

  **Реализация в заголовке:** [gb.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4038) · [Адаптер LMX: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)

  Источник: [gb.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1123) · [Адаптер LMX: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004) · [gb.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7517c7da0606cd9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1125 (gb: gb_alloc_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [Адаптер LMX: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5004)

- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4985)

  **Форма вызова [`gb_alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4985):**

  ```lm2
  os\memory\gb\alloc_str(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:4045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4045) · [Адаптер LMX: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)

  Источник: [gb.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9d4908fbcd11540b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1127 (gb: gb_alloc_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [Адаптер LMX: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4978)

- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4999)

  **Форма вызова [`gb_alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4999):**

  ```lm2
  os\memory\gb\alloc_str_len(input_a input_str input_len)
  ```

  **Реализация в заголовке:** [gb.h:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4049) · [Адаптер LMX: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)

  Источник: [gb.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b1f3afbd10e3cd9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1128 (gb: gb_alloc_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [Адаптер LMX: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4990)

- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5356)

  **Форма вызова [`gb_allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5356):**

  ```lm2
  os\memory\gb\allocation_header(input_data)
  ```

  **Реализация в заголовке:** [gb.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5530) · [Адаптер LMX: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)

  Источник: [gb.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_547bf89fb8748a84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1225 (gb: gb_allocation_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [Адаптер LMX: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5351)

- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5224)

  **Форма вызова [`gb_allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5224):**

  ```lm2
  os\memory\gb\allocation_header_fill(input_header input_data input_size)
  ```

  **Реализация в заголовке:** [gb.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5538) · [Адаптер LMX: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)

  Источник: [gb.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3cf8fa56d67fb8fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1226 (gb: gb_allocation_header_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [Адаптер LMX: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5216)

- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4807)

  **Форма вызова [`lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4807):**

  ```lm2
  os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
  ```

  **Реализация C:** [calloc.c:11 (calloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=ru#line-11)

  Источник: [lmx_ea_libc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4801)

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

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L5696)

  Освободить выделенную memory.

  **Форма вызова [`SDL_free`](../../docs/core_catalog/bindings/os.lm2#L5696):**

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

  Источник: [SDL_stdinc.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1409) · [Адаптер LMX: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5685) · [SDL_stdinc.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1427) · [Адаптер LMX: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a93018638c32ca).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_free](https://wiki.libsdl.org/SDL3/SDL_free) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4574)

  Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

  **Форма вызова [`apr_rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4574):**

  ```lm2
  os\memory\apr_util\rmm_free(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-386)

  Источник: [apr_rmm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-104) · [Адаптер LMX: os.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4566) · [apr_rmm.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-109) · [Адаптер LMX: os.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4566)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36ebf50e001f6120).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5380)

  **Форма вызова [`gb_arena_free`](../../docs/core_catalog/bindings/os.lm2#L5380):**

  ```lm2
  os\memory\gb\arena_free(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5328) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

  Источник: [gb.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47c0340f15a3bed5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1169 (gb: gb_arena_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L5066)

  **Форма вызова [`gb_free`](../../docs/core_catalog/bindings/os.lm2#L5066):**

  ```lm2
  os\memory\gb\free(input_a input_ptr)
  ```

  **Реализация в заголовке:** [gb.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4033) · [Адаптер LMX: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)

  Источник: [gb.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_964286874dec6ba1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1119 (gb: gb_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [Адаптер LMX: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5060)

- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L4867)

  **Форма вызова [`gb_free_all`](../../docs/core_catalog/bindings/os.lm2#L4867):**

  ```lm2
  os\memory\gb\free_all(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4034) · [Адаптер LMX: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)

  Источник: [gb.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47cf9a5382d7c9db).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1120 (gb: gb_free_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [Адаптер LMX: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4863)

- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5306)

  **Форма вызова [`gb_free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5306):**

  ```lm2
  os\memory\gb\free_list_init(input_fl input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5553) · [Адаптер LMX: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)

  Источник: [gb.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ba7cb8f4fdd48743).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1263 (gb: gb_free_list_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [Адаптер LMX: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5298)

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

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3639)

  Выделить блок памяти из allocator

  **Форма вызова [`apr_allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3639):**

  ```lm2
  os\memory\apr\allocator_alloc(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-497)

  Источник: [apr_allocator.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-86) · [Адаптер LMX: os.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3631) · [apr_allocator.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-92) · [Адаптер LMX: os.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3631)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_318d11e9d0f69b86).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4344)

  Создать новый allocator

  **Форма вызова [`apr_allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4344):**

  ```lm2
  os\memory\apr\allocator_create(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-181)

  Источник: [apr_allocator.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4338) · [apr_allocator.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_875643dd310abb71).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4198)

  Уничтожение allocator. Любые мемноды, не возвращенные allocator до уничтожения, будут _not_ как free()d.

  **Форма вызова [`apr_allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4198):**

  ```lm2
  os\memory\apr\allocator_destroy(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-198)

  Источник: [apr_allocator.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4193) · [apr_allocator.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-83) · [Адаптер LMX: os.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f3aaa74a489016b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3663)

  Освободите список блоков памяти, вернув их allocator. Список обычно завершается мемнодом со следующим field, установленным в NULL.

  **Форма вызова [`apr_allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3663):**

  ```lm2
  os\memory\apr\allocator_free(input_allocator input_memnode)
  ```

  **Реализация C:** [apr_pools.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-503)

  Источник: [apr_allocator.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3655) · [apr_allocator.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-103) · [Адаптер LMX: os.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_270d86c1591665e0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3650)

  Установите текущий порог, при котором allocator должен начать возвращать блоки в систему.

  **Форма вызова [`apr_allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3650):**

  ```lm2
  os\memory\apr\allocator_max_free_set(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-244)

  Источник: [apr_allocator.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-141) · [Адаптер LMX: os.lm2:3643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3643) · [apr_allocator.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-147) · [Адаптер LMX: os.lm2:3643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3643)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_833d8e9dc148ec00).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4189)

  Получить mutex, установленный в данный момент для allocator.

  **Форма вызова [`apr_allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4189):**

  ```lm2
  os\memory\apr\allocator_mutex_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-226)

  Источник: [apr_allocator.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-163) · [Адаптер LMX: os.lm2:4183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4183) · [apr_allocator.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-167) · [Адаптер LMX: os.lm2:4183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e44fc3456354c4f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3688)

  Установите mutex для использования allocator

  **Форма вызова [`apr_allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3688):**

  ```lm2
  os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
  ```

  **Реализация C:** [apr_pools.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-220)

  Источник: [apr_allocator.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:3681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3681) · [apr_allocator.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-159) · [Адаптер LMX: os.lm2:3681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0b8c6b15c455b603).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4179)

  Получить текущего владельца allocator

  **Форма вызова [`apr_allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4179):**

  ```lm2
  os\memory\apr\allocator_owner_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-239)

  Источник: [apr_allocator.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-134) · [Адаптер LMX: os.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4173) · [apr_allocator.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8a0710ee47396f9b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3676)

  XXX: посмотрим, сможем ли мы придумать что-нибудь получше. В настоящее время вы можете сделать пул владельцем, но если пул не использует allocator, он никогда не будет уничтожен.

  **Форма вызова [`apr_allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3676):**

  ```lm2
  os\memory\apr\allocator_owner_set(input_allocator input_pool)
  ```

  **Реализация C:** [apr_pools.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-233)

  Источник: [apr_allocator.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-125) · [Адаптер LMX: os.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3668) · [apr_allocator.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_74411d37e3b45a0f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4273)

  Получите function прерывания, связанную с указанным пулом.

  **Результат:** function прерывания для данного пула.

  **Форма вызова [`apr_pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4273):**

  ```lm2
  os\memory\apr\pool_abort_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2372)

  Источник: [apr_pools.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-502) · [Адаптер LMX: os.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4266) · [apr_pools.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-507) · [Адаптер LMX: os.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b070189d90fa1695).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3564)

  Установите function, которая будет вызываться при возникновении ошибки выделения. Если программа хочет, чтобы APR завершил работу при ошибке memory allocation, то можно вызвать эту function, чтобы установить используемый callback (для выполнения очистки и последующего выхода). Если эта function не вызывается, то APR вернет ошибку и ожидает, что вызывающая программа обработает ее соответствующим образом.

  **Форма вызова [`apr_pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3564):**

  ```lm2
  os\memory\apr\pool_abort_set(input_abortfunc input_pool)
  ```

  **Реализация C:** [apr_pools.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2366)

  Источник: [apr_pools.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-490) · [Адаптер LMX: os.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3554) · [apr_pools.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-498) · [Адаптер LMX: os.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3554)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_db2ca0eee6fd6981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4283)

  Найдите allocator пула

  **Форма вызова [`apr_pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4283):**

  ```lm2
  os\memory\apr\pool_allocator_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2389)

  Источник: [apr_pools.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-350) · [Адаптер LMX: os.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4277) · [apr_pools.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_639abca20c8ad815).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3787)

  Замените дочернюю function очистки ранее зарегистрированной очистки.

  **Форма вызова [`apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3787):**

  ```lm2
  os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В последней зарегистрированной очистке с `p`, имеющей те же значения данных и `plain_cleanup`, зарегистрированная дочерняя function очистки будет заменена на `child_cleanup.`.

  </details>

  **Реализация C:** [apr_pools.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2629)

  Источник: [apr_pools.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-667) · [Адаптер LMX: os.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3776) · [apr_pools.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-679) · [Адаптер LMX: os.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_580a134934c66df9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4150)

  Запустите все зарегистрированные дочерние процессы очистки для подготовки к вызову exec() в разветвленном дочернем элементе - закройте файлы и т. д., но *не* очищайте buffer ввода-вывода, *не* ждите подпроцессов и *не* освобождайте memory.

  **Форма вызова [`apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4150):**

  ```lm2
  os\memory\apr\pool_cleanup_for_exec()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2692) · [apr_pools.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2699)

  Источник: [apr_pools.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-709) · [Адаптер LMX: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4144) · [apr_pools.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-715) · [Адаптер LMX: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c24379bca1948eb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3801)

  Удалите ранее зарегистрированную function очистки.

  **Форма вызова [`apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3801):**

  ```lm2
  os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка с `p`, имеющая те же значения данных и `cleanup`, будет удалена.

  По какой-то странной причине этой function обрабатывается только plain_cleanup.

  </details>

  **Реализация C:** [apr_pools.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2566)

  Источник: [apr_pools.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-651) · [Адаптер LMX: os.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3792) · [apr_pools.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-663) · [Адаптер LMX: os.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3792)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4116059f17dec9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4168)

  Пустая function очистки.

  **Форма вызова [`apr_pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4168):**

  ```lm2
  os\memory\apr\pool_cleanup_null(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передается в apr_pool_cleanup_register(), когда очистка не требуется.

  </details>

  **Реализация C:** [apr_pools.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2716)

  Источник: [apr_pools.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-700) · [Адаптер LMX: os.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4162) · [apr_pools.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-707) · [Адаптер LMX: os.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_386e1f35338c8740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3818)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3818):**

  ```lm2
  os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  **Реализация C:** [apr_pools.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2504)

  Источник: [apr_pools.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-619) · [Адаптер LMX: os.lm2:3806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3806) · [apr_pools.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-628) · [Адаптер LMX: os.lm2:3806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3806)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f79ced5aab73f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3872)

  Немедленно запустите указанную function очистки и отмените ее регистрацию.

  **Форма вызова [`apr_pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3872):**

  ```lm2
  os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка `p`, имеющая те же значения данных и `cleanup`, будет удалена, а `cleanup` будет вызван с `data` в качестве argument.

  </details>

  **Реализация C:** [apr_pools.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2653)

  Источник: [apr_pools.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-685) · [Адаптер LMX: os.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3862) · [apr_pools.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-696) · [Адаптер LMX: os.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a859421a8778e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4244)

  Очистите всю memory в пуле и запустите все очистки. Это также уничтожает все подпулы. На самом деле это не освобождает memory, а просто позволяет пулу повторно использовать эту memory для следующего выделения.

  **Форма вызова [`apr_pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4244):**

  ```lm2
  os\memory\apr\pool_clear(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_pool_destroy()

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-920) · [apr_pools.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2914)

  Источник: [apr_pools.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4238) · [apr_pools.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-365) · [Адаптер LMX: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_145dfedb678bf212).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3750)

  Отладочная версия apr_pool_clear. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_clear в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_clear в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_clear напрямую.

  **Форма вызова [`apr_pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3750):**

  ```lm2
  os\memory\apr\pool_clear_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1893) · [apr_pools.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2856)

  Источник: [apr_pools.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-367) · [Адаптер LMX: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3740) · [apr_pools.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-380) · [Адаптер LMX: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3dd53daabcb4e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L4011)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create`](../../docs/core_catalog/bindings/os.lm2#L4011):**

  ```lm2
  os\memory\apr\pool_create(input_newpool input_parent)
  ```

  Источник: [apr_pools.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-301) · [Адаптер LMX: os.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4000) · [apr_pools.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-314) · [Адаптер LMX: os.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4e896e8777faf2b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4355)

  Создайте новый неуправляемый пул.

  **Форма вызова [`apr_pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4355):**

  ```lm2
  os\memory\apr\pool_create_core(input_newpool)
  ```

  Источник: [apr_pools.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-327) · [Адаптер LMX: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4349) · [apr_pools.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_033469b03fb18737).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3955)

  Создайте новый пул.

  **Форма вызова [`apr_pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3955):**

  ```lm2
  os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1131) · [apr_pools.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2948)

  Источник: [apr_pools.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3944) · [apr_pools.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3944)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fd68067c798b54f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3983)

  Отладочная версия apr_pool_create_core_ex.

  **Форма вызова [`apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3983):**

  ```lm2
  os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex_debug.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2086) · [apr_pools.c:2877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2877)

  Источник: [apr_pools.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-260) · [Адаптер LMX: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3971) · [apr_pools.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-264) · [Адаптер LMX: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d9fcf5692234bffe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4054)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4054):**

  ```lm2
  os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1039) · [apr_pools.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2933)

  Источник: [apr_pools.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-181) · [Адаптер LMX: os.lm2:4038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4038) · [apr_pools.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-196) · [Адаптер LMX: os.lm2:4038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c29962c25cfc890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L4033)

  Отладочная версия apr_pool_create_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L4033):**

  ```lm2
  os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1994) · [apr_pools.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2868)

  Источник: [apr_pools.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4016) · [apr_pools.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4c521c3410a9d05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4360)

  **Форма вызова [`apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4360):**

  ```lm2
  os\memory\apr\pool_create_unmanaged(input_newpool)
  ```

  Источник: [apr_pools.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-333) · [Адаптер LMX: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a2345c5ec91a6c1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3966)

  Создайте новый неуправляемый пул. Неуправляемый пул — это специальный пул без родительского элемента; он не будет уничтожен при apr_terminate. Его необходимо явно уничтожить, вызвав apr_pool_destroy, чтобы предотвратить утечку memory. Использование этой function не рекомендуется, подумайте дважды, действительно ли она вам нужна.

  **Форма вызова [`apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3966):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: любые дочерние очистки, зарегистрированные в новом пуле или в его подпулах, не будут выполняться во время вызова apr_proc_create(), поэтому ресурсы, созданные в иерархии пула "unmanaged", будут передаваться дочерним процессам.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1138) · [apr_pools.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2961)

  Источник: [apr_pools.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-210) · [Адаптер LMX: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3944) · [apr_pools.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-226) · [Адаптер LMX: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3944)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b48a0a89d83f65c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3995)

  Отладочная версия apr_pool_create_unmanaged_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_unmanaged_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_core_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_core_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3995):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2095) · [apr_pools.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2885)

  Источник: [apr_pools.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3971) · [apr_pools.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-284) · [Адаптер LMX: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef36af741f11d7eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4251)

  Уничтожьте бассейн. Это действие аналогично apr_pool_clear(), а затем освобождает всю memory. Это действительно освободит memory

  **Форма вызова [`apr_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4251):**

  ```lm2
  os\memory\apr\pool_destroy(input_p)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-972) · [apr_pools.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2922)

  Источник: [apr_pools.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-389) · [Адаптер LMX: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4238) · [apr_pools.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-395) · [Адаптер LMX: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4238)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_228191a45a91b2fd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3760)

  Отладочная версия apr_pool_destroy. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_destroy в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_destroy в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_debug напрямую.

  **Форма вызова [`apr_pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3760):**

  ```lm2
  os\memory\apr\pool_destroy_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1955) · [apr_pools.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2862)

  Источник: [apr_pools.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3740) · [apr_pools.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcd8bf9a73c6c582).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L3549)

  Найдите пул из чего-то выделенного в нем.

  **Результат:** Пул, в котором он размещен

  **Форма вызова [`apr_pool_find`](../../docs/core_catalog/bindings/os.lm2#L3549):**

  ```lm2
  os\memory\apr\pool_find(input_mem)
  ```

  **Реализация C:** [apr_pools.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2277)

  Источник: [apr_pools.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-770) · [Адаптер LMX: os.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3542) · [apr_pools.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-775) · [Адаптер LMX: os.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66fe0561c79c44b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4141)

  Настройте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_initialize.

  **Форма вызова [`apr_pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4141):**

  ```lm2
  os\memory\apr\pool_initialize()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-648) · [apr_pools.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1652)

  Источник: [apr_pools.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4134) · [apr_pools.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-164) · [Адаптер LMX: os.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c90d9119c769e4a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4224)

  Определите, является ли пул a предком пула b. при компиляции с APR_POOL_DEBUG эта function также вернет true, если A является пулом, для которого вызывающая сторона (с использованием apr_pool_join) гарантировала, что lifetime будет не меньше, чем у некоторого предка пула B.

  **Результат:** Истинно, если a является предком b, NULL считается предком всех пулов.

  **Форма вызова [`apr_pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4224):**

  ```lm2
  os\memory\apr\pool_is_ancestor(input_a input_b)
  ```

  **Реализация C:** [apr_pools.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2397)

  Источник: [apr_pools.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-518) · [Адаптер LMX: os.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4214) · [apr_pools.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-529) · [Адаптер LMX: os.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4214)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dff6f432232e09d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4234)

  Гарантируйте, что подпул имеет то же lifetime, что и родительский.

  **Форма вызова [`apr_pool_join`](../../docs/core_catalog/bindings/os.lm2#L4234):**

  ```lm2
  os\memory\apr\pool_join(input_p input_sub)
  ```

  **Реализация C:** [apr_pools.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2244)

  Источник: [apr_pools.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-762) · [Адаптер LMX: os.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4228) · [apr_pools.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-767) · [Адаптер LMX: os.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4228)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a48199a06c350de9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3857)

  Заблокировать пул

  **Форма вызова [`apr_pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3857):**

  ```lm2
  os\memory\apr\pool_lock(input_pool input_flag)
  ```

  **Реализация C:** [apr_pools.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2321)

  Источник: [apr_pools.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-786) · [Адаптер LMX: os.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3850) · [apr_pools.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-791) · [Адаптер LMX: os.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cd866911a67e0599).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3846)

  Сообщить о количестве byte, находящихся в настоящее время в пуле

  **Результат:** Количество byte

  **Форма вызова [`apr_pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3846):**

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

  Источник: [apr_pools.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-777) · [Адаптер LMX: os.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3837) · [apr_pools.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-783) · [Адаптер LMX: os.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75531af439b99605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4262)

  Получить родительский пул указанного пула.

  **Результат:** Родитель данного пула.

  **Форма вызова [`apr_pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4262):**

  ```lm2
  os\memory\apr\pool_parent_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2377)

  Источник: [apr_pools.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-510) · [Адаптер LMX: os.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4255) · [apr_pools.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-515) · [Адаптер LMX: os.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ef48c53a5b202c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3832)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3832):**

  ```lm2
  os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от apr_pool_cleanup_register, который регистрирует очистку, вызываемую после уничтожения всех подпулов, эта function регистрирует function, которая будет вызываться перед уничтожением любого из подпулов.

  </details>

  **Реализация C:** [apr_pools.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2536)

  Источник: [apr_pools.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-634) · [Адаптер LMX: os.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3823) · [apr_pools.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-646) · [Адаптер LMX: os.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d982e928f1b828e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3771)

  Пометить пул (дать ему имя)

  **Форма вызова [`apr_pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3771):**

  ```lm2
  os\memory\apr\pool_tag(input_pool input_tag)
  ```

  **Реализация C:** [apr_pools.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2420)

  Источник: [apr_pools.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-531) · [Адаптер LMX: os.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3764) · [apr_pools.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-536) · [Адаптер LMX: os.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9696868f98f7de64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4157)

  Уничтожьте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_terminate.

  **Форма вызова [`apr_pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4157):**

  ```lm2
  os\memory\apr\pool_terminate()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-711) · [apr_pools.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1733)

  Источник: [apr_pools.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-166) · [Адаптер LMX: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4144) · [apr_pools.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-172) · [Адаптер LMX: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8b357993637937f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3887)

  Верните данные, связанные с текущим пулом.

  **Форма вызова [`apr_pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3887):**

  ```lm2
  os\memory\apr\pool_userdata_get(input_data input_key input_pool)
  ```

  **Реализация C:** [apr_pools.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2475)

  Источник: [apr_pools.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-594) · [Адаптер LMX: os.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3877) · [apr_pools.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-600) · [Адаптер LMX: os.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3877)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d94cf1f5aa14f77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3596)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3596):**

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

  Источник: [apr_pools.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-544) · [Адаптер LMX: os.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3584) · [apr_pools.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-563) · [Адаптер LMX: os.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3584)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_37424d303ceb7aa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3613)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3613):**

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

  Источник: [apr_pools.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-569) · [Адаптер LMX: os.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3601) · [apr_pools.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-588) · [Адаптер LMX: os.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2d1f7c8137ac563).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5367)

  type распределения: alloc, free_all, изменение размера.

  **Форма вызова [`gb_arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5367):**

  ```lm2
  os\memory\gb\arena_allocator(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5361) · [Адаптер LMX: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)

  Источник: [gb.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1176) · [Адаптер LMX: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361) · [gb.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9cdd0166cb081bb6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1177 (gb: gb_arena_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [Адаптер LMX: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5361)

- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5139)

  **Форма вызова [`gb_arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5139):**

  ```lm2
  os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_75d91ff128c093e5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1178 (gb: gb_arena_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5237)

  **Форма вызова [`gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5237):**

  ```lm2
  os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5317) · [Адаптер LMX: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)

  Источник: [gb.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61a4f0cf7bb3aeeb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1167 (gb: gb_arena_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [Адаптер LMX: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5229)

- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5391)

  type распределения: выделить, бесплатно, free_all, изменить размер.

  **Форма вызова [`gb_free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5391):**

  ```lm2
  os\memory\gb\free_list_allocator(input_fl)
  ```

  **Реализация в заголовке:** [gb.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5571) · [Адаптер LMX: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)

  Источник: [gb.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1266) · [Адаптер LMX: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385) · [gb.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_aef628cdfdcea739).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1267 (gb: gb_free_list_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [Адаптер LMX: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5385)

- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5150)

  **Форма вызова [`gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5150):**

  ```lm2
  os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ec3ad3398e47f62e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1268 (gb: gb_free_list_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5293)

  **Форма вызова [`gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5293):**

  ```lm2
  os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5564) · [Адаптер LMX: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)

  Источник: [gb.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_31e1d7e0b369b0af).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1264 (gb: gb_free_list_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [Адаптер LMX: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5285)

- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5346)

  Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

  **Форма вызова [`gb_heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5346):**

  ```lm2
  os\memory\gb\heap_allocator()
  ```

  **Реализация в заголовке:** [gb.h:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4878) · [Адаптер LMX: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)

  Источник: [gb.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1142) · [Адаптер LMX: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339) · [gb.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_37586b9166e0c1d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1144 (gb: gb_heap_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [Адаптер LMX: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5339)

- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5161)

  **Форма вызова [`gb_heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5161):**

  ```lm2
  os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a0db980c7b2d80e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1145 (gb: gb_heap_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5402)

  type распределения: распределять, бесплатно

  **Форма вызова [`gb_pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5402):**

  ```lm2
  os\memory\gb\pool_allocator(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5476) · [Адаптер LMX: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)

  Источник: [gb.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1214) · [Адаптер LMX: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396) · [gb.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2e7399b32ed5df54).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1215 (gb: gb_pool_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [Адаптер LMX: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5396)

- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5172)

  **Форма вызова [`gb_pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5172):**

  ```lm2
  os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4c14a922abdba5b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1216 (gb: gb_pool_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [Адаптер LMX: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5123)

- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5410)

  **Форма вызова [`gb_pool_free`](../../docs/core_catalog/bindings/os.lm2#L5410):**

  ```lm2
  os\memory\gb\pool_free(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5469) · [Адаптер LMX: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

  Источник: [gb.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f411834760b53829).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1212 (gb: gb_pool_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [Адаптер LMX: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5406)

- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5320)

  **Форма вызова [`gb_pool_init`](../../docs/core_catalog/bindings/os.lm2#L5320):**

  ```lm2
  os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
  ```

  **Реализация в заголовке:** [gb.h:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5434) · [Адаптер LMX: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)

  Источник: [gb.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_34a2f3cb2f451f2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1210 (gb: gb_pool_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [Адаптер LMX: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5311)

- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5802)

  Добавить/удалить пулы memory.

  **Форма вызова [`tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5802):**

  ```lm2
  os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-980)

  Источник: [tlsf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5792) · [tlsf.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-59) · [Адаптер LMX: os.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5792)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_a4a44249e1e80267).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5904)

  **Форма вызова [`tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5904):**

  ```lm2
  os\memory\tlsf\tlsf_check_pool(input_pool)
  ```

  **Реализация C:** [tlsf.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-932)

  Источник: [tlsf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-84) · [Адаптер LMX: os.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5899)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_dbe1c9de6b052ea6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5765)

  **Форма вызова [`tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5765):**

  ```lm2
  os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1097)

  Источник: [tlsf.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-54) · [Адаптер LMX: os.lm2:5758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5758)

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

- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5787)

  **Форма вызова [`tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5787):**

  ```lm2
  os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
  ```

  **Реализация C:** [tlsf.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1180)

  Источник: [tlsf.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:5781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5781)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_31a02f439095fba3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5957)

  **Форма вызова [`tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5957):**

  ```lm2
  os\memory\tlsf\tlsf_get_pool(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1110)

  Источник: [tlsf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:5952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5952)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1444dfad5bbe19a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5832)

  malloc/memalign/realloc/free замены.

  **Форма вызова [`tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5832):**

  ```lm2
  os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
  ```

  **Реализация C:** [tlsf.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1115)

  Источник: [tlsf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:5824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5824) · [tlsf.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:5824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5824)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_461df9bc6b916efa).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5819)

  Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

  **Форма вызова [`tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5819):**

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

  Источник: [tlsf.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1195) · [tlsf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-65) · [Адаптер LMX: os.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5806)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_c81c88dc3c771f71).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5776)

  **Форма вызова [`tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5776):**

  ```lm2
  os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
  ```

  **Реализация C:** [tlsf.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1029)

  Источник: [tlsf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5770)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_d7ec2c6ba1a89a6f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5753)

  **Форма вызова [`tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5753):**

  ```lm2
  os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
  ```

  **Реализация C:** [tlsf.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-904)

  Источник: [tlsf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-81) · [Адаптер LMX: os.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5745)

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

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3924)

  Создайте новый файл mmap из существующего файла APR.

  **Форма вызова [`apr_mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3924):**

  ```lm2
  os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-74) · [win32/mmap.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-68)

  Источник: [apr_mmap.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-120) · [Адаптер LMX: os.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3907) · [apr_mmap.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-133) · [Адаптер LMX: os.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcbf43e70d2837b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3939)

  Дублируйте указанный MMAP.

  **Форма вызова [`apr_mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3939):**

  ```lm2
  os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-153) · [win32/mmap.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-142)

  Источник: [apr_mmap.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:3929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3929) · [apr_mmap.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-144) · [Адаптер LMX: os.lm2:3929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3929)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c72ae732ffed8e59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3902)

  Переместите pointer в файл, обработанный mmap, на указанное offset.

  **Форма вызова [`apr_mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3902):**

  ```lm2
  os\memory\apr\mmap_offset(input_addr input_mm input_offset)
  ```

  **Реализация C:** [common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fcommon.c&lang=ru#line-33)

  Источник: [apr_mmap.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3892) · [apr_mmap.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3892)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62eede0a35b0dac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L4112)

  Присоединитесь к сегменту общей memory, созданному другим процессом.

  **Форма вызова [`apr_shm_attach`](../../docs/core_catalog/bindings/os.lm2#L4112):**

  ```lm2
  os\memory\apr\shm_attach(input_m input_filename input_pool)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-113) · [os2/shm.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-85) · [unix/shm.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-532) · [win32/shm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-393)

  Источник: [apr_shm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4101) · [apr_shm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_748a7819af53c4c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L4130)

  Присоединитесь к сегменту общей memory, созданному другим процессом, с обработкой, зависящей от платформы.

  **Форма вызова [`apr_shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L4130):**

  ```lm2
  os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-155) · [os2/shm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-107) · [unix/shm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-666) · [win32/shm.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-351)

  Источник: [apr_shm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-173) · [Адаптер LMX: os.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4117) · [apr_shm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-183) · [Адаптер LMX: os.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08dba13bfc0dc8c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4333)

  Получите базовый адрес сегмента общей memory. Примечание. Этот адрес можно использовать только в address space вызывающего абонента, поскольку этот API не гарантирует, что другие процессы подключения будут поддерживать такое же сопоставление адресов.

  **Результат:** адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4333):**

  ```lm2
  os\memory\apr\shm_baseaddr_get(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-169) · [os2/shm.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-126) · [unix/shm.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-681) · [win32/shm.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-407)

  Источник: [apr_shm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-195) · [Адаптер LMX: os.lm2:4324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4324) · [apr_shm.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-204) · [Адаптер LMX: os.lm2:4324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4324)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10a659799c0540d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L4074)

  Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create`](../../docs/core_catalog/bindings/os.lm2#L4074):**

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

  Источник: [apr_shm.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-46) · [Адаптер LMX: os.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4059) · [apr_shm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-70) · [Адаптер LMX: os.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0448267e7a093da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4096)

  Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4096):**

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

  Источник: [apr_shm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-90) · [Адаптер LMX: os.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4079) · [apr_shm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-115) · [Адаптер LMX: os.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d92c691e5e3bb4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4303)

  Уничтожить сегмент общей memory и связанную с ним memory.

  **Форма вызова [`apr_shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4303):**

  ```lm2
  os\memory\apr\shm_destroy(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-83) · [os2/shm.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-68) · [unix/shm.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-502) · [win32/shm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-251)

  Источник: [apr_shm.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-154) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288) · [apr_shm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57d7292358fa4c0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4309)

  Отсоединиться от сегмента общей memory, не уничтожая его.

  **Форма вызова [`apr_shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4309):**

  ```lm2
  os\memory\apr\shm_detach(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-163) · [os2/shm.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-115) · [unix/shm.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-674) · [win32/shm.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-400)

  Источник: [apr_shm.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288) · [apr_shm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-193) · [Адаптер LMX: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4288)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0ef60bbcc4775e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3579)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его.

  **Форма вызова [`apr_shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3579):**

  ```lm2
  os\memory\apr\shm_remove(input_filename input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-91) · [os2/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-74) · [unix/shm.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-433) · [win32/shm.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-258)

  Источник: [apr_shm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:3569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3569) · [apr_shm.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-136) · [Адаптер LMX: os.lm2:3569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_336c214381fd8f9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4320)

  Получить длину сегмента общей memory в byte.

  **Форма вызова [`apr_shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4320):**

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

  Источник: [apr_shm.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4314) · [apr_shm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_09b93b9ae4b68927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5925)

  Возвращает внутренний размер блока, а не исходный размер запроса

  **Форма вызова [`tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5925):**

  ```lm2
  os\memory\tlsf\tlsf_block_size(input_ptr)
  ```

  **Реализация C:** [tlsf.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-921)

  Источник: [tlsf.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-68) · [Адаптер LMX: os.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5919) · [tlsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5919)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9f2e58c0cf353).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5864)

  **Форма вызова [`tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5864):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_max()
  ```

  **Реализация C:** [tlsf.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-960)

  Источник: [tlsf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9dcc7295e2083).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5869)

  **Форма вызова [`tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5869):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_min()
  ```

  **Реализация C:** [tlsf.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-955)

  Источник: [tlsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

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

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5612)

  Замените function распределения memory SDL на собственный набор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5612):**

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

  Источник: [SDL_stdinc.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1552) · [Адаптер LMX: os.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5599) · [SDL_stdinc.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1578) · [Адаптер LMX: os.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d641caaf7fb113a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_SetMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5628)

  Сравните два buffer memory.

  **Результат:** меньше нуля, если s1 равно "less than" s2, больше нуля, если s1 равно "greater than" s2, и ноль, если buffer совпадают точно для byte `len`.

  **Форма вызова [`SDL_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5628):**

  ```lm2
  os\memory\sdl\memcmp(input_s1 input_s2 input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-695)

  Источник: [SDL_stdinc.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2677) · [Адаптер LMX: os.lm2:5617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5617) · [SDL_stdinc.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2691) · [Адаптер LMX: os.lm2:5617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5617)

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

- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5669)

  Инициализируйте все битовые слова 32 buffer memory определенным значением.

  **Результат:** `dst`.

  **Форма вызова [`SDL_memset4`](../../docs/core_catalog/bindings/os.lm2#L5669):**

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

  Источник: [SDL_memset.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=ru#line-82) · [SDL_stdinc.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2591) · [Адаптер LMX: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12d4447e44a29330).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_memset4](https://wiki.libsdl.org/SDL3/SDL_memset4) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4620)

  Вычислить offset перемещаемого выделения memory

  **Форма вызова [`apr_rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4620):**

  ```lm2
  os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-441)

  Источник: [apr_rmm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-119) · [Адаптер LMX: os.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4612) · [apr_rmm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-124) · [Адаптер LMX: os.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c25aa7678e28dd85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L4952)

  **Форма вызова [`gb_memcompare`](../../docs/core_catalog/bindings/os.lm2#L4952):**

  ```lm2
  os\memory\gb\memcompare(input_s1 input_s2 input_size)
  ```

  **Реализация в заголовке:** [gb.h:3938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3938) · [Адаптер LMX: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)

  Источник: [gb.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513c04371e168498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:819 (gb: gb_memcompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [Адаптер LMX: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4944)

- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L5111)

  **Форма вызова [`gb_memcopy`](../../docs/core_catalog/bindings/os.lm2#L5111):**

  ```lm2
  os\memory\gb\memcopy(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3662) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

  Источник: [gb.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b4269e649637d2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:816 (gb: gb_memcopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L5118)

  **Форма вызова [`gb_memmove`](../../docs/core_catalog/bindings/os.lm2#L5118):**

  ```lm2
  os\memory\gb\memmove(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3822) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

  Источник: [gb.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0be80850377bfa5d).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:817 (gb: gb_memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [Адаптер LMX: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5102)

- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L5211)

  **Форма вызова [`gb_memset`](../../docs/core_catalog/bindings/os.lm2#L5211):**

  ```lm2
  os\memory\gb\memset(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3869) · [Адаптер LMX: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)

  Источник: [gb.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e2f57d4c3a035723).

  **По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:818 (gb: gb_memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [Адаптер LMX: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5202)

- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L5197)

  **Форма вызова [`gb_memswap`](../../docs/core_catalog/bindings/os.lm2#L5197):**

  ```lm2
  os\memory\gb\memswap(input_i input_j input_size)
  ```

  **Реализация в заголовке:** [gb.h:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3956) · [Адаптер LMX: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)

  Источник: [gb.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b5a79f907259b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:820 (gb: gb_memswap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [Адаптер LMX: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5190)

- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4724)

  **Форма вызова [`lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4724):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
  ```

  **Реализация C:** [memcmp.c:3 (memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-37) · [Адаптер LMX: os.lm2:4716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4716)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e3d3c92578b9a147).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4775)

  **Форма вызова [`lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4775):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
  ```

  **Реализация C:** [memcpy.c:49 (memcpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=ru#line-49)

  Источник: [lmx_ea_libc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-34) · [Адаптер LMX: os.lm2:4766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4766)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_195a6386dbe920a8).

  **По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4782)

  **Форма вызова [`lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4782):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
  ```

  **Реализация C:** [memmove.c:3 (memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-35) · [Адаптер LMX: os.lm2:4766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4766)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a801a34c83a6bb99).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4796)

  **Форма вызова [`lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4796):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
  ```

  **Реализация C:** [memset.c:7 (memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-36) · [Адаптер LMX: os.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4787)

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

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5644)

  Получите текущий набор function memory SDL.

  **Форма вызова [`SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5644):**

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

  Источник: [SDL_stdinc.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1530) · [Адаптер LMX: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5633) · [SDL_stdinc.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1547) · [Адаптер LMX: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26abf8a240362665).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5653)

  Получите оригинальный набор function memory SDL.

  **Форма вызова [`SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5653):**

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

  Источник: [SDL_malloc.c:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6368) · [SDL_stdinc.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1508) · [Адаптер LMX: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea6512ccfcdfcb2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetOriginalMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetOriginalMemoryFunctions) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4587)

  Получить физический адрес перемещаемого выделения memory.

  **Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4587):**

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

  Источник: [apr_rmm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-111) · [Адаптер LMX: os.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4578) · [apr_rmm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1c80865e12352976).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4672)

  Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

  **Форма вызова [`apr_rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4672):**

  ```lm2
  os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
  ```

  **Реализация C:** [apr_rmm.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-281)

  Источник: [apr_rmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4660) · [apr_rmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e3e9a267d77b5f92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4689)

  Отсоединиться от управляемого блока memory.

  **Форма вызова [`apr_rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4689):**

  ```lm2
  os\memory\apr_util\rmm_detach(input_rmm)
  ```

  **Реализация C:** [apr_rmm.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-301)

  Источник: [apr_rmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4677) · [apr_rmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_648e56c36331dad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4655)

  Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

  **Форма вызова [`apr_rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4655):**

  ```lm2
  os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
  ```

  **Реализация C:** [apr_rmm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-213)

  Источник: [apr_rmm.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-45) · [Адаптер LMX: os.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4640) · [apr_rmm.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b15de209146a276e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5375)

  **Форма вызова [`gb_arena_check`](../../docs/core_catalog/bindings/os.lm2#L5375):**

  ```lm2
  os\memory\gb\arena_check(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5354) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

  Источник: [gb.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e3651ac62f58b712).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1173 (gb: gb_arena_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [Адаптер LMX: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5371)

- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5268)

  **Форма вызова [`gb_arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5268):**

  ```lm2
  os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5308) · [Адаптер LMX: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)

  Источник: [gb.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b72b7620e31681e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1166 (gb: gb_arena_init_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [Адаптер LMX: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5260)

- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5280)

  **Форма вызова [`gb_arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5280):**

  ```lm2
  os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
  ```

  **Реализация в заголовке:** [gb.h:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5325) · [Адаптер LMX: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)

  Источник: [gb.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0f877d3ef0b5d67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1168 (gb: gb_arena_init_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [Адаптер LMX: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5273)

- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L4966)

  **Форма вызова [`gb_memchr`](../../docs/core_catalog/bindings/os.lm2#L4966):**

  ```lm2
  os\memory\gb\memchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3994) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  Источник: [gb.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4a1aef0335fe53ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:821 (gb: gb_memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L4973)

  **Форма вызова [`gb_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4973):**

  ```lm2
  os\memory\gb\memrchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4020) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  Источник: [gb.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_420b6e009dcbd52d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:822 (gb: gb_memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [Адаптер LMX: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5185)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5185):**

  ```lm2
  os\memory\gb\virtual_memory(input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Виртуальная memory

  </details>

  **Реализация в заголовке:** [gb.h:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5181) · [Адаптер LMX: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)

  Источник: [gb.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5175) · [Адаптер LMX: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177) · [gb.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513f092ec8b81038).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1068 (gb: gb_virtual_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [Адаптер LMX: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5177)

- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4738)

  **Форма вызова [`lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4738):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
  ```

  **Реализация C:** [memchr.c:13 (memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=ru#line-13)

  Источник: [lmx_ea_libc.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-38) · [Адаптер LMX: os.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4729)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b3ba37911e6f72b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4761)

  **Форма вызова [`lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4761):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
  ```

  **Реализация C:** [memmem.c:34 (memmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=ru#line-34)

  Источник: [lmx_ea_libc.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-40) · [Адаптер LMX: os.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4750)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7d3aad6999a6938d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4745)

  **Форма вызова [`lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4745):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
  ```

  **Реализация C:** [memrchr.c:7 (__memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-39) · [Адаптер LMX: os.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4729)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9aec3123261ce331).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4683)

  Уничтожить управляемый блок memory.

  **Форма вызова [`apr_rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4683):**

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

  Источник: [apr_rmm.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4677) · [apr_rmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4677)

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

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4561)

  Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

  **Форма вызова [`apr_rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4561):**

  ```lm2
  os\memory\apr_util\rmm_overhead_get(input_n)
  ```

  **Реализация C:** [apr_rmm.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-451)

  Источник: [apr_rmm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-126) · [Адаптер LMX: os.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4555) · [apr_rmm.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eba4e2407d9643f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5249)

  **Форма вызова [`gb_arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5249):**

  ```lm2
  os\memory\gb\arena_alignment_of(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5336) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

  Источник: [gb.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7a5618cf5c23ab0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1171 (gb: gb_arena_alignment_of)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5255)

  **Форма вызова [`gb_arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5255):**

  ```lm2
  os\memory\gb\arena_size_remaining(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5349) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

  Источник: [gb.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7c620084fbf34473).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1172 (gb: gb_arena_size_remaining)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [Адаптер LMX: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5242)

- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L5081)

  **Форма вызова [`gb_resize`](../../docs/core_catalog/bindings/os.lm2#L5081):**

  ```lm2
  os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
  ```

  **Реализация в заголовке:** [gb.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4035) · [Адаптер LMX: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)

  Источник: [gb.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3883ebcaccc40bf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1121 (gb: gb_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5071)

- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L5097)

  **Форма вызова [`gb_resize_align`](../../docs/core_catalog/bindings/os.lm2#L5097):**

  ```lm2
  os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4036) · [Адаптер LMX: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)

  Источник: [gb.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_388e80a633a374b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1122 (gb: gb_resize_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [Адаптер LMX: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5086)

- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5420)

  **Форма вызова [`gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5420):**

  ```lm2
  os\memory\gb\virtual_memory_page_size(input_alignment_out)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5238) · [Адаптер LMX: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415) · [gb.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5285) · [Адаптер LMX: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)

  Источник: [gb.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61547321e61465d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:1073 (gb: gb_virtual_memory_page_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [Адаптер LMX: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5415)

- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5854)

  **Пример LMX:**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  Ожидаемый результат — `8`.

  **Форма вызова [`tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5854):**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  **Реализация C:** [tlsf.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-950)

  Источник: [tlsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3fc7eeb5bb58776d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5845)

  **Форма вызова [`tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5845):**

  ```lm2
  os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
  ```

  **Реализация C:** [tlsf.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1123)

  Источник: [tlsf.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:5837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5837)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_95e289a10228409f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5882)

  Накладные расходы/ограничения внутренних structure.

  **Форма вызова [`tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5882):**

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

  Источник: [tlsf.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-941) · [tlsf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-71) · [Адаптер LMX: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5849)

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

[`tlsf_align_size`](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3fc7eeb5bb58776d) · [Исходные данные](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L60)

**Практические примеры**

- [Изменить размер блока в собственном пуле](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#scenario-more_systems_tlsf_resize)

### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Внешняя память для управляющей структуры TLSF: не менее tlsf_size() байтов с выравниванием tlsf_align_size(). Tlsf_create инициализирует структуру на месте; рабочие пулы добавляют отдельно. |
| `tlsf` | Созданный менеджер TLSF. Check возвращает 0 при целостном состоянии. Destroy в поставляемой реализации не освобождает внешнюю память; её владелец завершает использование пулов и освобождает их сам. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5948)

  Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

  **Форма вызова [`tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5948):**

  ```lm2
  os\memory\tlsf\tlsf_check(input_tlsf)
  ```

  <a id="worked-capi_6cd6e0531a558856"></a>
  **Пример на LMX · `tlsf_check`**

  Сверим ответ `tlsf_check` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := os\memory\tlsf\tlsf_check(tlsf), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tlsf.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-844)

  Источник: [tlsf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5942) · [tlsf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-83) · [Адаптер LMX: os.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5942)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_6cd6e0531a558856).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5915)

  Создать/уничтожить пул memory.

  **Форма вызова [`tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5915):**

  ```lm2
  os\memory\tlsf\tlsf_create(input_mem)
  ```

  **Реализация C:** [tlsf.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1076)

  Источник: [tlsf.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-52) · [Адаптер LMX: os.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5909) · [tlsf.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-53) · [Адаптер LMX: os.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5909)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1ee0a5cb384c014b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5965)

  **Форма вызова [`tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5965):**

  ```lm2
  os\memory\tlsf\tlsf_destroy(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1104)

  Источник: [tlsf.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-55) · [Адаптер LMX: os.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5961)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_7f5bb61fc008155c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Репозиторий: tlsf](https://github.com/mattconte/tlsf)

[Все группы операторов](../operators.ru.md)
