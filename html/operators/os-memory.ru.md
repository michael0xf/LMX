# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L3589) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L3702) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4427) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L2506) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L3429) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4280) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L4365)

  Get the number of outstanding (unfreed) allocations.

  **Результат:** the number of allocations or -1 if allocation counting is
  disabled.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\GetNumAllocations()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_stdinc.h:1625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1625) · [SDL_stdinc.h:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1635)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_900cb5182f3b5292).

- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L3183)

  Remove a mmap'ed.

  **Форма вызова:**

  ```lm2
  os\memory\apr\mmap_delete(mm := input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_mmap.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L148) · [apr_mmap.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e551359168b3cee5).

- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L3273)

  Delete named resource associated with a shared memory segment, preventing attachments to the resource. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_delete(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L139) · [apr_shm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_435f3c6374cb57ba).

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

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L4395)

  Allocate memory aligned to a specific alignment.

  **Результат:** a pointer to the aligned memory, or NULL if allocation failed.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\aligned_alloc(alignment := input_alignment; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1583) · [SDL_stdinc.h:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7412534ed4ce2e3).

- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L4375)

  Free memory allocated by SDL_aligned_alloc().

  **Форма вызова:**

  ```lm2
  os\memory\sdl\aligned_free(mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1607) · [SDL_stdinc.h:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fa6e8c39feaf99).

- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L2610)

  Get the true size that would be allocated for the given size (including the header and alignment).

  **Результат:** The aligned size (or zero on apr_size_t overflow)

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_align(allocator := input_allocator; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L107) · [apr_allocator.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_82781adb4160f8d7).

- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L3736)

  Is this a decent default alignment?

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc_align(a := input_a; size := input_size; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1108) · [gb.h:1117](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_84885a0d3159e4fc).

- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L3793)

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc_copy_align(a := input_a; src := input_src; size := input_size; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1126](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8f86347cb8ce3ca7).

- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L4117)

  **Форма вызова:**

  ```lm2
  os\memory\gb\pool_init_align(pool := input_pool; backing := input_backing; num_blocks := input_num_blocks; block_size := input_block_size; block_align := input_block_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1211](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1a07ee3ae2b9eafa).

- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L4583)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_alloc_overhead()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_77116bb8edac684c).

- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L4600)

  * Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_pool_overhead()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_2bbccca5cf0ba6e6).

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

  Allocate a zero-initialized array.

  **Результат:** a pointer to the allocated array, or NULL if allocation failed.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [SDL_stdinc.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1344) · [SDL_stdinc.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93).

- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L4406)

  Allocate uninitialized memory.

  **Результат:** a pointer to the allocated memory, or NULL if allocation failed.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\malloc(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1316) · [SDL_stdinc.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7924152eee87ab).

- [`os\memory\realloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15)

  Change the size of allocated memory.

  **Результат:** a pointer to the newly allocated memory, or NULL if allocation
  failed.

  **Форма вызова:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Источник: [SDL_stdinc.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1369) · [SDL_stdinc.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15).

- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L2685)

  Allocate a block of memory from a pool

  **Результат:** The allocated memory

  **Форма вызова:**

  ```lm2
  os\memory\apr\palloc(p := input_p; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L424) · [apr_pools.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4da0de8c89ad291c).

- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L2709)

  Debug version of apr_palloc

  **Результат:** See: apr_palloc

  **Форма вызова:**

  ```lm2
  os\memory\apr\palloc_debug(p := input_p; size := input_size; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L436) · [apr_pools.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e919df55963b99fa).

- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L2693)

  Allocate a block of memory from a pool and set all of the memory to 0

  **Результат:** The allocated memory

  **Форма вызова:**

  ```lm2
  os\memory\apr\pcalloc(p := input_p; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L456) · [apr_pools.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef2fd7c12939a8ae).

- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L2718)

  Debug version of apr_pcalloc

  **Результат:** See: apr_pcalloc

  **Форма вызова:**

  ```lm2
  os\memory\apr\pcalloc_debug(p := input_p; size := input_size; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L468) · [apr_pools.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_721b6d3df265bbf9).

- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L3477)

  Allocate memory from the block of relocatable memory and initialize it to zero.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_calloc(rmm := input_rmm; reqsize := input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L97) · [apr_rmm.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_550e422b805d0719).

- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L3484)

  Allocate memory from the block of relocatable memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_malloc(rmm := input_rmm; reqsize := input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L82) · [apr_rmm.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_79be1dcd7b38e37c).

- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L3512)

  Realloc memory from the block of relocatable memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_realloc(rmm := input_rmm; entity := input_entity; reqsize := input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L89) · [apr_rmm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0a88c3024ebeec0).

- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L3721)

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc(a := input_a; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_640823b8a8b3840e).

- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L3777)

  For gb_resize, should the use need to pass the old_size or only the new_size?

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc_copy(a := input_a; src := input_src; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1123](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1123) · [gb.h:1125](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7517c7da0606cd9).

- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L3748)

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc_str(a := input_a; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1127](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9d4908fbcd11540b).

- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L3762)

  **Форма вызова:**

  ```lm2
  os\memory\gb\alloc_str_len(a := input_a; str := input_str; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1128](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b1f3afbd10e3cd9).

- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L4138)

  **Форма вызова:**

  ```lm2
  os\memory\gb\allocation_header(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1225](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_547bf89fb8748a84).

- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L4002)

  **Форма вызова:**

  ```lm2
  os\memory\gb\allocation_header_fill(header := input_header; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1226](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3cf8fa56d67fb8fe).

- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L3685)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_calloc(count := input_count; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_1d19b0ee2943cd26).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Блок SDL для освобождения через SDL_free. |
| `rmm`, `entity` | Rmm — владелец выделения; entity здесь является смещением apr_rmm_off_t, возвращённым выделением RMM, а не адресом. |
| `a`, `ptr` | Gb_free передаёт ptr тому средству a, которое выделило блок. Gb_free_all отправляет a запрос на освобождение всех его блоков; поддержка зависит от реализации a. |
| `arena` | Gb_arena_free освобождает память арены через сохранённое backing-средство, если оно задано; внешняя память арены не получает такого владельца автоматически. |
| `fl`, `start`, `size` | Gb_free_list_init инициализирует свободный список fl на внешней памяти start длиной size байтов. |

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L4381)

  Free allocated memory.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\free(mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1409) · [SDL_stdinc.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1427)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a93018638c32ca).

- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L3451)

  Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_free(rmm := input_rmm; entity := input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L104) · [apr_rmm.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_36ebf50e001f6120).

- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L4162)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_free(arena := input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1169](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47c0340f15a3bed5).

- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L3804)

  **Форма вызова:**

  ```lm2
  os\memory\gb\free(a := input_a; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_964286874dec6ba1).

- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L3709)

  **Форма вызова:**

  ```lm2
  os\memory\gb\free_all(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47cf9a5382d7c9db).

- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L4085)

  **Форма вызова:**

  ```lm2
  os\memory\gb\free_list_init(fl := input_fl; start := input_start; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1263](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ba7cb8f4fdd48743).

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

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L2622)

  Allocate a block of mem from the allocator

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_alloc(allocator := input_allocator; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L86) · [apr_allocator.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_318d11e9d0f69b86).

- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L3296)

  Create a new allocator

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_create(allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L69) · [apr_allocator.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_875643dd310abb71).

- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L3172)

  Destroy an allocator Any memnodes not given back to the allocator prior to destroying will _not_ be free()d.

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_destroy(allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L77) · [apr_allocator.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f3aaa74a489016b3).

- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L2646)

  Free a list of blocks of mem, giving them back to the allocator. The list is typically terminated by a memnode with its next field set to NULL.

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_free(allocator := input_allocator; memnode := input_memnode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L96) · [apr_allocator.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_270d86c1591665e0).

- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L2633)

  Set the current threshold at which the allocator should start giving blocks back to the system.

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_max_free_set(allocator := input_allocator; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L141) · [apr_allocator.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_833d8e9dc148ec00).

- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L3163)

  Get the mutex currently set for the allocator

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_mutex_get(allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L163) · [apr_allocator.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e44fc3456354c4f3).

- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L2671)

  Set a mutex for the allocator to use

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_mutex_set(allocator := input_allocator; mutex := input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L154) · [apr_allocator.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b8c6b15c455b603).

- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L3153)

  Get the current owner of the allocator

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_owner_get(allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L134) · [apr_allocator.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8a0710ee47396f9b).

- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L2659)

  XXX: see if we can come up with something a bit better. Currently you can make a pool an owner, but if the pool doesn't use the allocator the allocator will never be destroyed.

  **Форма вызова:**

  ```lm2
  os\memory\apr\allocator_owner_set(allocator := input_allocator; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_allocator.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L125) · [apr_allocator.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_74411d37e3b45a0f).

- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L3249)

  Get the abort function associated with the specified pool.

  **Результат:** The abort function for the given pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_abort_get(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L502) · [apr_pools.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b070189d90fa1695).

- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L2555)

  Set the function to be called when an allocation failure occurs. If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting). If this function is not called, then APR will return an error and expect the calling program to deal with the error accordingly.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_abort_set(abortfunc := input_abortfunc; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L490) · [apr_pools.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_db2ca0eee6fd6981).

- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L3259)

  Find the pool's allocator

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_allocator_get(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L350) · [apr_pools.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_639abca20c8ad815).

- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L2770)

  Replace the child cleanup function of a previously registered cleanup.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_child_cleanup_set(p := input_p; data := input_data; plain_cleanup := input_plain_cleanup; child_cleanup := input_child_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L667) · [apr_pools.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_580a134934c66df9).

- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3124)

  Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_cleanup_for_exec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [apr_pools.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L709) · [apr_pools.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c24379bca1948eb0).

- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L2794)

  Remove a previously registered cleanup function.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_cleanup_kill(p := input_p; data := input_data; cleanup := input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L651) · [apr_pools.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4116059f17dec9ea).

- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L3142)

  An empty cleanup function.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_cleanup_null(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L700) · [apr_pools.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_386e1f35338c8740).

- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L2780)

  Register a function to be called when a pool is cleared or destroyed

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_cleanup_register(p := input_p; data := input_data; plain_cleanup := input_plain_cleanup; child_cleanup := input_child_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L619) · [apr_pools.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f79ced5aab73f05).

- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L2847)

  Run the specified cleanup function immediately and unregister it.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_cleanup_run(p := input_p; data := input_data; cleanup := input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L685) · [apr_pools.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a859421a8778e76).

- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L3220)

  Clear all memory in the pool and run all the cleanups. This also destroys all subpools. This does not actually free the memory, it just allows the pool to re-use this memory for the next allocation.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_clear(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L357) · [apr_pools.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_145dfedb678bf212).

- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L2733)

  Debug version of apr_pool_clear. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_clear calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_clear in a wrapper, trust the macro and don't call apr_pool_destroy_clear directly.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_clear_debug(p := input_p; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L367) · [apr_pools.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e3dd53daabcb4e6d).

- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L2985)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create(newpool := input_newpool; parent := input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L301) · [apr_pools.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4e896e8777faf2b5).

- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L3307)

  Create a new unmanaged pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_core(newpool := input_newpool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L327) · [apr_pools.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_033469b03fb18737).

- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L2929)

  Create a new pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_core_ex(newpool := input_newpool; abort_fn := input_abort_fn; allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L202) · [apr_pools.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fd68067c798b54f6).

- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L2957)

  Debug version of apr_pool_create_core_ex.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_core_ex_debug(newpool := input_newpool; abort_fn := input_abort_fn; allocator := input_allocator; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L260) · [apr_pools.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d9fcf5692234bffe).

- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3028)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_ex(newpool := input_newpool; parent := input_parent; abort_fn := input_abort_fn; allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L181) · [apr_pools.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4c29962c25cfc890).

- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3007)

  Debug version of apr_pool_create_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_ex in a wrapper, trust the macro and don't call apr_pool_create_ex_debug directly.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_ex_debug(newpool := input_newpool; parent := input_parent; abort_fn := input_abort_fn; allocator := input_allocator; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L231) · [apr_pools.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4c521c3410a9d05).

- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L3312)

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_unmanaged(newpool := input_newpool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a2345c5ec91a6c1f).

- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L2940)

  Create a new unmanaged pool. An unmanaged pool is a special pool without a parent; it will NOT be destroyed upon apr_terminate. It must be explicitly destroyed by calling apr_pool_destroy, to prevent memory leaks. Use of this function is discouraged, think twice about whether you really really need it.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex(newpool := input_newpool; abort_fn := input_abort_fn; allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210) · [apr_pools.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b48a0a89d83f65c).

- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L2969)

  Debug version of apr_pool_create_unmanaged_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_unmanaged_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_core_ex in a wrapper, trust the macro and don't call apr_pool_create_core_ex_debug directly.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex_debug(newpool := input_newpool; abort_fn := input_abort_fn; allocator := input_allocator; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269) · [apr_pools.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef36af741f11d7eb).

- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L3227)

  Destroy the pool. This takes similar action as apr_pool_clear() and then frees all the memory. This will actually free the memory

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_destroy(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L389) · [apr_pools.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_228191a45a91b2fd).

- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L2743)

  Debug version of apr_pool_destroy. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_destroy calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_destroy in a wrapper, trust the macro and don't call apr_pool_destroy_debug directly.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_destroy_debug(p := input_p; file_line := input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L397) · [apr_pools.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcd8bf9a73c6c582).

- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L2540)

  Find a pool from something allocated in it.

  **Результат:** The pool it is allocated in

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_find(mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L770) · [apr_pools.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66fe0561c79c44b1).

- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3115)

  Setup all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_initialize.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [apr_pools.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L158) · [apr_pools.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c90d9119c769e4a8).

- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L3199)

  Determine if pool a is an ancestor of pool b. if compiled with APR_POOL_DEBUG, this function will also return true if A is a pool which has been guaranteed by the caller (using apr_pool_join) to have a lifetime at least as long as some ancestor of pool B.

  **Результат:** True if a is an ancestor of b, NULL is considered an ancestor
  of all pools.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_is_ancestor(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L518) · [apr_pools.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dff6f432232e09d).

- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L3210)

  Guarantee that a subpool has the same lifetime as the parent.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_join(p := input_p; sub := input_sub)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L762) · [apr_pools.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a48199a06c350de9).

- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L2832)

  Lock a pool

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_lock(pool := input_pool; flag := input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L786) · [apr_pools.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cd866911a67e0599).

- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L2821)

  Report the number of bytes currently in the pool

  **Результат:** The number of bytes

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_num_bytes(p := input_p; recurse := input_recurse)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L777) · [apr_pools.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_75531af439b99605).

- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L3238)

  Get the parent pool of the specified pool.

  **Результат:** The parent of the given pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_parent_get(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L510) · [apr_pools.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3ef48c53a5b202c0).

- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L2807)

  Register a function to be called when a pool is cleared or destroyed.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_pre_cleanup_register(p := input_p; data := input_data; plain_cleanup := input_plain_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L634) · [apr_pools.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d982e928f1b828e1).

- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L2754)

  Tag a pool (give it a name)

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_tag(pool := input_pool; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L531) · [apr_pools.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9696868f98f7de64).

- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3131)

  Tear down all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_terminate.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_terminate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [apr_pools.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L166) · [apr_pools.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8b357993637937f).

- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L2862)

  Return the data associated with the current pool.

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_userdata_get(data := input_data; key := input_key; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L594) · [apr_pools.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d94cf1f5aa14f77b).

- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L2587)

  Set the data associated with the current pool

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_userdata_set(data := input_data; key := input_key; cleanup := input_cleanup; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L544) · [apr_pools.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_37424d303ceb7aa2).

- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L2596)

  Set the data associated with the current pool

  **Форма вызова:**

  ```lm2
  os\memory\apr\pool_userdata_setn(data := input_data; key := input_key; cleanup := input_cleanup; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_pools.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L569) · [apr_pools.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2d1f7c8137ac563).

- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L4149)

  Allocation Types: alloc, free_all, resize

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_allocator(arena := input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1176](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1176) · [gb.h:1177](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9cdd0166cb081bb6).

- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L3895)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1178](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_75d91ff128c093e5).

- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4015)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_init_from_allocator(arena := input_arena; backing := input_backing; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1167](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61a4f0cf7bb3aeeb).

- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L4173)

  Allocation Types: alloc, free, free_all, resize

  **Форма вызова:**

  ```lm2
  os\memory\gb\free_list_allocator(fl := input_fl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1266](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1266) · [gb.h:1267](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_aef628cdfdcea739).

- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L3906)

  **Форма вызова:**

  ```lm2
  os\memory\gb\free_list_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1268](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ec3ad3398e47f62e).

- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L4072)

  **Форма вызова:**

  ```lm2
  os\memory\gb\free_list_init_from_allocator(fl := input_fl; backing := input_backing; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1264](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_31e1d7e0b369b0af).

- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L4128)

  Probably use a custom heap allocator system that doesn't depend on malloc/free Base it off TCMalloc or something else? Or something entirely custom?

  **Форма вызова:**

  ```lm2
  os\memory\gb\heap_allocator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [gb.h:1142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1142) · [gb.h:1144](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_37586b9166e0c1d4).

- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L3917)

  **Форма вызова:**

  ```lm2
  os\memory\gb\heap_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1145](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a0db980c7b2d80e6).

- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L4184)

  Allocation Types: alloc, free

  **Форма вызова:**

  ```lm2
  os\memory\gb\pool_allocator(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1214](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1214) · [gb.h:1215](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2e7399b32ed5df54).

- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L3928)

  **Форма вызова:**

  ```lm2
  os\memory\gb\pool_allocator_proc(allocator_data := input_allocator_data; type := input_type; size := input_size; alignment := input_alignment; old_memory := input_old_memory; old_size := input_old_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1216](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4c14a922abdba5b).

- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L4192)

  **Форма вызова:**

  ```lm2
  os\memory\gb\pool_free(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1212](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f411834760b53829).

- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L4100)

  **Форма вызова:**

  ```lm2
  os\memory\gb\pool_init(pool := input_pool; backing := input_backing; num_blocks := input_num_blocks; block_size := input_block_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1210](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_34a2f3cb2f451f2c).

- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L4513)

  Add/remove memory pools.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_add_pool(tlsf := input_tlsf; mem := input_mem; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_a4a44249e1e80267).

- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L4435)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_check_pool(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_dbe1c9de6b052ea6).

- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L4569)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_create_with_pool(mem := input_mem; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_2240c27fdeb3c84b).

- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L4498)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_free(tlsf := input_tlsf; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_31a02f439095fba3).

- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L4445)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_get_pool(tlsf := input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1444dfad5bbe19a9).

- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L4543)

  malloc/memalign/realloc/free replacements.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_malloc(tlsf := input_tlsf; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_461df9bc6b916efa).

- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L4530)

  * The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_realloc(tlsf := input_tlsf; ptr := input_ptr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_c81c88dc3c771f71).

- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L4487)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_remove_pool(tlsf := input_tlsf; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_d7ec2c6ba1a89a6f).

- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L4476)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_walk_pool(pool := input_pool; walker := input_walker; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_d07765b0f992f17d).

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

| Аргументы | Назначение и применение |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create записывает отображение через newmmap: file — открытый файл, offset и size — смещение и длина в байтах, flag — права отображения, cntxt — пул его описания. Dup создаёт описание new_mmap из old_mmap в пуле p. Mmap_offset возвращает через addr адрес на offset байтов от начала mm. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach записывает новое описание сегмента через m; остальные методы получают существующее m. Reqsize — байты нового сегмента, filename — имя ресурса (NULL у create запрашивает анонимный сегмент), pool — владелец описания, flags — маска APR_SHM_*. Detach отключает присоединённый сегмент, destroy уничтожает созданный, remove удаляет именованный ресурс. |
| `ptr` | Блок, ранее выделенный TLSF: block_size возвращает внутренний размер блока в байтах, который может превышать первоначально запрошенный. |

Tlsf_block_size_min/max без аргументов возвращают пределы размера внутренних блоков.

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L2899)

  Create a new mmap'ed file out of an existing APR file.

  **Форма вызова:**

  ```lm2
  os\memory\apr\mmap_create(newmmap := input_newmmap; file := input_file; offset := input_offset; size := input_size; flag := input_flag; cntxt := input_cntxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_mmap.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L120) · [apr_mmap.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcbf43e70d2837b3).

- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L2914)

  Duplicate the specified MMAP.

  **Форма вызова:**

  ```lm2
  os\memory\apr\mmap_dup(new_mmap := input_new_mmap; old_mmap := input_old_mmap; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_mmap.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L138) · [apr_mmap.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c72ae732ffed8e59).

- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L2877)

  Move the pointer into the mmap'ed file to the specified offset.

  **Форма вызова:**

  ```lm2
  os\memory\apr\mmap_offset(addr := input_addr; mm := input_mm; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_mmap.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L154) · [apr_mmap.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62eede0a35b0dac0).

- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3086)

  Attach to a shared memory segment that was created by another process.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_attach(m := input_m; filename := input_filename; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L160) · [apr_shm.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_748a7819af53c4c0).

- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3104)

  Attach to a shared memory segment that was created by another process, with platform-specific processing.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_attach_ex(m := input_m; filename := input_filename; pool := input_pool; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L173) · [apr_shm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08dba13bfc0dc8c0).

- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L2528)

  Retrieve the base address of the shared memory segment. NOTE: This address is only usable within the callers address space, since this API does not guarantee that other attaching processes will maintain the same address mapping.

  **Результат:** address, aligned by APR_ALIGN_DEFAULT.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_baseaddr_get(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L195) · [apr_shm.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_10a659799c0540d3).

- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L3070)

  Create and make accessible a shared memory segment with default properties. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_create(m := input_m; reqsize := input_reqsize; filename := input_filename; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L46) · [apr_shm.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0448267e7a093da).

- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3050)

  Create and make accessible a shared memory segment with platform- specific processing. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_create_ex(m := input_m; reqsize := input_reqsize; filename := input_filename; pool := input_pool; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L90) · [apr_shm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d92c691e5e3bb4d).

- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L3279)

  Destroy a shared memory segment and associated memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_destroy(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L154) · [apr_shm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57d7292358fa4c0a).

- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L3285)

  Detach from a shared memory segment without destroying it.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_detach(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L188) · [apr_shm.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0ef60bbcc4775e6).

- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L2570)

  Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_remove(filename := input_filename; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L121) · [apr_shm.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_336c214381fd8f9c).

- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L2515)

  Retrieve the length of a shared memory segment in bytes.

  **Форма вызова:**

  ```lm2
  os\memory\apr\shm_size_get(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_shm.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L206) · [apr_shm.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_09b93b9ae4b68927).

- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L4627)

  Returns internal block size, not original request size

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_block_size(ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9f2e58c0cf353).

- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L4588)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_block_size_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9dcc7295e2083).

- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L4593)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_block_size_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_7cae2946c705ca8a).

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

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L4296)

  Replace SDL's memory allocation functions with a custom set.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\SetMemoryFunctions(malloc_func := input_malloc_func; calloc_func := input_calloc_func; realloc_func := input_realloc_func; free_func := input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1552) · [SDL_stdinc.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d641caaf7fb113a8).

- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L4313)

  Compare two buffers of memory.

  **Результат:** less than zero if s1 is "less than" s2, greater than zero if s1 is
  "greater than" s2, and zero if the buffers match exactly for `len`
  bytes.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\memcmp(s1 := input_s1; s2 := input_s2; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2677) · [SDL_stdinc.h:2691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed7d854fd97afc58).

- [`os\memory\memcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9)

  Copy non-overlapping memory.

  **Результат:** `dst`.

  **Форма вызова:** argument dst: compound C declarator needs source resolution; argument src: compound C declarator needs source resolution

  Источник: [SDL_stdinc.h:2487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2487) · [SDL_stdinc.h:2505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9).

- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb)

  Copy memory ranges that might overlap.

  **Результат:** `dst`.

  **Форма вызова:** argument dst: compound C declarator needs source resolution; argument src: compound C declarator needs source resolution

  Источник: [SDL_stdinc.h:2544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2544) · [SDL_stdinc.h:2561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2561)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb).

- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da)

  Initialize all bytes of buffer of memory to a specific value.

  **Результат:** `dst`.

  **Форма вызова:** argument dst: compound C declarator needs source resolution

  Источник: [SDL_stdinc.h:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2571) · [SDL_stdinc.h:2589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da).

- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L4329)

  Initialize all 32-bit words of buffer of memory to a specific value.

  **Результат:** `dst`.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\memset4(dst := input_dst; val := input_val; dwords := input_dwords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_memset.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_memset.c#L82) · [SDL_stdinc.h:2591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12d4447e44a29330).

- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L3497)

  Compute the offset of a relocatable allocation of memory

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_offset_get(rmm := input_rmm; entity := input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L119) · [apr_rmm.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c25aa7678e28dd85).

- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L3852)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memcompare(s1 := input_s1; s2 := input_s2; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:819](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513c04371e168498).

- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L3955)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memcopy(dest := input_dest; source := input_source; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:816](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b4269e649637d2f).

- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L3962)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memmove(dest := input_dest; source := input_source; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:817](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0be80850377bfa5d).

- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L3976)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memset(data := input_data; byte_value := input_byte_value; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:818](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e2f57d4c3a035723).

- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L3989)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memswap(i := input_i; j := input_j; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:820](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7b5a79f907259b0).

- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L3601)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcmp(a := input_a; b := input_b; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e3d3c92578b9a147).

- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L3652)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcpy(dst := input_dst; src := input_src; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_195a6386dbe920a8).

- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L3659)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmove(dst := input_dst; src := input_src; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a801a34c83a6bb99).

- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L3673)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memset(dst := input_dst; value := input_value; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_186cf5fad08173b8).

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

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L4345)

  Get the current set of SDL memory functions.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\GetMemoryFunctions(malloc_func := input_malloc_func; calloc_func := input_calloc_func; realloc_func := input_realloc_func; free_func := input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_stdinc.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1530) · [SDL_stdinc.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26abf8a240362665).

- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L4354)

  Get the original set of SDL memory functions.

  **Форма вызова:**

  ```lm2
  os\memory\sdl\GetOriginalMemoryFunctions(malloc_func := input_malloc_func; calloc_func := input_calloc_func; realloc_func := input_realloc_func; free_func := input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_malloc.c:6368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_malloc.c#L6368) · [SDL_stdinc.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea6512ccfcdfcb2e).

- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L3464)

  Retrieve the physical address of a relocatable allocation of memory

  **Результат:** address The address, aligned with APR_ALIGN_DEFAULT.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_addr_get(rmm := input_rmm; entity := input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L111) · [apr_rmm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1c80865e12352976).

- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L3549)

  Attach to a relocatable memory block already managed by the apr_rmm API.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_attach(rmm := input_rmm; lock := input_lock; membuf := input_membuf; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L66) · [apr_rmm.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e3e9a267d77b5f92).

- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L3566)

  Detach from the managed block of memory.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_detach(rmm := input_rmm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L76) · [apr_rmm.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_648e56c36331dad3).

- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L3532)

  Initialize a relocatable memory block to be managed by the apr_rmm API. Both @param membuf and @param memsize must be aligned (for instance using APR_ALIGN_DEFAULT).

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_init(rmm := input_rmm; lock := input_lock; membuf := input_membuf; memsize := input_memsize; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L45) · [apr_rmm.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b15de209146a276e).

- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L4157)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_check(arena := input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1173](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e3651ac62f58b712).

- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L4046)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_init_from_memory(arena := input_arena; start := input_start; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1166](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b72b7620e31681e0).

- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L4059)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_init_sub(arena := input_arena; parent_arena := input_parent_arena; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1168](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e0f877d3ef0b5d67).

- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L3866)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memchr(data := input_data; byte_value := input_byte_value; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:821](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4a1aef0335fe53ea).

- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L3873)

  **Форма вызова:**

  ```lm2
  os\memory\gb\memrchr(data := input_data; byte_value := input_byte_value; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:822](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_420b6e009dcbd52d).

- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L3941)

  /////////////////////////////////////////////////////////////

  **Форма вызова:**

  ```lm2
  os\memory\gb\virtual_memory(data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:5175](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5175) · [gb.h:1068](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513f092ec8b81038).

- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L3615)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memchr(src := input_src; value := input_value; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3b3ba37911e6f72b).

- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L3638)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmem(hay := input_hay; hay_n := input_hay_n; needle := input_needle; needle_n := input_needle_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7d3aad6999a6938d).

- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L3622)

  **Форма вызова:**

  ```lm2
  os\memory\ea_libc\lmx_ea_memrchr(src := input_src; value := input_value; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_9aec3123261ce331).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L3560)

  Destroy a managed memory block.

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_destroy(rmm := input_rmm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L60) · [apr_rmm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4eee75ff7cdc2c0b).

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

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L3438)

  Compute the required overallocation of memory needed to fit n allocs

  **Форма вызова:**

  ```lm2
  os\memory\apr_util\rmm_overhead_get(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_rmm.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L126) · [apr_rmm.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eba4e2407d9643f6).

- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L4027)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_alignment_of(arena := input_arena; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1171](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7a5618cf5c23ab0d).

- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L4033)

  **Форма вызова:**

  ```lm2
  os\memory\gb\arena_size_remaining(arena := input_arena; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1172](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7c620084fbf34473).

- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L3820)

  **Форма вызова:**

  ```lm2
  os\memory\gb\resize(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3883ebcaccc40bf7).

- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L3838)

  **Форма вызова:**

  ```lm2
  os\memory\gb\resize_align(a := input_a; ptr := input_ptr; old_size := input_old_size; new_size := input_new_size; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1122](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_388e80a633a374b2).

- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L4202)

  **Форма вызова:**

  ```lm2
  os\memory\gb\virtual_memory_page_size(alignment_out := input_alignment_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [gb.h:1073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61547321e61465d4).

- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L4578)

  **Пример LMX:**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  Source-grounded example from the component help. Expected result: 8. Execution: NOT_RUN.

  Источник: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3fc7eeb5bb58776d).

- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L4557)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_memalign(tlsf := input_tlsf; align := input_align; bytes := input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_95e289a10228409f).

- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L4606)

  Overheads/limits of internal structures.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_size()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3d226a183b34852d).

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Пример: `os\memory\tlsf_align_size`

Чтение выравнивания пула для размера машинного слова целевой платформы.

```lm2
Examples:
    usage:
        return: size_t
        run:
            return: os\memory\tlsf_align_size()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_core_helpers_tlsf\Examples\usage\run()
```

Условия этого примера:

- The retained implementation uses alignment 4 for its 32-bit profile and 8 for its 64-bit profile. This portable check accepts exactly those two values; an ABI-specific harness may additionally require the one selected by its target.

Проверка ожидает нативный результат: `4` / `8`.

[Пример LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Внешняя память для управляющей структуры TLSF: не менее tlsf_size() байтов с выравниванием tlsf_align_size(). Tlsf_create инициализирует структуру на месте; рабочие пулы добавляют отдельно. |
| `tlsf` | Созданный менеджер TLSF. Check возвращает 0 при целостном состоянии. Destroy в поставляемой реализации не освобождает внешнюю память; её владелец завершает использование пулов и освобождает их сам. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L4455)

  Returns nonzero if any internal consistency check fails.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_check(tlsf := input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_6cd6e0531a558856).

- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L4617)

  Create/destroy a memory pool.

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_create(mem := input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1ee0a5cb384c014b).

- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L4463)

  **Форма вызова:**

  ```lm2
  os\memory\tlsf\tlsf_destroy(tlsf := input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_7f5bb61fc008155c).

[Все группы операторов](../operators.ru.md)
