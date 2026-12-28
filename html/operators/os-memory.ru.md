# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `os.memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4516) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4628) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5511) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L3144) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4295) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5305) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os.memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5450)

  Получите количество невыполненных (неосвобожденных) выделений.

  **Результат:** количество выделений или -1, если подсчет выделений отключен.

  **Форма вызова [`SDL_GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5450):**

  ```lm2
  os.memory\sdl\GetNumAllocations()
  ```

  <a id="worked-capi_900cb5182f3b5292"></a>
  **Пример на LMX · `SDL_GetNumAllocations`**

  Сравним результат `GetNumAllocations` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := os.memory\sdl\GetNumAllocations(), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_malloc.c:6442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6442)

  Источник: [SDL_stdinc.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1625) · [LMX adapter: os.lm2:5443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5443) · [SDL_stdinc.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1635) · [LMX adapter: os.lm2:5443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5443)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_900cb5182f3b5292).

  <a id="reading-method-capi_900cb5182f3b5292"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4025)

  Удалить mmap'ed.

  **Форма вызова [`apr_mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4025):**

  ```lm2
  os.memory\apr\mmap_delete(input_mm)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-167) · [win32/mmap.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-156)

  Источник: [apr_mmap.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-148) · [LMX adapter: os.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4019) · [apr_mmap.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-152) · [LMX adapter: os.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e551359168b3cee5).

  <a id="reading-method-capi_e551359168b3cee5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4113)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу.

  **Форма вызова [`apr_shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4113):**

  ```lm2
  os.memory\apr\shm_delete(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-103) · [os2/shm.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-80) · [unix/shm.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-492) · [win32/shm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-264)

  Источник: [apr_shm.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-139) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104) · [apr_shm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-152) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_435f3c6374cb57ba).

  <a id="reading-method-capi_435f3c6374cb57ba"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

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

- [`os.memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5479)

  Выделение memory в соответствии с определенным alignment.

  **Результат:** pointer на выровненную memory или NULL, если выделение не удалось.

  **Форма вызова [`SDL_aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5479):**

  ```lm2
  os.memory\sdl\aligned_alloc(input_alignment input_size)
  ```

  <a id="worked-capi_e7412534ed4ce2e3"></a>
  **Пример на LMX · `SDL_aligned_alloc`**

  Сохраним адрес, возвращённый `aligned_alloc`, и проверим его перед обращением к данным.

  ```lm2
  address :@os.memory\sdl\SDL_MALLOC_void os.memory\sdl\aligned_alloc(alignment size)
  hasAddress :int (address != 0)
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

  Источник: [SDL_stdinc.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1583) · [LMX adapter: os.lm2:5471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5471) · [SDL_stdinc.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1605) · [LMX adapter: os.lm2:5471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7412534ed4ce2e3).

  <a id="reading-method-capi_e7412534ed4ce2e3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5460)

  Свободная memory, выделенная SDL_aligned_alloc().

  **Форма вызова [`SDL_aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5460):**

  ```lm2
  os.memory\sdl\aligned_free(input_mem)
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

  Источник: [SDL_stdinc.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1607) · [LMX adapter: os.lm2:5455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5455) · [SDL_stdinc.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1623) · [LMX adapter: os.lm2:5455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1fa6e8c39feaf99).

  <a id="reading-method-capi_f1fa6e8c39feaf99"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3443)

  Получите истинный размер, который будет выделен для данного размера (включая заголовок и alignment).

  **Результат:** Выровненный размер (или ноль при переполнении apr_size_t)

  **Форма вызова [`apr_allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3443):**

  ```lm2
  os.memory\apr\allocator_align(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-281)

  Источник: [apr_allocator.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-107) · [LMX adapter: os.lm2:3434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3434) · [apr_allocator.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-114) · [LMX adapter: os.lm2:3434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3434)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_82781adb4160f8d7).

  <a id="reading-method-capi_82781adb4160f8d7"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4752)

  Это достойное alignment по умолчанию?

  **Форма вызова [`gb_alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4752):**

  ```lm2
  os.memory\gb\alloc_align(input_a input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4031) · [LMX adapter: os.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4743)

  Источник: [gb.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1108) · [LMX adapter: os.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4743) · [gb.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1117) · [LMX adapter: os.lm2:4743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4743)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_84885a0d3159e4fc).

  <a id="reading-method-capi_84885a0d3159e4fc"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4726)

  **Форма вызова [`gb_alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4726):**

  ```lm2
  os.memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4041) · [LMX adapter: os.lm2:4716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4716)

  Источник: [gb.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1126) · [LMX adapter: os.lm2:4716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4716)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8f86347cb8ce3ca7).

  <a id="reading-method-capi_8f86347cb8ce3ca7"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5032)

  **Форма вызова [`gb_pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5032):**

  ```lm2
  os.memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
  ```

  **Реализация в заголовке:** [gb.h:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5438) · [LMX adapter: os.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5022)

  Источник: [gb.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1211) · [LMX adapter: os.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5022)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a07ee3ae2b9eafa).

  <a id="reading-method-capi_1a07ee3ae2b9eafa"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5629)

  **Форма вызова [`tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5629):**

  ```lm2
  os.memory\tlsf\tlsf_alloc_overhead()
  ```

  **Реализация C:** [tlsf.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-975)

  Источник: [tlsf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-77) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_77116bb8edac684c).

  <a id="reading-method-capi_77116bb8edac684c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5646)

  * Накладные расходы structure TLSF в данном блоке memory, передаваемые на * tlsf_add_pool, равные накладным расходам свободного блока и * дозорного блока.

  **Форма вызова [`tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5646):**

  ```lm2
  os.memory\tlsf\tlsf_pool_overhead()
  ```

  **Реализация C:** [tlsf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-970)

  Источник: [tlsf.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-965) · [tlsf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-76) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_2bbccca5cf0ba6e6).

  <a id="reading-method-capi_2bbccca5cf0ba6e6"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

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

- [`os.memory\calloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93)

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

  <a id="reading-method-capi_c0457dbc035b5e93"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L5490)

  Выделить неинициализированную memory.

  **Результат:** pointer на выделенную memory или NULL, если выделить memory не удалось.

  **Форма вызова [`SDL_malloc`](../../docs/core_catalog/bindings/os.lm2#L5490):**

  ```lm2
  os.memory\sdl\malloc(input_size)
  ```

  <a id="worked-capi_6b7924152eee87ab"></a>
  **Пример на LMX · `SDL_malloc`**

  Сохраним адрес, возвращённый `malloc`, и проверим его перед обращением к данным.

  ```lm2
  address :@os.memory\sdl\SDL_MALLOC_void os.memory\sdl\malloc(size)
  hasAddress :int (address != 0)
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

  Источник: [SDL_stdinc.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1316) · [LMX adapter: os.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5483) · [SDL_stdinc.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1342) · [LMX adapter: os.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7924152eee87ab).

  <a id="reading-method-capi_6b7924152eee87ab"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\realloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15)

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

  <a id="reading-method-capi_08b6082efee87b15"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3518)

  Выделить блок memory из пула

  **Результат:** Выделенная memory

  **Форма вызова [`apr_palloc`](../../docs/core_catalog/bindings/os.lm2#L3518):**

  ```lm2
  os.memory\apr\palloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-810) · [apr_pools.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2898)

  Источник: [apr_pools.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-424) · [LMX adapter: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509) · [apr_pools.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-430) · [LMX adapter: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4da0de8c89ad291c).

  <a id="reading-method-capi_4da0de8c89ad291c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3542)

  Отладочная версия apr_palloc

  **Результат:** См.: apr_palloc.

  **Форма вызова [`apr_palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3542):**

  ```lm2
  os.memory\apr\palloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1793) · [apr_pools.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2844)

  Источник: [apr_pools.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-436) · [LMX adapter: os.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3531) · [apr_pools.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-444) · [LMX adapter: os.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e919df55963b99fa).

  <a id="reading-method-capi_e919df55963b99fa"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3526)

  Выделите блок memory из пула и установите для всей memory значение 0.

  **Результат:** Выделенная memory

  **Форма вызова [`apr_pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3526):**

  ```lm2
  os.memory\apr\pcalloc(input_p input_size)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-904) · [apr_pools.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2906)

  Источник: [apr_pools.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-456) · [LMX adapter: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509) · [apr_pools.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-463) · [LMX adapter: os.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef2fd7c12939a8ae).

  <a id="reading-method-capi_ef2fd7c12939a8ae"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3551)

  Отладочная версия apr_pcalloc

  **Результат:** См.: apr_pcalloc.

  **Форма вызова [`apr_pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3551):**

  ```lm2
  os.memory\apr\pcalloc_debug(input_p input_size input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1809) · [apr_pools.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2850)

  Источник: [apr_pools.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-468) · [LMX adapter: os.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3531) · [apr_pools.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-476) · [LMX adapter: os.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_721b6d3df265bbf9).

  <a id="reading-method-capi_721b6d3df265bbf9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4404)

  Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

  **Форма вызова [`apr_rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4404):**

  ```lm2
  os.memory\apr_util\rmm_calloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-330)

  Источник: [apr_rmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-97) · [LMX adapter: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396) · [apr_rmm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-102) · [LMX adapter: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_550e422b805d0719).

  <a id="reading-method-capi_550e422b805d0719"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4411)

  Выделить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4411):**

  ```lm2
  os.memory\apr_util\rmm_malloc(input_rmm input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-307)

  Источник: [apr_rmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-82) · [LMX adapter: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396) · [apr_rmm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-87) · [LMX adapter: os.lm2:4396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_79be1dcd7b38e37c).

  <a id="reading-method-capi_79be1dcd7b38e37c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4439)

  Перераспределить memory из блока перемещаемой memory.

  **Форма вызова [`apr_rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4439):**

  ```lm2
  os.memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
  ```

  **Реализация C:** [apr_rmm.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-354)

  Источник: [apr_rmm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-89) · [LMX adapter: os.lm2:4429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4429) · [apr_rmm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-95) · [LMX adapter: os.lm2:4429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d0a88c3024ebeec0).

  <a id="reading-method-capi_d0a88c3024ebeec0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L4738)

  **Форма вызова [`gb_alloc`](../../docs/core_catalog/bindings/os.lm2#L4738):**

  ```lm2
  os.memory\gb\alloc(input_a input_size)
  ```

  **Реализация в заголовке:** [gb.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4032) · [LMX adapter: os.lm2:4731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4731)

  Источник: [gb.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1118) · [LMX adapter: os.lm2:4731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4731)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_640823b8a8b3840e).

  <a id="reading-method-capi_640823b8a8b3840e"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4711)

  Для gb_resize необходимо ли использовать old_size или только new_size?

  **Форма вызова [`gb_alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4711):**

  ```lm2
  os.memory\gb\alloc_copy(input_a input_src input_size)
  ```

  **Реализация в заголовке:** [gb.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4038) · [LMX adapter: os.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4701)

  Источник: [gb.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1123) · [LMX adapter: os.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4701) · [gb.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1125) · [LMX adapter: os.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4701)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7517c7da0606cd9).

  <a id="reading-method-capi_e7517c7da0606cd9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4682)

  **Форма вызова [`gb_alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4682):**

  ```lm2
  os.memory\gb\alloc_str(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:4045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4045) · [LMX adapter: os.lm2:4675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4675)

  Источник: [gb.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1127) · [LMX adapter: os.lm2:4675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4675)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9d4908fbcd11540b).

  <a id="reading-method-capi_9d4908fbcd11540b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4696)

  **Форма вызова [`gb_alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4696):**

  ```lm2
  os.memory\gb\alloc_str_len(input_a input_str input_len)
  ```

  **Реализация в заголовке:** [gb.h:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4049) · [LMX adapter: os.lm2:4687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4687)

  Источник: [gb.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1128) · [LMX adapter: os.lm2:4687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4687)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b1f3afbd10e3cd9).

  <a id="reading-method-capi_7b1f3afbd10e3cd9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5053)

  **Форма вызова [`gb_allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5053):**

  ```lm2
  os.memory\gb\allocation_header(input_data)
  ```

  **Реализация в заголовке:** [gb.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5530) · [LMX adapter: os.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5048)

  Источник: [gb.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1225) · [LMX adapter: os.lm2:5048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5048)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_547bf89fb8748a84).

  <a id="reading-method-capi_547bf89fb8748a84"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L4921)

  **Форма вызова [`gb_allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L4921):**

  ```lm2
  os.memory\gb\allocation_header_fill(input_header input_data input_size)
  ```

  **Реализация в заголовке:** [gb.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5538) · [LMX adapter: os.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4913)

  Источник: [gb.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1226) · [LMX adapter: os.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4913)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3cf8fa56d67fb8fe).

  <a id="reading-method-capi_3cf8fa56d67fb8fe"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4611)

  **Форма вызова [`lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4611):**

  ```lm2
  os.memory\ea_libc\lmx_ea_calloc(input_count input_size)
  ```

  **Реализация C:** [calloc.c:11 (calloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=ru#line-11)

  Источник: [lmx_ea_libc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-58) · [LMX adapter: os.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4605)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_1d19b0ee2943cd26).

  <a id="reading-method-capi_1d19b0ee2943cd26"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Блок SDL для освобождения через SDL_free. |
| `rmm`, `entity` | Rmm — владелец выделения; entity здесь является смещением apr_rmm_off_t, возвращённым выделением RMM, а не адресом. |
| `a`, `ptr` | Gb_free передаёт ptr тому средству a, которое выделило блок. Gb_free_all отправляет a запрос на освобождение всех его блоков; поддержка зависит от реализации a. |
| `arena` | Gb_arena_free освобождает память арены через сохранённое backing-средство, если оно задано; внешняя память арены не получает такого владельца автоматически. |
| `fl`, `start`, `size` | Gb_free_list_init инициализирует свободный список fl на внешней памяти start длиной size байтов. |

- [`os.memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L5466)

  Освободить выделенную memory.

  **Форма вызова [`SDL_free`](../../docs/core_catalog/bindings/os.lm2#L5466):**

  ```lm2
  os.memory\sdl\free(input_mem)
  ```

  <a id="worked-capi_55a93018638c32ca"></a>
  **Пример на LMX · `SDL_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      os.memory\sdl\free(mem)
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

  Источник: [SDL_stdinc.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1409) · [LMX adapter: os.lm2:5455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5455) · [SDL_stdinc.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1427) · [LMX adapter: os.lm2:5455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a93018638c32ca).

  <a id="reading-method-capi_55a93018638c32ca"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4378)

  Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

  **Форма вызова [`apr_rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4378):**

  ```lm2
  os.memory\apr_util\rmm_free(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-386)

  Источник: [apr_rmm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-104) · [LMX adapter: os.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4370) · [apr_rmm.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-109) · [LMX adapter: os.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_36ebf50e001f6120).

  <a id="reading-method-capi_36ebf50e001f6120"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5077)

  **Форма вызова [`gb_arena_free`](../../docs/core_catalog/bindings/os.lm2#L5077):**

  ```lm2
  os.memory\gb\arena_free(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5328) · [LMX adapter: os.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5068)

  Источник: [gb.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1169) · [LMX adapter: os.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5068)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47c0340f15a3bed5).

  <a id="reading-method-capi_47c0340f15a3bed5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\free`](../../docs/core_catalog/bindings/os.lm2#L4763)

  **Форма вызова [`gb_free`](../../docs/core_catalog/bindings/os.lm2#L4763):**

  ```lm2
  os.memory\gb\free(input_a input_ptr)
  ```

  **Реализация в заголовке:** [gb.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4033) · [LMX adapter: os.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4757)

  Источник: [gb.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1119) · [LMX adapter: os.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4757)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_964286874dec6ba1).

  <a id="reading-method-capi_964286874dec6ba1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L4636)

  **Форма вызова [`gb_free_all`](../../docs/core_catalog/bindings/os.lm2#L4636):**

  ```lm2
  os.memory\gb\free_all(input_a)
  ```

  **Реализация в заголовке:** [gb.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4034) · [LMX adapter: os.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4632)

  Источник: [gb.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1120) · [LMX adapter: os.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4632)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_47cf9a5382d7c9db).

  <a id="reading-method-capi_47cf9a5382d7c9db"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5003)

  **Форма вызова [`gb_free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5003):**

  ```lm2
  os.memory\gb\free_list_init(input_fl input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5553) · [LMX adapter: os.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4995)

  Источник: [gb.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1263) · [LMX adapter: os.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4995)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ba7cb8f4fdd48743).

  <a id="reading-method-capi_ba7cb8f4fdd48743"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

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

- [`os.memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3455)

  Выделить блок памяти из allocator

  **Форма вызова [`apr_allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3455):**

  ```lm2
  os.memory\apr\allocator_alloc(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-497)

  Источник: [apr_allocator.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-86) · [LMX adapter: os.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3447) · [apr_allocator.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-92) · [LMX adapter: os.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3447)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_318d11e9d0f69b86).

  <a id="reading-method-capi_318d11e9d0f69b86"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4160)

  Создать новый allocator

  **Форма вызова [`apr_allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4160):**

  ```lm2
  os.memory\apr\allocator_create(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-181)

  Источник: [apr_allocator.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-69) · [LMX adapter: os.lm2:4154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4154) · [apr_allocator.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-74) · [LMX adapter: os.lm2:4154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_875643dd310abb71).

  <a id="reading-method-capi_875643dd310abb71"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4014)

  Уничтожение allocator. Любые мемноды, не возвращенные allocator до уничтожения, будут _not_ как free()d.

  **Форма вызова [`apr_allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4014):**

  ```lm2
  os.memory\apr\allocator_destroy(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-198)

  Источник: [apr_allocator.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-77) · [LMX adapter: os.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4009) · [apr_allocator.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-83) · [LMX adapter: os.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4009)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f3aaa74a489016b3).

  <a id="reading-method-capi_f3aaa74a489016b3"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3479)

  Освободите список блоков памяти, вернув их allocator. Список обычно завершается мемнодом со следующим field, установленным в NULL.

  **Форма вызова [`apr_allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3479):**

  ```lm2
  os.memory\apr\allocator_free(input_allocator input_memnode)
  ```

  **Реализация C:** [apr_pools.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-503)

  Источник: [apr_allocator.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-96) · [LMX adapter: os.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3471) · [apr_allocator.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-103) · [LMX adapter: os.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_270d86c1591665e0).

  <a id="reading-method-capi_270d86c1591665e0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3466)

  Установите текущий порог, при котором allocator должен начать возвращать блоки в систему.

  **Форма вызова [`apr_allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3466):**

  ```lm2
  os.memory\apr\allocator_max_free_set(input_allocator input_size)
  ```

  **Реализация C:** [apr_pools.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-244)

  Источник: [apr_allocator.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-141) · [LMX adapter: os.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3459) · [apr_allocator.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-147) · [LMX adapter: os.lm2:3459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_833d8e9dc148ec00).

  <a id="reading-method-capi_833d8e9dc148ec00"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4005)

  Получить mutex, установленный в данный момент для allocator.

  **Форма вызова [`apr_allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4005):**

  ```lm2
  os.memory\apr\allocator_mutex_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-226)

  Источник: [apr_allocator.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-163) · [LMX adapter: os.lm2:3999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3999) · [apr_allocator.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-167) · [LMX adapter: os.lm2:3999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3999)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e44fc3456354c4f3).

  <a id="reading-method-capi_e44fc3456354c4f3"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3504)

  Установите mutex для использования allocator

  **Форма вызова [`apr_allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3504):**

  ```lm2
  os.memory\apr\allocator_mutex_set(input_allocator input_mutex)
  ```

  **Реализация C:** [apr_pools.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-220)

  Источник: [apr_allocator.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-154) · [LMX adapter: os.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3497) · [apr_allocator.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-159) · [LMX adapter: os.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0b8c6b15c455b603).

  <a id="reading-method-capi_0b8c6b15c455b603"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`os.memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L3995)

  Получить текущего владельца allocator

  **Форма вызова [`apr_allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L3995):**

  ```lm2
  os.memory\apr\allocator_owner_get(input_allocator)
  ```

  **Реализация C:** [apr_pools.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-239)

  Источник: [apr_allocator.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-134) · [LMX adapter: os.lm2:3989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3989) · [apr_allocator.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-138) · [LMX adapter: os.lm2:3989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8a0710ee47396f9b).

  <a id="reading-method-capi_8a0710ee47396f9b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3492)

  XXX: посмотрим, сможем ли мы придумать что-нибудь получше. В настоящее время вы можете сделать пул владельцем, но если пул не использует allocator, он никогда не будет уничтожен.

  **Форма вызова [`apr_allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3492):**

  ```lm2
  os.memory\apr\allocator_owner_set(input_allocator input_pool)
  ```

  **Реализация C:** [apr_pools.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-233)

  Источник: [apr_allocator.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-125) · [LMX adapter: os.lm2:3484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3484) · [apr_allocator.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=ru#line-130) · [LMX adapter: os.lm2:3484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_74411d37e3b45a0f).

  <a id="reading-method-capi_74411d37e3b45a0f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4089)

  Получите function прерывания, связанную с указанным пулом.

  **Результат:** function прерывания для данного пула.

  **Форма вызова [`apr_pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4089):**

  ```lm2
  os.memory\apr\pool_abort_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2372)

  Источник: [apr_pools.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-502) · [LMX adapter: os.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4082) · [apr_pools.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-507) · [LMX adapter: os.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b070189d90fa1695).

  <a id="reading-method-capi_b070189d90fa1695"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3380)

  Установите function, которая будет вызываться при возникновении ошибки выделения. Если программа хочет, чтобы APR завершил работу при ошибке memory allocation, то можно вызвать эту function, чтобы установить используемый callback (для выполнения очистки и последующего выхода). Если эта function не вызывается, то APR вернет ошибку и ожидает, что вызывающая программа обработает ее соответствующим образом.

  **Форма вызова [`apr_pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3380):**

  ```lm2
  os.memory\apr\pool_abort_set(input_abortfunc input_pool)
  ```

  **Реализация C:** [apr_pools.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2366)

  Источник: [apr_pools.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-490) · [LMX adapter: os.lm2:3370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3370) · [apr_pools.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-498) · [LMX adapter: os.lm2:3370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_db2ca0eee6fd6981).

  <a id="reading-method-capi_db2ca0eee6fd6981"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4099)

  Найдите allocator пула

  **Форма вызова [`apr_pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4099):**

  ```lm2
  os.memory\apr\pool_allocator_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2389)

  Источник: [apr_pools.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-350) · [LMX adapter: os.lm2:4093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4093) · [apr_pools.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-354) · [LMX adapter: os.lm2:4093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4093)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_639abca20c8ad815).

  <a id="reading-method-capi_639abca20c8ad815"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3603)

  Замените дочернюю function очистки ранее зарегистрированной очистки.

  **Форма вызова [`apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3603):**

  ```lm2
  os.memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В последней зарегистрированной очистке с `p`, имеющей те же значения данных и `plain_cleanup`, зарегистрированная дочерняя function очистки будет заменена на `child_cleanup.`.

  </details>

  **Реализация C:** [apr_pools.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2629)

  Источник: [apr_pools.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-667) · [LMX adapter: os.lm2:3592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3592) · [apr_pools.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-679) · [LMX adapter: os.lm2:3592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_580a134934c66df9).

  <a id="reading-method-capi_580a134934c66df9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3966)

  Запустите все зарегистрированные дочерние процессы очистки для подготовки к вызову exec() в разветвленном дочернем элементе - закройте файлы и т. д., но *не* очищайте buffer ввода-вывода, *не* ждите подпроцессов и *не* освобождайте memory.

  **Форма вызова [`apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3966):**

  ```lm2
  os.memory\apr\pool_cleanup_for_exec()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2692) · [apr_pools.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2699)

  Источник: [apr_pools.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-709) · [LMX adapter: os.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3960) · [apr_pools.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-715) · [LMX adapter: os.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c24379bca1948eb0).

  <a id="reading-method-capi_c24379bca1948eb0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3617)

  Удалите ранее зарегистрированную function очистки.

  **Форма вызова [`apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3617):**

  ```lm2
  os.memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка с `p`, имеющая те же значения данных и `cleanup`, будет удалена.

  По какой-то странной причине этой function обрабатывается только plain_cleanup.

  </details>

  **Реализация C:** [apr_pools.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2566)

  Источник: [apr_pools.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-651) · [LMX adapter: os.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3608) · [apr_pools.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-663) · [LMX adapter: os.lm2:3608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4116059f17dec9ea).

  <a id="reading-method-capi_4116059f17dec9ea"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L3984)

  Пустая function очистки.

  **Форма вызова [`apr_pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L3984):**

  ```lm2
  os.memory\apr\pool_cleanup_null(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передается в apr_pool_cleanup_register(), когда очистка не требуется.

  </details>

  **Реализация C:** [apr_pools.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2716)

  Источник: [apr_pools.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-700) · [LMX adapter: os.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3978) · [apr_pools.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-707) · [LMX adapter: os.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_386e1f35338c8740).

  <a id="reading-method-capi_386e1f35338c8740"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3634)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3634):**

  ```lm2
  os.memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  **Реализация C:** [apr_pools.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2504)

  Источник: [apr_pools.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-619) · [LMX adapter: os.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3622) · [apr_pools.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-628) · [LMX adapter: os.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f79ced5aab73f05).

  <a id="reading-method-capi_2f79ced5aab73f05"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3688)

  Немедленно запустите указанную function очистки и отмените ее регистрацию.

  **Форма вызова [`apr_pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3688):**

  ```lm2
  os.memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последняя зарегистрированная очистка `p`, имеющая те же значения данных и `cleanup`, будет удалена, а `cleanup` будет вызван с `data` в качестве argument.

  </details>

  **Реализация C:** [apr_pools.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2653)

  Источник: [apr_pools.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-685) · [LMX adapter: os.lm2:3678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3678) · [apr_pools.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-696) · [LMX adapter: os.lm2:3678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0a859421a8778e76).

  <a id="reading-method-capi_0a859421a8778e76"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4060)

  Очистите всю memory в пуле и запустите все очистки. Это также уничтожает все подпулы. На самом деле это не освобождает memory, а просто позволяет пулу повторно использовать эту memory для следующего выделения.

  **Форма вызова [`apr_pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4060):**

  ```lm2
  os.memory\apr\pool_clear(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_pool_destroy()

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-920) · [apr_pools.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2914)

  Источник: [apr_pools.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-357) · [LMX adapter: os.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4054) · [apr_pools.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-365) · [LMX adapter: os.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_145dfedb678bf212).

  <a id="reading-method-capi_145dfedb678bf212"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3566)

  Отладочная версия apr_pool_clear. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_clear в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_clear в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_clear напрямую.

  **Форма вызова [`apr_pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3566):**

  ```lm2
  os.memory\apr\pool_clear_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1893) · [apr_pools.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2856)

  Источник: [apr_pools.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-367) · [LMX adapter: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556) · [apr_pools.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-380) · [LMX adapter: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3dd53daabcb4e6d).

  <a id="reading-method-capi_e3dd53daabcb4e6d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L3827)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create`](../../docs/core_catalog/bindings/os.lm2#L3827):**

  ```lm2
  os.memory\apr\pool_create(input_newpool input_parent)
  ```

  Источник: [apr_pools.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-301) · [LMX adapter: os.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3816) · [apr_pools.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-314) · [LMX adapter: os.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4e896e8777faf2b5).

  <a id="reading-method-capi_4e896e8777faf2b5"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4171)

  Создайте новый неуправляемый пул.

  **Форма вызова [`apr_pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4171):**

  ```lm2
  os.memory\apr\pool_create_core(input_newpool)
  ```

  Источник: [apr_pools.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-327) · [LMX adapter: os.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4165) · [apr_pools.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-332) · [LMX adapter: os.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_033469b03fb18737).

  <a id="reading-method-capi_033469b03fb18737"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3771)

  Создайте новый пул.

  **Форма вызова [`apr_pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3771):**

  ```lm2
  os.memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1131) · [apr_pools.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2948)

  Источник: [apr_pools.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-202) · [LMX adapter: os.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3760) · [apr_pools.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-206) · [LMX adapter: os.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fd68067c798b54f6).

  <a id="reading-method-capi_fd68067c798b54f6"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3799)

  Отладочная версия apr_pool_create_core_ex.

  **Форма вызова [`apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3799):**

  ```lm2
  os.memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: @see apr_pool_create_unmanaged_ex_debug.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2086) · [apr_pools.c:2877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2877)

  Источник: [apr_pools.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-260) · [LMX adapter: os.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3787) · [apr_pools.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-264) · [LMX adapter: os.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d9fcf5692234bffe).

  <a id="reading-method-capi_d9fcf5692234bffe"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3870)

  Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

  **Форма вызова [`apr_pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3870):**

  ```lm2
  os.memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1039) · [apr_pools.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2933)

  Источник: [apr_pools.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-181) · [LMX adapter: os.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3854) · [apr_pools.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-196) · [LMX adapter: os.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c29962c25cfc890).

  <a id="reading-method-capi_4c29962c25cfc890"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3849)

  Отладочная версия apr_pool_create_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3849):**

  ```lm2
  os.memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1994) · [apr_pools.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2868)

  Источник: [apr_pools.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-231) · [LMX adapter: os.lm2:3832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3832) · [apr_pools.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-247) · [LMX adapter: os.lm2:3832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3832)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4c521c3410a9d05).

  <a id="reading-method-capi_f4c521c3410a9d05"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4176)

  **Форма вызова [`apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4176):**

  ```lm2
  os.memory\apr\pool_create_unmanaged(input_newpool)
  ```

  Источник: [apr_pools.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-333) · [LMX adapter: os.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a2345c5ec91a6c1f).

  <a id="reading-method-capi_a2345c5ec91a6c1f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3782)

  Создайте новый неуправляемый пул. Неуправляемый пул — это специальный пул без родительского элемента; он не будет уничтожен при apr_terminate. Его необходимо явно уничтожить, вызвав apr_pool_destroy, чтобы предотвратить утечку memory. Использование этой function не рекомендуется, подумайте дважды, действительно ли она вам нужна.

  **Форма вызова [`apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3782):**

  ```lm2
  os.memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: любые дочерние очистки, зарегистрированные в новом пуле или в его подпулах, не будут выполняться во время вызова apr_proc_create(), поэтому ресурсы, созданные в иерархии пула "unmanaged", будут передаваться дочерним процессам.

  </details>

  **Реализация C — варианты исходников:** [apr_pools.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1138) · [apr_pools.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2961)

  Источник: [apr_pools.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-210) · [LMX adapter: os.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3760) · [apr_pools.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-226) · [LMX adapter: os.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6b48a0a89d83f65c).

  <a id="reading-method-capi_6b48a0a89d83f65c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3811)

  Отладочная версия apr_pool_create_unmanaged_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_unmanaged_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_core_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_core_ex_debug напрямую.

  **Форма вызова [`apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3811):**

  ```lm2
  os.memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2095) · [apr_pools.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2885)

  Источник: [apr_pools.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-269) · [LMX adapter: os.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3787) · [apr_pools.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-284) · [LMX adapter: os.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3787)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef36af741f11d7eb).

  <a id="reading-method-capi_ef36af741f11d7eb"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4067)

  Уничтожьте бассейн. Это действие аналогично apr_pool_clear(), а затем освобождает всю memory. Это действительно освободит memory

  **Форма вызова [`apr_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4067):**

  ```lm2
  os.memory\apr\pool_destroy(input_p)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-972) · [apr_pools.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2922)

  Источник: [apr_pools.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-389) · [LMX adapter: os.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4054) · [apr_pools.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-395) · [LMX adapter: os.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_228191a45a91b2fd).

  <a id="reading-method-capi_228191a45a91b2fd"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3576)

  Отладочная версия apr_pool_destroy. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_destroy в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_destroy в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_debug напрямую.

  **Форма вызова [`apr_pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3576):**

  ```lm2
  os.memory\apr\pool_destroy_debug(input_p input_file_line)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1955) · [apr_pools.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2862)

  Источник: [apr_pools.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-397) · [LMX adapter: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556) · [apr_pools.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-410) · [LMX adapter: os.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3556)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcd8bf9a73c6c582).

  <a id="reading-method-capi_bcd8bf9a73c6c582"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L3365)

  Найдите пул из чего-то выделенного в нем.

  **Результат:** Пул, в котором он размещен

  **Форма вызова [`apr_pool_find`](../../docs/core_catalog/bindings/os.lm2#L3365):**

  ```lm2
  os.memory\apr\pool_find(input_mem)
  ```

  **Реализация C:** [apr_pools.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2277)

  Источник: [apr_pools.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-770) · [LMX adapter: os.lm2:3358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3358) · [apr_pools.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-775) · [LMX adapter: os.lm2:3358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_66fe0561c79c44b1).

  <a id="reading-method-capi_66fe0561c79c44b1"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3957)

  Настройте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_initialize.

  **Форма вызова [`apr_pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3957):**

  ```lm2
  os.memory\apr\pool_initialize()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-648) · [apr_pools.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1652)

  Источник: [apr_pools.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-158) · [LMX adapter: os.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3950) · [apr_pools.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-164) · [LMX adapter: os.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3950)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c90d9119c769e4a8).

  <a id="reading-method-capi_c90d9119c769e4a8"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4040)

  Определите, является ли пул a предком пула b. при компиляции с APR_POOL_DEBUG эта function также вернет true, если A является пулом, для которого вызывающая сторона (с использованием apr_pool_join) гарантировала, что lifetime будет не меньше, чем у некоторого предка пула B.

  **Результат:** Истинно, если a является предком b, NULL считается предком всех пулов.

  **Форма вызова [`apr_pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4040):**

  ```lm2
  os.memory\apr\pool_is_ancestor(input_a input_b)
  ```

  **Реализация C:** [apr_pools.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2397)

  Источник: [apr_pools.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-518) · [LMX adapter: os.lm2:4030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4030) · [apr_pools.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-529) · [LMX adapter: os.lm2:4030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dff6f432232e09d).

  <a id="reading-method-capi_3dff6f432232e09d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4050)

  Гарантируйте, что подпул имеет то же lifetime, что и родительский.

  **Форма вызова [`apr_pool_join`](../../docs/core_catalog/bindings/os.lm2#L4050):**

  ```lm2
  os.memory\apr\pool_join(input_p input_sub)
  ```

  **Реализация C:** [apr_pools.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2244)

  Источник: [apr_pools.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-762) · [LMX adapter: os.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4044) · [apr_pools.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-767) · [LMX adapter: os.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a48199a06c350de9).

  <a id="reading-method-capi_a48199a06c350de9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3673)

  Заблокировать пул

  **Форма вызова [`apr_pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3673):**

  ```lm2
  os.memory\apr\pool_lock(input_pool input_flag)
  ```

  **Реализация C:** [apr_pools.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2321)

  Источник: [apr_pools.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-786) · [LMX adapter: os.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3666) · [apr_pools.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-791) · [LMX adapter: os.lm2:3666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cd866911a67e0599).

  <a id="reading-method-capi_cd866911a67e0599"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3662)

  Сообщить о количестве byte, находящихся в настоящее время в пуле

  **Результат:** Количество byte

  **Форма вызова [`apr_pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3662):**

  ```lm2
  os.memory\apr\pool_num_bytes(input_p input_recurse)
  ```

  <a id="worked-capi_75531af439b99605"></a>
  **Пример на LMX · `apr_pool_num_bytes`**

  Соберём входные данные для `pool_num_bytes` в одном описании метода.

  ```lm2
  ReadPoolNumBytes:
      p :@os.memory\apr\apr_pool_t
      recurse :int
      return: os.memory\apr\apr_size_t
      run:
          return: os.memory\apr\pool_num_bytes(p recurse)
  ```

  При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_pools.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2306)

  Источник: [apr_pools.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-777) · [LMX adapter: os.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3653) · [apr_pools.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-783) · [LMX adapter: os.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75531af439b99605).

  <a id="reading-method-capi_75531af439b99605"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4078)

  Получить родительский пул указанного пула.

  **Результат:** Родитель данного пула.

  **Форма вызова [`apr_pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4078):**

  ```lm2
  os.memory\apr\pool_parent_get(input_pool)
  ```

  **Реализация C:** [apr_pools.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2377)

  Источник: [apr_pools.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-510) · [LMX adapter: os.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4071) · [apr_pools.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-515) · [LMX adapter: os.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ef48c53a5b202c0).

  <a id="reading-method-capi_3ef48c53a5b202c0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3648)

  Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

  **Форма вызова [`apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3648):**

  ```lm2
  os.memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от apr_pool_cleanup_register, который регистрирует очистку, вызываемую после уничтожения всех подпулов, эта function регистрирует function, которая будет вызываться перед уничтожением любого из подпулов.

  </details>

  **Реализация C:** [apr_pools.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2536)

  Источник: [apr_pools.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-634) · [LMX adapter: os.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3639) · [apr_pools.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-646) · [LMX adapter: os.lm2:3639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d982e928f1b828e1).

  <a id="reading-method-capi_d982e928f1b828e1"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3587)

  Пометить пул (дать ему имя)

  **Форма вызова [`apr_pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3587):**

  ```lm2
  os.memory\apr\pool_tag(input_pool input_tag)
  ```

  **Реализация C:** [apr_pools.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2420)

  Источник: [apr_pools.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-531) · [LMX adapter: os.lm2:3580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3580) · [apr_pools.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-536) · [LMX adapter: os.lm2:3580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3580)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9696868f98f7de64).

  <a id="reading-method-capi_9696868f98f7de64"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3973)

  Уничтожьте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_terminate.

  **Форма вызова [`apr_pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3973):**

  ```lm2
  os.memory\apr\pool_terminate()
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-711) · [apr_pools.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1733)

  Источник: [apr_pools.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-166) · [LMX adapter: os.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3960) · [apr_pools.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-172) · [LMX adapter: os.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3960)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8b357993637937f).

  <a id="reading-method-capi_b8b357993637937f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3703)

  Верните данные, связанные с текущим пулом.

  **Форма вызова [`apr_pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3703):**

  ```lm2
  os.memory\apr\pool_userdata_get(input_data input_key input_pool)
  ```

  **Реализация C:** [apr_pools.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2475)

  Источник: [apr_pools.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-594) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693) · [apr_pools.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-600) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d94cf1f5aa14f77b).

  <a id="reading-method-capi_d94cf1f5aa14f77b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3412)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3412):**

  ```lm2
  os.memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: данные, которые будут прикреплены к пулу, должны иметь срок жизни, по крайней мере, до тех пор, пока пул, к которому они прикреплены.

  Пользователи APR должны проявлять осторожность при выборе EXTREME при выборе ключа для своих данных.  Можно случайно перезаписать данные, выбрав ключ, который использует другая часть программы.
  Поэтому рекомендуется принять меры для обеспечения постоянного использования уникальных ключей для всех object пользовательских данных в определенном пуле (один и тот же ключ в двух разных пулах или в пуле и одном из его подпулов допускается).  Тщательное добавление префиксов в namespace к именам ключей — типичный способ обеспечить эту уникальность.

  </details>

  **Реализация C:** [apr_pools.c:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2430)

  Источник: [apr_pools.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-544) · [LMX adapter: os.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3400) · [apr_pools.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-563) · [LMX adapter: os.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_37424d303ceb7aa2).

  <a id="reading-method-capi_37424d303ceb7aa2"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3429)

  Установите данные, связанные с текущим пулом

  **Форма вызова [`apr_pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3429):**

  ```lm2
  os.memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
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

  Источник: [apr_pools.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-569) · [LMX adapter: os.lm2:3417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3417) · [apr_pools.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=ru#line-588) · [LMX adapter: os.lm2:3417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e2d1f7c8137ac563).

  <a id="reading-method-capi_e2d1f7c8137ac563"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5064)

  type распределения: alloc, free_all, изменение размера.

  **Форма вызова [`gb_arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5064):**

  ```lm2
  os.memory\gb\arena_allocator(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5361) · [LMX adapter: os.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5058)

  Источник: [gb.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1176) · [LMX adapter: os.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5058) · [gb.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1177) · [LMX adapter: os.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5058)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9cdd0166cb081bb6).

  <a id="reading-method-capi_9cdd0166cb081bb6"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4836)

  **Форма вызова [`gb_arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4836):**

  ```lm2
  os.memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1178) · [LMX adapter: os.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_75d91ff128c093e5).

  <a id="reading-method-capi_75d91ff128c093e5"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4934)

  **Форма вызова [`gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4934):**

  ```lm2
  os.memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5317) · [LMX adapter: os.lm2:4926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4926)

  Источник: [gb.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1167) · [LMX adapter: os.lm2:4926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4926)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61a4f0cf7bb3aeeb).

  <a id="reading-method-capi_61a4f0cf7bb3aeeb"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5088)

  type распределения: выделить, бесплатно, free_all, изменить размер.

  **Форма вызова [`gb_free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5088):**

  ```lm2
  os.memory\gb\free_list_allocator(input_fl)
  ```

  **Реализация в заголовке:** [gb.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5571) · [LMX adapter: os.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5082)

  Источник: [gb.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1266) · [LMX adapter: os.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5082) · [gb.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1267) · [LMX adapter: os.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5082)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_aef628cdfdcea739).

  <a id="reading-method-capi_aef628cdfdcea739"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4847)

  **Форма вызова [`gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4847):**

  ```lm2
  os.memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1268) · [LMX adapter: os.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ec3ad3398e47f62e).

  <a id="reading-method-capi_ec3ad3398e47f62e"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4990)

  **Форма вызова [`gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4990):**

  ```lm2
  os.memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
  ```

  **Реализация в заголовке:** [gb.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5564) · [LMX adapter: os.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4982)

  Источник: [gb.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1264) · [LMX adapter: os.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4982)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_31e1d7e0b369b0af).

  <a id="reading-method-capi_31e1d7e0b369b0af"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5043)

  Возможно, вы используете специальную систему распределения heap, которая не зависит от malloc/free. Базируйте ее на TCMalloc или чем-то еще? Или что-то совершенно индивидуальное?

  **Форма вызова [`gb_heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5043):**

  ```lm2
  os.memory\gb\heap_allocator()
  ```

  **Реализация в заголовке:** [gb.h:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4878) · [LMX adapter: os.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5036)

  Источник: [gb.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1142) · [LMX adapter: os.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5036) · [gb.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1144) · [LMX adapter: os.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5036)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_37586b9166e0c1d4).

  <a id="reading-method-capi_37586b9166e0c1d4"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4858)

  **Форма вызова [`gb_heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4858):**

  ```lm2
  os.memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1145) · [LMX adapter: os.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a0db980c7b2d80e6).

  <a id="reading-method-capi_a0db980c7b2d80e6"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5099)

  type распределения: распределять, бесплатно

  **Форма вызова [`gb_pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5099):**

  ```lm2
  os.memory\gb\pool_allocator(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5476) · [LMX adapter: os.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5093)

  Источник: [gb.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1214) · [LMX adapter: os.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5093) · [gb.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1215) · [LMX adapter: os.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5093)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2e7399b32ed5df54).

  <a id="reading-method-capi_2e7399b32ed5df54"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4869)

  **Форма вызова [`gb_pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4869):**

  ```lm2
  os.memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Источник: [gb.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1216) · [LMX adapter: os.lm2:4820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d4c14a922abdba5b).

  <a id="reading-method-capi_d4c14a922abdba5b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5107)

  **Форма вызова [`gb_pool_free`](../../docs/core_catalog/bindings/os.lm2#L5107):**

  ```lm2
  os.memory\gb\pool_free(input_pool)
  ```

  **Реализация в заголовке:** [gb.h:5469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5469) · [LMX adapter: os.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5103)

  Источник: [gb.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1212) · [LMX adapter: os.lm2:5103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5103)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f411834760b53829).

  <a id="reading-method-capi_f411834760b53829"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5017)

  **Форма вызова [`gb_pool_init`](../../docs/core_catalog/bindings/os.lm2#L5017):**

  ```lm2
  os.memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
  ```

  **Реализация в заголовке:** [gb.h:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5434) · [LMX adapter: os.lm2:5008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5008)

  Источник: [gb.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1210) · [LMX adapter: os.lm2:5008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5008)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_34a2f3cb2f451f2c).

  <a id="reading-method-capi_34a2f3cb2f451f2c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5572)

  Добавить/удалить пулы memory.

  **Форма вызова [`tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5572):**

  ```lm2
  os.memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-980)

  Источник: [tlsf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-58) · [LMX adapter: os.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5562) · [tlsf.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-59) · [LMX adapter: os.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5562)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_a4a44249e1e80267).

  <a id="reading-method-capi_a4a44249e1e80267"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5662)

  **Форма вызова [`tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5662):**

  ```lm2
  os.memory\tlsf\tlsf_check_pool(input_pool)
  ```

  **Реализация C:** [tlsf.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-932)

  Источник: [tlsf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-84) · [LMX adapter: os.lm2:5657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5657)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_dbe1c9de6b052ea6).

  <a id="reading-method-capi_dbe1c9de6b052ea6"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5535)

  **Форма вызова [`tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5535):**

  ```lm2
  os.memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
  ```

  **Реализация C:** [tlsf.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1097)

  Источник: [tlsf.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-54) · [LMX adapter: os.lm2:5528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5528)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_2240c27fdeb3c84b).

  <a id="reading-method-capi_2240c27fdeb3c84b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

  <a id="scenario-more_systems_tlsf_resize"></a>
  **Изменить размер блока в собственном пуле**

  Отдадим TLSF область из 8192 байтов и запишем сообщение в небольшой блок. Пул — область памяти, из которой распределитель выдаёт отдельные блоки.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTlsfResize:
      return: int
      run:
          storage :@ standard.malloc(8192)
          standard.assert(storage != 0)
          pool :os.memory\tlsf\tlsf_t os.memory\tlsf\tlsf_create_with_pool(storage 8192)
          standard.assert(pool != 0)
          text :@char os.memory\tlsf\tlsf_malloc(pool 16)
          standard.assert(text != 0)
          standard.memcpy(text "saved message" 14)
          larger :@char os.memory\tlsf\tlsf_realloc(pool text 128)
          standard.assert(larger != 0 && standard.strcmp(larger "saved message") = 0)
          standard.assert(os.memory\tlsf\tlsf_block_size(larger) >= 128)
          os.memory\tlsf\tlsf_free(pool larger)
          standard.assert(os.memory\tlsf\tlsf_check(pool) = 0)
          os.memory\tlsf\tlsf_destroy(pool)
          standard.free(storage)
          standard.puts("TLSF: message preserved after growth")
          return: 0
  ```

  Увеличение до 128 байтов сохраняет сообщение. После освобождения блока проверка внутренних связей пула завершается без ошибок.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.lm3&lang=ru&ref=main#line-1)

- [`os.memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5557)

  **Форма вызова [`tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5557):**

  ```lm2
  os.memory\tlsf\tlsf_free(input_tlsf input_ptr)
  ```

  **Реализация C:** [tlsf.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1180)

  Источник: [tlsf.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-66) · [LMX adapter: os.lm2:5551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5551)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_31a02f439095fba3).

  <a id="reading-method-capi_31a02f439095fba3"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5703)

  **Форма вызова [`tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5703):**

  ```lm2
  os.memory\tlsf\tlsf_get_pool(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1110)

  Источник: [tlsf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-56) · [LMX adapter: os.lm2:5698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5698)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1444dfad5bbe19a9).

  <a id="reading-method-capi_1444dfad5bbe19a9"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5602)

  malloc/memalign/realloc/free замены.

  **Форма вызова [`tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5602):**

  ```lm2
  os.memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
  ```

  **Реализация C:** [tlsf.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1115)

  Источник: [tlsf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-62) · [LMX adapter: os.lm2:5594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5594) · [tlsf.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-63) · [LMX adapter: os.lm2:5594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5594)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_461df9bc6b916efa).

  <a id="reading-method-capi_461df9bc6b916efa"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5589)

  Сведения о блоке TLSF позволяют реализовать realloc с увеличением или уменьшением уже выделенного блока по мере необходимости.

  **Форма вызова [`tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5589):**

  ```lm2
  os.memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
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

  Источник: [tlsf.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1195) · [tlsf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-65) · [LMX adapter: os.lm2:5576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5576)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_c81c88dc3c771f71).

  <a id="reading-method-capi_c81c88dc3c771f71"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5546)

  **Форма вызова [`tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5546):**

  ```lm2
  os.memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
  ```

  **Реализация C:** [tlsf.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1029)

  Источник: [tlsf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-60) · [LMX adapter: os.lm2:5540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5540)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_d7ec2c6ba1a89a6f).

  <a id="reading-method-capi_d7ec2c6ba1a89a6f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5523)

  **Форма вызова [`tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5523):**

  ```lm2
  os.memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
  ```

  **Реализация C:** [tlsf.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-904)

  Источник: [tlsf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-81) · [LMX adapter: os.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5515)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_d07765b0f992f17d).

  <a id="reading-method-capi_d07765b0f992f17d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

| Аргументы | Назначение и применение |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create записывает отображение через newmmap: file — открытый файл, offset и size — смещение и длина в байтах, flag — права отображения, cntxt — пул его описания. Dup создаёт описание new_mmap из old_mmap в пуле p. Mmap_offset возвращает через addr адрес на offset байтов от начала mm. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach записывает новое описание сегмента через m; остальные методы получают существующее m. Reqsize — байты нового сегмента, filename — имя ресурса (NULL у create запрашивает анонимный сегмент), pool — владелец описания, flags — маска APR_SHM_*. Detach отключает присоединённый сегмент, destroy уничтожает созданный, remove удаляет именованный ресурс. |
| `ptr` | Блок, ранее выделенный TLSF: block_size возвращает внутренний размер блока в байтах, который может превышать первоначально запрошенный. |

Tlsf_block_size_min/max без аргументов возвращают пределы размера внутренних блоков.

- [`os.memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3740)

  Создайте новый файл mmap из существующего файла APR.

  **Форма вызова [`apr_mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3740):**

  ```lm2
  os.memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-74) · [win32/mmap.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-68)

  Источник: [apr_mmap.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-120) · [LMX adapter: os.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3723) · [apr_mmap.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-133) · [LMX adapter: os.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3723)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bcbf43e70d2837b3).

  <a id="reading-method-capi_bcbf43e70d2837b3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3755)

  Дублируйте указанный MMAP.

  **Форма вызова [`apr_mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3755):**

  ```lm2
  os.memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
  ```

  **Реализация C — варианты исходников:** [unix/mmap.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=ru#line-153) · [win32/mmap.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=ru#line-142)

  Источник: [apr_mmap.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-138) · [LMX adapter: os.lm2:3745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3745) · [apr_mmap.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-144) · [LMX adapter: os.lm2:3745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3745)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c72ae732ffed8e59).

  <a id="reading-method-capi_c72ae732ffed8e59"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3718)

  Переместите pointer в файл, обработанный mmap, на указанное offset.

  **Форма вызова [`apr_mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3718):**

  ```lm2
  os.memory\apr\mmap_offset(input_addr input_mm input_offset)
  ```

  **Реализация C:** [common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fcommon.c&lang=ru#line-33)

  Источник: [apr_mmap.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-154) · [LMX adapter: os.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3708) · [apr_mmap.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=ru#line-160) · [LMX adapter: os.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3708)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62eede0a35b0dac0).

  <a id="reading-method-capi_62eede0a35b0dac0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3928)

  Присоединитесь к сегменту общей memory, созданному другим процессом.

  **Форма вызова [`apr_shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3928):**

  ```lm2
  os.memory\apr\shm_attach(input_m input_filename input_pool)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-113) · [os2/shm.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-85) · [unix/shm.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-532) · [win32/shm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-393)

  Источник: [apr_shm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-160) · [LMX adapter: os.lm2:3917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3917) · [apr_shm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-169) · [LMX adapter: os.lm2:3917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_748a7819af53c4c0).

  <a id="reading-method-capi_748a7819af53c4c0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3946)

  Присоединитесь к сегменту общей memory, созданному другим процессом, с обработкой, зависящей от платформы.

  **Форма вызова [`apr_shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3946):**

  ```lm2
  os.memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-155) · [os2/shm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-107) · [unix/shm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-666) · [win32/shm.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-351)

  Источник: [apr_shm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-173) · [LMX adapter: os.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3933) · [apr_shm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-183) · [LMX adapter: os.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3933)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08dba13bfc0dc8c0).

  <a id="reading-method-capi_08dba13bfc0dc8c0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4149)

  Получите базовый адрес сегмента общей memory. Примечание. Этот адрес можно использовать только в address space вызывающего абонента, поскольку этот API не гарантирует, что другие процессы подключения будут поддерживать такое же сопоставление адресов.

  **Результат:** адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4149):**

  ```lm2
  os.memory\apr\shm_baseaddr_get(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-169) · [os2/shm.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-126) · [unix/shm.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-681) · [win32/shm.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-407)

  Источник: [apr_shm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-195) · [LMX adapter: os.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4140) · [apr_shm.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-204) · [LMX adapter: os.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10a659799c0540d3).

  <a id="reading-method-capi_10a659799c0540d3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L3890)

  Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create`](../../docs/core_catalog/bindings/os.lm2#L3890):**

  ```lm2
  os.memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины.

  Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-36) · [os2/shm.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-29) · [unix/shm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-144) · [win32/shm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-243)

  Источник: [apr_shm.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-46) · [LMX adapter: os.lm2:3875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3875) · [apr_shm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-70) · [LMX adapter: os.lm2:3875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0448267e7a093da).

  <a id="reading-method-capi_b0448267e7a093da"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3912)

  Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  **Форма вызова [`apr_shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3912):**

  ```lm2
  os.memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory.

  Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины.

  Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-74) · [os2/shm.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-59) · [unix/shm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-424) · [win32/shm.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-117)

  Источник: [apr_shm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-90) · [LMX adapter: os.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3895) · [apr_shm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-115) · [LMX adapter: os.lm2:3895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3895)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0d92c691e5e3bb4d).

  <a id="reading-method-capi_0d92c691e5e3bb4d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4119)

  Уничтожить сегмент общей memory и связанную с ним memory.

  **Форма вызова [`apr_shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4119):**

  ```lm2
  os.memory\apr\shm_destroy(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-83) · [os2/shm.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-68) · [unix/shm.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-502) · [win32/shm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-251)

  Источник: [apr_shm.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-154) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104) · [apr_shm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-158) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57d7292358fa4c0a).

  <a id="reading-method-capi_57d7292358fa4c0a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`os.memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4125)

  Отсоединиться от сегмента общей memory, не уничтожая его.

  **Форма вызова [`apr_shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4125):**

  ```lm2
  os.memory\apr\shm_detach(input_m)
  ```

  **Реализация C — варианты исходников:** [beos/shm.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-163) · [os2/shm.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-115) · [unix/shm.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-674) · [win32/shm.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-400)

  Источник: [apr_shm.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-188) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104) · [apr_shm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-193) · [LMX adapter: os.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b0ef60bbcc4775e6).

  <a id="reading-method-capi_b0ef60bbcc4775e6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3395)

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его.

  **Форма вызова [`apr_shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3395):**

  ```lm2
  os.memory\apr\shm_remove(input_filename input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

  </details>

  **Реализация C — варианты исходников:** [beos/shm.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-91) · [os2/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-74) · [unix/shm.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-433) · [win32/shm.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-258)

  Источник: [apr_shm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-121) · [LMX adapter: os.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3385) · [apr_shm.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-136) · [LMX adapter: os.lm2:3385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-3385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_336c214381fd8f9c).

  <a id="reading-method-capi_336c214381fd8f9c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4136)

  Получить длину сегмента общей memory в byte.

  **Форма вызова [`apr_shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4136):**

  ```lm2
  os.memory\apr\shm_size_get(input_m)
  ```

  <a id="worked-capi_09b93b9ae4b68927"></a>
  **Пример на LMX · `apr_shm_size_get`**

  Соберём входные данные для `shm_size_get` в одном описании метода.

  ```lm2
  ReadShmSizeGet:
      const: m :@os.memory\apr\apr_shm_t
      return: os.memory\apr\apr_size_t
      run:
          return: os.memory\apr\shm_size_get(m)
  ```

  При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [beos/shm.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=ru#line-174) · [os2/shm.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=ru#line-131) · [unix/shm.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=ru#line-686) · [win32/shm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=ru#line-412)

  Источник: [apr_shm.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-206) · [LMX adapter: os.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4130) · [apr_shm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=ru#line-211) · [LMX adapter: os.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_09b93b9ae4b68927).

  <a id="reading-method-capi_09b93b9ae4b68927"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5683)

  Возвращает внутренний размер блока, а не исходный размер запроса

  **Форма вызова [`tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5683):**

  ```lm2
  os.memory\tlsf\tlsf_block_size(input_ptr)
  ```

  **Реализация C:** [tlsf.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-921)

  Источник: [tlsf.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-68) · [LMX adapter: os.lm2:5677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5677) · [tlsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-69) · [LMX adapter: os.lm2:5677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5677)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9f2e58c0cf353).

  <a id="reading-method-capi_f0d9f2e58c0cf353"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5634)

  **Форма вызова [`tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5634):**

  ```lm2
  os.memory\tlsf\tlsf_block_size_max()
  ```

  **Реализация C:** [tlsf.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-960)

  Источник: [tlsf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-75) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_f0d9dcc7295e2083).

  <a id="reading-method-capi_f0d9dcc7295e2083"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5639)

  **Форма вызова [`tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5639):**

  ```lm2
  os.memory\tlsf\tlsf_block_size_min()
  ```

  **Реализация C:** [tlsf.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-955)

  Источник: [tlsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-74) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_7cae2946c705ca8a).

  <a id="reading-method-capi_7cae2946c705ca8a"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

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

- [`os.memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5382)

  Замените function распределения memory SDL на собственный набор.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5382):**

  ```lm2
  os.memory\sdl\SetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <a id="worked-capi_d641caaf7fb113a8"></a>
  **Пример на LMX · `SDL_SetMemoryFunctions`**

  Сохраним ответ `SetMemoryFunctions` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool os.memory\sdl\SetMemoryFunctions(malloc_func calloc_func realloc_func free_func)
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

  Источник: [SDL_stdinc.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1552) · [LMX adapter: os.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5369) · [SDL_stdinc.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1578) · [LMX adapter: os.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d641caaf7fb113a8).

  <a id="reading-method-capi_d641caaf7fb113a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5398)

  Сравните два buffer memory.

  **Результат:** меньше нуля, если s1 равно "less than" s2, больше нуля, если s1 равно "greater than" s2, и ноль, если buffer совпадают точно для byte `len`.

  **Форма вызова [`SDL_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5398):**

  ```lm2
  os.memory\sdl\memcmp(input_s1 input_s2 input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-695)

  Источник: [SDL_stdinc.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2677) · [LMX adapter: os.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5387) · [SDL_stdinc.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2691) · [LMX adapter: os.lm2:5387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed7d854fd97afc58).

  <a id="reading-method-capi_ed7d854fd97afc58"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\memcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9)

  Скопируйте непересекающуюся memory.

  **Результат:** `dst`.

  **Форма вызова `SDL_memcpy`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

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

  <a id="reading-method-capi_284709e45d20b3d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\sdl\memmove`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb)

  Скопируйте диапазоны memory, которые могут перекрываться.

  **Результат:** `dst`.

  **Форма вызова `SDL_memmove`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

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

  <a id="reading-method-capi_1babe0bd421fc5cb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\sdl\memset`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da)

  Инициализировать все byte buffer memory определенным значением.

  **Результат:** `dst`.

  **Форма вызова `SDL_memset`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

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

  <a id="reading-method-capi_b0c24590daabf4da"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5439)

  Инициализируйте все битовые слова 32 buffer memory определенным значением.

  **Результат:** `dst`.

  **Форма вызова [`SDL_memset4`](../../docs/core_catalog/bindings/os.lm2#L5439):**

  ```lm2
  os.memory\sdl\memset4(input_dst input_val input_dwords)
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

  Источник: [SDL_memset.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=ru#line-82) · [SDL_stdinc.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2591) · [LMX adapter: os.lm2:5428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12d4447e44a29330).

  <a id="reading-method-capi_12d4447e44a29330"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4424)

  Вычислить offset перемещаемого выделения memory

  **Форма вызова [`apr_rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4424):**

  ```lm2
  os.memory\apr_util\rmm_offset_get(input_rmm input_entity)
  ```

  **Реализация C:** [apr_rmm.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-441)

  Источник: [apr_rmm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-119) · [LMX adapter: os.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4416) · [apr_rmm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-124) · [LMX adapter: os.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4416)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c25aa7678e28dd85).

  <a id="reading-method-capi_c25aa7678e28dd85"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L4649)

  **Форма вызова [`gb_memcompare`](../../docs/core_catalog/bindings/os.lm2#L4649):**

  ```lm2
  os.memory\gb\memcompare(input_s1 input_s2 input_size)
  ```

  **Реализация в заголовке:** [gb.h:3938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3938) · [LMX adapter: os.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4641)

  Источник: [gb.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-819) · [LMX adapter: os.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513c04371e168498).

  <a id="reading-method-capi_513c04371e168498"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L4808)

  **Форма вызова [`gb_memcopy`](../../docs/core_catalog/bindings/os.lm2#L4808):**

  ```lm2
  os.memory\gb\memcopy(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3662) · [LMX adapter: os.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4799)

  Источник: [gb.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-816) · [LMX adapter: os.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4799)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7b4269e649637d2f).

  <a id="reading-method-capi_7b4269e649637d2f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L4815)

  **Форма вызова [`gb_memmove`](../../docs/core_catalog/bindings/os.lm2#L4815):**

  ```lm2
  os.memory\gb\memmove(input_dest input_source input_size)
  ```

  **Реализация в заголовке:** [gb.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3822) · [LMX adapter: os.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4799)

  Источник: [gb.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-817) · [LMX adapter: os.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4799)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0be80850377bfa5d).

  <a id="reading-method-capi_0be80850377bfa5d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\memset`](../../docs/core_catalog/bindings/os.lm2#L4908)

  **Форма вызова [`gb_memset`](../../docs/core_catalog/bindings/os.lm2#L4908):**

  ```lm2
  os.memory\gb\memset(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3869) · [LMX adapter: os.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4899)

  Источник: [gb.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-818) · [LMX adapter: os.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4899)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e2f57d4c3a035723).

  <a id="reading-method-capi_e2f57d4c3a035723"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L4894)

  **Форма вызова [`gb_memswap`](../../docs/core_catalog/bindings/os.lm2#L4894):**

  ```lm2
  os.memory\gb\memswap(input_i input_j input_size)
  ```

  **Реализация в заголовке:** [gb.h:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3956) · [LMX adapter: os.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4887)

  Источник: [gb.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-820) · [LMX adapter: os.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4887)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b5a79f907259b0).

  <a id="reading-method-capi_e7b5a79f907259b0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4528)

  **Форма вызова [`lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4528):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
  ```

  **Реализация C:** [memcmp.c:3 (memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-37) · [LMX adapter: os.lm2:4520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e3d3c92578b9a147).

  <a id="reading-method-capi_e3d3c92578b9a147"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4579)

  **Форма вызова [`lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4579):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
  ```

  **Реализация C:** [memcpy.c:49 (memcpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=ru#line-49)

  Источник: [lmx_ea_libc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-34) · [LMX adapter: os.lm2:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4570)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_195a6386dbe920a8).

  <a id="reading-method-capi_195a6386dbe920a8"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4586)

  **Форма вызова [`lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4586):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
  ```

  **Реализация C:** [memmove.c:3 (memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-35) · [LMX adapter: os.lm2:4570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4570)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a801a34c83a6bb99).

  <a id="reading-method-capi_a801a34c83a6bb99"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4600)

  **Форма вызова [`lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4600):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
  ```

  **Реализация C:** [memset.c:7 (memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-36) · [LMX adapter: os.lm2:4591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4591)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_186cf5fad08173b8).

  <a id="reading-method-capi_186cf5fad08173b8"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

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

- [`os.memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5414)

  Получите текущий набор function memory SDL.

  **Форма вызова [`SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5414):**

  ```lm2
  os.memory\sdl\GetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: это не удерживает lock, поэтому не вызывайте ее в том маловероятном случае, когда фоновый thread одновременно вызывает SDL_SetMemoryFunctions.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetMemoryFunctions
  са: SDL_GetOriginalMemoryFunctions

  </details>

  **Реализация C:** [SDL_malloc.c:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6398)

  Источник: [SDL_stdinc.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1530) · [LMX adapter: os.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5403) · [SDL_stdinc.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1547) · [LMX adapter: os.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26abf8a240362665).

  <a id="reading-method-capi_26abf8a240362665"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5423)

  Получите оригинальный набор function memory SDL.

  **Форма вызова [`SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5423):**

  ```lm2
  os.memory\sdl\GetOriginalMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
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

  Источник: [SDL_malloc.c:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=ru#line-6368) · [SDL_stdinc.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-1508) · [LMX adapter: os.lm2:5403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea6512ccfcdfcb2e).

  <a id="reading-method-capi_ea6512ccfcdfcb2e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`os.memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4391)

  Получить физический адрес перемещаемого выделения memory.

  **Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

  **Форма вызова [`apr_rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4391):**

  ```lm2
  os.memory\apr_util\rmm_addr_get(input_rmm input_entity)
  ```

  <a id="worked-capi_1c80865e12352976"></a>
  **Пример на LMX · `apr_rmm_addr_get`**

  Сохраним адрес, возвращённый `rmm_addr_get`, и проверим его перед обращением к данным.

  ```lm2
  address :@ os.memory\apr_util\rmm_addr_get(rmm entity)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_rmm.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-434)

  Источник: [apr_rmm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-111) · [LMX adapter: os.lm2:4382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4382) · [apr_rmm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-117) · [LMX adapter: os.lm2:4382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1c80865e12352976).

  <a id="reading-method-capi_1c80865e12352976"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4476)

  Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

  **Форма вызова [`apr_rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4476):**

  ```lm2
  os.memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
  ```

  **Реализация C:** [apr_rmm.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-281)

  Источник: [apr_rmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-66) · [LMX adapter: os.lm2:4464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4464) · [apr_rmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-73) · [LMX adapter: os.lm2:4464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e3e9a267d77b5f92).

  <a id="reading-method-capi_e3e9a267d77b5f92"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4493)

  Отсоединиться от управляемого блока memory.

  **Форма вызова [`apr_rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4493):**

  ```lm2
  os.memory\apr_util\rmm_detach(input_rmm)
  ```

  **Реализация C:** [apr_rmm.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-301)

  Источник: [apr_rmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-76) · [LMX adapter: os.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4481) · [apr_rmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-80) · [LMX adapter: os.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_648e56c36331dad3).

  <a id="reading-method-capi_648e56c36331dad3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4459)

  Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

  **Форма вызова [`apr_rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4459):**

  ```lm2
  os.memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
  ```

  **Реализация C:** [apr_rmm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-213)

  Источник: [apr_rmm.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-45) · [LMX adapter: os.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4444) · [apr_rmm.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-56) · [LMX adapter: os.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4444)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b15de209146a276e).

  <a id="reading-method-capi_b15de209146a276e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5072)

  **Форма вызова [`gb_arena_check`](../../docs/core_catalog/bindings/os.lm2#L5072):**

  ```lm2
  os.memory\gb\arena_check(input_arena)
  ```

  **Реализация в заголовке:** [gb.h:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5354) · [LMX adapter: os.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5068)

  Источник: [gb.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1173) · [LMX adapter: os.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5068)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e3651ac62f58b712).

  <a id="reading-method-capi_e3651ac62f58b712"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L4965)

  **Форма вызова [`gb_arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L4965):**

  ```lm2
  os.memory\gb\arena_init_from_memory(input_arena input_start input_size)
  ```

  **Реализация в заголовке:** [gb.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5308) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  Источник: [gb.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1166) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4957)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b72b7620e31681e0).

  <a id="reading-method-capi_b72b7620e31681e0"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L4977)

  **Форма вызова [`gb_arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L4977):**

  ```lm2
  os.memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
  ```

  **Реализация в заголовке:** [gb.h:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5325) · [LMX adapter: os.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4970)

  Источник: [gb.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1168) · [LMX adapter: os.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4970)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0f877d3ef0b5d67).

  <a id="reading-method-capi_e0f877d3ef0b5d67"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L4663)

  **Форма вызова [`gb_memchr`](../../docs/core_catalog/bindings/os.lm2#L4663):**

  ```lm2
  os.memory\gb\memchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-3994) · [LMX adapter: os.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4654)

  Источник: [gb.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-821) · [LMX adapter: os.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4654)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_4a1aef0335fe53ea).

  <a id="reading-method-capi_4a1aef0335fe53ea"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L4670)

  **Форма вызова [`gb_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4670):**

  ```lm2
  os.memory\gb\memrchr(input_data input_byte_value input_size)
  ```

  **Реализация в заголовке:** [gb.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4020) · [LMX adapter: os.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4654)

  Источник: [gb.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-822) · [LMX adapter: os.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4654)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_420b6e009dcbd52d).

  <a id="reading-method-capi_420b6e009dcbd52d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L4882)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L4882):**

  ```lm2
  os.memory\gb\virtual_memory(input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Виртуальная memory

  </details>

  **Реализация в заголовке:** [gb.h:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5181) · [LMX adapter: os.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4874)

  Источник: [gb.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5175) · [LMX adapter: os.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4874) · [gb.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1068) · [LMX adapter: os.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4874)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_513f092ec8b81038).

  <a id="reading-method-capi_513f092ec8b81038"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4542)

  **Форма вызова [`lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4542):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
  ```

  **Реализация C:** [memchr.c:13 (memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=ru#line-13)

  Источник: [lmx_ea_libc.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-38) · [LMX adapter: os.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b3ba37911e6f72b).

  <a id="reading-method-capi_3b3ba37911e6f72b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4565)

  **Форма вызова [`lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4565):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
  ```

  **Реализация C:** [memmem.c:34 (memmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=ru#line-34)

  Источник: [lmx_ea_libc.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-40) · [LMX adapter: os.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4554)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7d3aad6999a6938d).

  <a id="reading-method-capi_7d3aad6999a6938d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4549)

  **Форма вызова [`lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4549):**

  ```lm2
  os.memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
  ```

  **Реализация C:** [memrchr.c:7 (__memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-39) · [LMX adapter: os.lm2:4533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4533)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9aec3123261ce331).

  <a id="reading-method-capi_9aec3123261ce331"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os.memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4487)

  Уничтожить управляемый блок memory.

  **Форма вызова [`apr_rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4487):**

  ```lm2
  os.memory\apr_util\rmm_destroy(input_rmm)
  ```

  <a id="worked-capi_4eee75ff7cdc2c0b"></a>
  **Пример на LMX · `apr_rmm_destroy`**

  Вызовем `rmm_destroy` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :os.memory\apr_util\apr_status_t os.memory\apr_util\rmm_destroy(rmm)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_rmm.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-248)

  Источник: [apr_rmm.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-60) · [LMX adapter: os.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4481) · [apr_rmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-64) · [LMX adapter: os.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4eee75ff7cdc2c0b).

  <a id="reading-method-capi_4eee75ff7cdc2c0b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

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

- [`os.memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4365)

  Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

  **Форма вызова [`apr_rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4365):**

  ```lm2
  os.memory\apr_util\rmm_overhead_get(input_n)
  ```

  **Реализация C:** [apr_rmm.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-451)

  Источник: [apr_rmm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-126) · [LMX adapter: os.lm2:4359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4359) · [apr_rmm.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-130) · [LMX adapter: os.lm2:4359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4359)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eba4e2407d9643f6).

  <a id="reading-method-capi_eba4e2407d9643f6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L4946)

  **Форма вызова [`gb_arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L4946):**

  ```lm2
  os.memory\gb\arena_alignment_of(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5336) · [LMX adapter: os.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4939)

  Источник: [gb.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1171) · [LMX adapter: os.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4939)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7a5618cf5c23ab0d).

  <a id="reading-method-capi_7a5618cf5c23ab0d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L4952)

  **Форма вызова [`gb_arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L4952):**

  ```lm2
  os.memory\gb\arena_size_remaining(input_arena input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5349) · [LMX adapter: os.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4939)

  Источник: [gb.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1172) · [LMX adapter: os.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4939)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7c620084fbf34473).

  <a id="reading-method-capi_7c620084fbf34473"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\resize`](../../docs/core_catalog/bindings/os.lm2#L4778)

  **Форма вызова [`gb_resize`](../../docs/core_catalog/bindings/os.lm2#L4778):**

  ```lm2
  os.memory\gb\resize(input_a input_ptr input_old_size input_new_size)
  ```

  **Реализация в заголовке:** [gb.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4035) · [LMX adapter: os.lm2:4768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4768)

  Источник: [gb.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1121) · [LMX adapter: os.lm2:4768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4768)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_3883ebcaccc40bf7).

  <a id="reading-method-capi_3883ebcaccc40bf7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L4794)

  **Форма вызова [`gb_resize_align`](../../docs/core_catalog/bindings/os.lm2#L4794):**

  ```lm2
  os.memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Реализация в заголовке:** [gb.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-4036) · [LMX adapter: os.lm2:4783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4783)

  Источник: [gb.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1122) · [LMX adapter: os.lm2:4783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4783)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_388e80a633a374b2).

  <a id="reading-method-capi_388e80a633a374b2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`os.memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5117)

  **Форма вызова [`gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5117):**

  ```lm2
  os.memory\gb\virtual_memory_page_size(input_alignment_out)
  ```

  **Реализация в заголовке — варианты исходников:** [gb.h:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5238) · [LMX adapter: os.lm2:5112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5112) · [gb.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-5285) · [LMX adapter: os.lm2:5112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5112)

  Источник: [gb.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1073) · [LMX adapter: os.lm2:5112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5112)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_61547321e61465d4).

  <a id="reading-method-capi_61547321e61465d4"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5624)

  **Пример LMX:**

  ```lm2
  os.memory\tlsf\tlsf_align_size()
  ```

  Ожидаемый результат — `8`.

  **Форма вызова [`tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5624):**

  ```lm2
  os.memory\tlsf\tlsf_align_size()
  ```

  **Реализация C:** [tlsf.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-950)

  Источник: [tlsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-73) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3fc7eeb5bb58776d).

  <a id="reading-method-capi_3fc7eeb5bb58776d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5615)

  **Форма вызова [`tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5615):**

  ```lm2
  os.memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
  ```

  **Реализация C:** [tlsf.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1123)

  Источник: [tlsf.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-64) · [LMX adapter: os.lm2:5607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5607)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_95e289a10228409f).

  <a id="reading-method-capi_95e289a10228409f"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5652)

  Накладные расходы/ограничения внутренних structure.

  **Форма вызова [`tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5652):**

  ```lm2
  os.memory\tlsf\tlsf_size()
  ```

  <a id="worked-capi_3d226a183b34852d"></a>
  **Пример на LMX · `tlsf_size`**

  Сравним результат `tlsf_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t os.memory\tlsf\tlsf_size()
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  * Размер structure TLSF в данном блоке memory, передаваемом в
  * tlsf_create, соответствует размеру control_t.

  </details>

  **Реализация C:** [tlsf.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-945)

  Источник: [tlsf.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-941) · [tlsf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-71) · [LMX adapter: os.lm2:5619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5619)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_3d226a183b34852d).

  <a id="reading-method-capi_3d226a183b34852d"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Пример на LMX · `tlsf_align_size`

Перед размещением пула памяти TLSF узнаем требуемое выравнивание его адреса.

```lm2
PoolAlignment:
    return: size_t
    run:
        return: os.memory\tlsf\tlsf_align_size()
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

- [`os.memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5694)

  Возвращает ненулевое значение, если какая-либо проверка внутренней согласованности не удалась.

  **Форма вызова [`tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5694):**

  ```lm2
  os.memory\tlsf\tlsf_check(input_tlsf)
  ```

  <a id="worked-capi_6cd6e0531a558856"></a>
  **Пример на LMX · `tlsf_check`**

  Сверим ответ `tlsf_check` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := os.memory\tlsf\tlsf_check(tlsf), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tlsf.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-844)

  Источник: [tlsf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-82) · [LMX adapter: os.lm2:5688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5688) · [tlsf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-83) · [LMX adapter: os.lm2:5688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5688)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_6cd6e0531a558856).

  <a id="reading-method-capi_6cd6e0531a558856"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5673)

  Создать/уничтожить пул memory.

  **Форма вызова [`tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5673):**

  ```lm2
  os.memory\tlsf\tlsf_create(input_mem)
  ```

  **Реализация C:** [tlsf.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1076)

  Источник: [tlsf.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-52) · [LMX adapter: os.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5667) · [tlsf.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-53) · [LMX adapter: os.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5667)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_1ee0a5cb384c014b).

  <a id="reading-method-capi_1ee0a5cb384c014b"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`os.memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5711)

  **Форма вызова [`tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5711):**

  ```lm2
  os.memory\tlsf\tlsf_destroy(input_tlsf)
  ```

  **Реализация C:** [tlsf.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=ru#line-1104)

  Источник: [tlsf.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=ru#line-55) · [LMX adapter: os.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-5707)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#method-capi_7f5bb61fc008155c).

  <a id="reading-method-capi_7f5bb61fc008155c"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
