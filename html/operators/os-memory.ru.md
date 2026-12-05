# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Группа: `os\memory`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3) | [Каталог](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Содержание

- [Выделение и освобождение памяти](#purpose-allocation)
- [Отображение и защита памяти](#purpose-mapping)
- [Копирование и сравнение байтов](#purpose-bytes)
- [Размеры и диагностика памяти](#purpose-status)

<a id="purpose-allocation"></a>
## Выделение и освобождение памяти

- [`os\memory\SDL_GetNumAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5232) — Получить число выделений памяти, которая ещё не освобождена.
- [`os\memory\SDL_aligned_alloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6191) — Выделить память с указанным выравниванием.
- [`os\memory\SDL_aligned_free`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6192) — Освободить память, выделенную через `SDL_aligned_alloc()`.
- [`os\memory\SDL_calloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6209) — Выделить массив, заполненный нулями.
- [`os\memory\SDL_free`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6232)
- [`os\memory\SDL_malloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6299)
- [`os\memory\SDL_realloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6321) — Изменить размер выделенной памяти.
- [`os\memory\apr_allocator_align`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L244) — Получить фактически выделяемый объём памяти для заданного размера с учётом заголовка и выравнивания.
- [`os\memory\apr_allocator_alloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L245) — Выделить блок памяти через аллокатор.
- [`os\memory\apr_allocator_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L246) — Создать новый аллокатор.
- [`os\memory\apr_allocator_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L247)
- [`os\memory\apr_allocator_free`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L248) — Освободить список блоков памяти, вернув их аллокатору.
- [`os\memory\apr_allocator_max_free_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L249) — Задать порог, при достижении которого аллокатор начинает возвращать блоки системе.
- [`os\memory\apr_allocator_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L250) — Получить mutex, установленный для аллокатора.
- [`os\memory\apr_allocator_mutex_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L251) — Задать mutex для аллокатора.
- [`os\memory\apr_allocator_owner_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L252) — Получить текущего владельца аллокатора.
- [`os\memory\apr_allocator_owner_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L253)
- [`os\memory\apr_mmap_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L484) — Удалить отображение файла в память через `mmap`.
- [`os\memory\apr_palloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L520) — Выделить блок памяти из пула.
- [`os\memory\apr_palloc_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L522) — Выделить память через отладочный вариант `apr_palloc`.
- [`os\memory\apr_pcalloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L525)
- [`os\memory\apr_pcalloc_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L527) — Выделить обнулённую память через отладочный вариант `apr_pcalloc`.
- [`os\memory\apr_pool_abort_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L568) — Получить функцию аварийного завершения, связанную с указанным пулом.
- [`os\memory\apr_pool_abort_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L569) — Задать callback ошибки выделения памяти; он может выполнить очистку и завершить программу.
- [`os\memory\apr_pool_allocator_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L570) — Найти аллокатор пула.
- [`os\memory\apr_pool_child_cleanup_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L571) — Заменить функцию очистки дочернего процесса в ранее зарегистрированной очистке.
- [`os\memory\apr_pool_cleanup_for_exec`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L572) — Выполнить зарегистрированные функции очистки в дочернем процессе после `fork` перед `exec()`: закрыть файлы и другие ресурсы, не сбрасывая буферы ввода-вывода, не ожидая подпроцессы и не освобождая память.
- [`os\memory\apr_pool_cleanup_kill`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L573)
- [`os\memory\apr_pool_cleanup_null`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L574) — Выполнить пустую функцию очистки.
- [`os\memory\apr_pool_cleanup_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L575) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\apr_pool_cleanup_run`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L576)
- [`os\memory\apr_pool_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L577) — Очистить всю память пула и выполнить все функции очистки.
- [`os\memory\apr_pool_clear_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L579) — Очистить пул через отладочный вариант `apr_pool_clear`.
- [`os\memory\apr_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L580)
- [`os\memory\apr_pool_create_core`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L582)
- [`os\memory\apr_pool_create_core_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L584)
- [`os\memory\apr_pool_create_core_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L586)
- [`os\memory\apr_pool_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L587) — Создать новый пул.
- [`os\memory\apr_pool_create_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L589) — Создать пул через отладочный вариант `apr_pool_create_ex`.
- [`os\memory\apr_pool_create_unmanaged`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L590)
- [`os\memory\apr_pool_create_unmanaged_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L592) — Создать новый неуправляемый пул.
- [`os\memory\apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L594) — Создать неуправляемый пул через отладочный вариант `apr_pool_create_unmanaged_ex`.
- [`os\memory\apr_pool_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L595)
- [`os\memory\apr_pool_destroy_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L597) — Уничтожить пул через отладочный вариант `apr_pool_destroy`.
- [`os\memory\apr_pool_find`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L598) — Найти пул по выделенному в нём объекту.
- [`os\memory\apr_pool_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L599) — Инициализировать внутренние структуры для работы с пулами.
- [`os\memory\apr_pool_is_ancestor`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L600) — Проверить, является ли пул `a` предком пула `b`.
- [`os\memory\apr_pool_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L601) — Обеспечить подпулу то же время жизни, что и у родительского пула.
- [`os\memory\apr_pool_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L603)
- [`os\memory\apr_pool_num_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L606) — Получить текущее число байтов в пуле.
- [`os\memory\apr_pool_parent_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L607) — Получить родительский пул указанного пула.
- [`os\memory\apr_pool_pre_cleanup_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L608) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\apr_pool_tag`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L609) — Присвоить пулу имя.
- [`os\memory\apr_pool_terminate`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L610) — Освободить внутренние структуры для работы с пулами.
- [`os\memory\apr_pool_userdata_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L611)
- [`os\memory\apr_pool_userdata_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L612) — Задать данные, связанные с текущим пулом.
- [`os\memory\apr_pool_userdata_setn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L613) — Задать данные, связанные с текущим пулом.
- [`os\memory\apr_rmm_calloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L392) — Выделить память из перемещаемого блока и заполнить нулями.
- [`os\memory\apr_rmm_free`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L395) — Освободить память, выделенную через `apr_rmm_malloc` или `apr_rmm_calloc`.
- [`os\memory\apr_rmm_malloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L397) — Выделить память из перемещаемого блока.
- [`os\memory\apr_rmm_realloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L400) — Изменить размер выделения в перемещаемом блоке памяти.
- [`os\memory\apr_shm_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L680) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения к нему.
- [`os\memory\gb_alloc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L358)
- [`os\memory\gb_alloc_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L359)
- [`os\memory\gb_alloc_copy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L361)
- [`os\memory\gb_alloc_copy_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L362)
- [`os\memory\gb_alloc_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L364)
- [`os\memory\gb_alloc_str_len`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L365)
- [`os\memory\gb_allocation_header`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L366)
- [`os\memory\gb_allocation_header_fill`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L367)
- [`os\memory\gb_arena_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L369)
- [`os\memory\gb_arena_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L370)
- [`os\memory\gb_arena_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L372)
- [`os\memory\gb_arena_init_from_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L373)
- [`os\memory\gb_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L494)
- [`os\memory\gb_free_all`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L495)
- [`os\memory\gb_free_list_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L496)
- [`os\memory\gb_free_list_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L497)
- [`os\memory\gb_free_list_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L498)
- [`os\memory\gb_free_list_init_from_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L499)
- [`os\memory\gb_heap_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L501)
- [`os\memory\gb_heap_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L502)
- [`os\memory\gb_pool_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L573)
- [`os\memory\gb_pool_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L574)
- [`os\memory\gb_pool_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L575)
- [`os\memory\gb_pool_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L576)
- [`os\memory\gb_pool_init_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L577)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L46)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L41)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L43)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L48)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L50)
- [`os\memory\tlsf_free`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L52)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L53)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L54)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L56)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L57)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L58)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L60)

<a id="purpose-mapping"></a>
## Отображение и защита памяти

- [`os\memory\apr_mmap_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L483) — Создать отображение существующего APR-файла в память через `mmap`.
- [`os\memory\apr_mmap_dup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L485) — Скопировать указанное отображение памяти `MMAP`.
- [`os\memory\apr_mmap_offset`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L486) — Сместить указатель в отображённом через `mmap` файле на указанную позицию.
- [`os\memory\apr_shm_attach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L675) — Подключиться к сегменту общей памяти, созданному другим процессом.
- [`os\memory\apr_shm_attach_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L676) — Подключиться к сегменту общей памяти другого процесса с обработкой особенностей платформы.
- [`os\memory\apr_shm_baseaddr_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L677) — Получить базовый адрес сегмента общей памяти.
- [`os\memory\apr_shm_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L678) — Создать доступный сегмент общей памяти со свойствами по умолчанию.
- [`os\memory\apr_shm_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L679) — Создать доступный сегмент общей памяти с обработкой особенностей платформы.
- [`os\memory\apr_shm_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L681) — Уничтожить сегмент общей памяти и освободить связанную память.
- [`os\memory\apr_shm_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L682) — Отключиться от сегмента общей памяти, не уничтожая его.
- [`os\memory\apr_shm_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L683) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения, но сохранив сам сегмент.
- [`os\memory\apr_shm_size_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L684) — Получить длину сегмента общей памяти в байтах.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L44)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L45)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L46)

<a id="purpose-bytes"></a>
## Копирование и сравнение байтов

- [`os\memory\SDL_SetMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5945) — Заменить функции выделения памяти SDL пользовательским набором.
- [`os\memory\SDL_memcmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6302) — Сравнить два буфера памяти.
- [`os\memory\SDL_memcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6303)
- [`os\memory\SDL_memmove`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6304) — Скопировать участки памяти, которые могут перекрываться.
- [`os\memory\SDL_memset`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6305) — Заполнить все байты буфера указанным значением.
- [`os\memory\SDL_memset4`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6306) — Заполнить все 32-битные слова буфера указанным значением.
- [`os\memory\apr_rmm_offset_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L398) — Вычислить смещение выделенного участка в перемещаемой памяти.
- [`os\memory\gb_memcompare`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L522)
- [`os\memory\gb_memcopy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L523)
- [`os\memory\gb_memmove`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L525)
- [`os\memory\gb_memset`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L528)
- [`os\memory\gb_memswap`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L529)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L87)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L88)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L90)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L92)

<a id="purpose-status"></a>
## Размеры и диагностика памяти

- [`os\memory\SDL_GetMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5225)
- [`os\memory\SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5247) — Получить исходный набор функций управления памятью SDL.
- [`os\memory\apr_rmm_addr_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L390) — Получить физический адрес выделенного участка перемещаемой памяти.
- [`os\memory\apr_rmm_attach`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L391) — Подключиться к перемещаемому блоку памяти, уже управляемому API `apr_rmm`.
- [`os\memory\apr_rmm_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L393) — Уничтожить управляемый блок памяти.
- [`os\memory\apr_rmm_detach`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L394) — Отключиться от управляемого блока памяти.
- [`os\memory\apr_rmm_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L396) — Инициализировать перемещаемый блок памяти для управления через API `apr_rmm`.
- [`os\memory\apr_rmm_overhead_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L399) — Вычислить дополнительный объём памяти, необходимый для `n` выделений.
- [`os\memory\gb_arena_alignment_of`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L368)
- [`os\memory\gb_arena_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L371)
- [`os\memory\gb_arena_init_from_memory`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L374)
- [`os\memory\gb_arena_init_sub`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L375)
- [`os\memory\gb_arena_size_remaining`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L376)
- [`os\memory\gb_memchr`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L521)
- [`os\memory\gb_memrchr`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L527)
- [`os\memory\gb_resize`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L596)
- [`os\memory\gb_resize_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L597)
- [`os\memory\gb_virtual_memory`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L694)
- [`os\memory\gb_virtual_memory_page_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L695)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L86)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L89)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L91)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L42)
- [`os\memory\tlsf_check`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L47)
- [`os\memory\tlsf_create`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L49)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L51)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L55)
- [`os\memory\tlsf_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L59)

<a id="example-capi_3fc7eeb5bb58776d"></a>
### Пример: `os\memory\tlsf_align_size`

Чтение выравнивания пула для размера машинного слова целевой платформы.

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_3fc7eeb5bb58776d\invoke()
```

Условия примера:

- Используемая реализация задаёт выравнивание 4 для 32-битного профиля и 8 для 64-битного. Переносимая проверка принимает ровно эти два значения; проверка конкретного ABI может дополнительно требовать значение своей целевой платформы.

В проверке примера ожидается: `8`.

[Пример и проверка результата](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx)

[Все группы операторов](../operators.ru.md)
