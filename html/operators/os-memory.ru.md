# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Группа: `os\memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- `os\memory\SDL_GetNumAllocations` — Получить число выделений памяти, которая ещё не освобождена.
- `os\memory\apr_mmap_delete` — Удалить отображение файла в память через `mmap`.
- `os\memory\apr_shm_delete` — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения к нему.

### Выравнивание и размеры

Размер и граница выравнивания определяют допустимое размещение блока.

- `os\memory\SDL_aligned_alloc` — Выделить память с указанным выравниванием.
- `os\memory\SDL_aligned_free` — Освободить память, выделенную через `SDL_aligned_alloc()`.
- `os\memory\apr_allocator_align` — Получить фактически выделяемый объём памяти для заданного размера с учётом заголовка и выравнивания.
- `os\memory\gb_alloc_align`
- `os\memory\gb_alloc_copy_align`
- `os\memory\gb_pool_init_align`
- `os\memory\tlsf_alloc_overhead`
- `os\memory\tlsf_pool_overhead`

### Выделение и изменение размера

Выделение задаёт размер блока; изменение размера учитывает допустимый способ сохранения его содержимого.

- `os\memory\SDL_calloc` — Выделить массив, заполненный нулями.
- `os\memory\SDL_malloc`
- `os\memory\SDL_realloc` — Изменить размер выделенной памяти.
- `os\memory\apr_palloc` — Выделить блок памяти из пула.
- `os\memory\apr_palloc_debug` — Выделить память через отладочный вариант `apr_palloc`.
- `os\memory\apr_pcalloc`
- `os\memory\apr_pcalloc_debug` — Выделить обнулённую память через отладочный вариант `apr_pcalloc`.
- `os\memory\apr_rmm_calloc` — Выделить память из перемещаемого блока и заполнить нулями.
- `os\memory\apr_rmm_malloc` — Выделить память из перемещаемого блока.
- `os\memory\apr_rmm_realloc` — Изменить размер выделения в перемещаемом блоке памяти.
- `os\memory\gb_alloc`
- `os\memory\gb_alloc_copy`
- `os\memory\gb_alloc_str`
- `os\memory\gb_alloc_str_len`
- `os\memory\gb_allocation_header`
- `os\memory\gb_allocation_header_fill`
- `os\memory\lmx_ea_calloc`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `os\memory\SDL_free`
- `os\memory\apr_rmm_free` — Освободить память, выделенную через `apr_rmm_malloc` или `apr_rmm_calloc`.
- `os\memory\gb_arena_free`
- `os\memory\gb_free`
- `os\memory\gb_free_all`
- `os\memory\gb_free_list_init`

### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

- `os\memory\apr_allocator_alloc` — Выделить блок памяти через аллокатор.
- `os\memory\apr_allocator_create` — Создать новый аллокатор.
- `os\memory\apr_allocator_destroy`
- `os\memory\apr_allocator_free` — Освободить список блоков памяти, вернув их аллокатору.
- `os\memory\apr_allocator_max_free_set` — Задать порог, при достижении которого аллокатор начинает возвращать блоки системе.
- `os\memory\apr_allocator_mutex_get` — Получить mutex, установленный для аллокатора.
- `os\memory\apr_allocator_mutex_set` — Задать mutex для аллокатора.
- `os\memory\apr_allocator_owner_get` — Получить текущего владельца аллокатора.
- `os\memory\apr_allocator_owner_set`
- `os\memory\apr_pool_abort_get` — Получить функцию аварийного завершения, связанную с указанным пулом.
- `os\memory\apr_pool_abort_set` — Задать callback ошибки выделения памяти; он может выполнить очистку и завершить программу.
- `os\memory\apr_pool_allocator_get` — Найти аллокатор пула.
- `os\memory\apr_pool_child_cleanup_set` — Заменить функцию очистки дочернего процесса в ранее зарегистрированной очистке.
- `os\memory\apr_pool_cleanup_for_exec` — Выполнить зарегистрированные функции очистки в дочернем процессе после `fork` перед `exec()`: закрыть файлы и другие ресурсы, не сбрасывая буферы ввода-вывода, не ожидая подпроцессы и не освобождая память.
- `os\memory\apr_pool_cleanup_kill`
- `os\memory\apr_pool_cleanup_null` — Выполнить пустую функцию очистки.
- `os\memory\apr_pool_cleanup_register` — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- `os\memory\apr_pool_cleanup_run`
- `os\memory\apr_pool_clear` — Очистить всю память пула и выполнить все функции очистки.
- `os\memory\apr_pool_clear_debug` — Очистить пул через отладочный вариант `apr_pool_clear`.
- `os\memory\apr_pool_create`
- `os\memory\apr_pool_create_core`
- `os\memory\apr_pool_create_core_ex`
- `os\memory\apr_pool_create_core_ex_debug`
- `os\memory\apr_pool_create_ex` — Создать новый пул.
- `os\memory\apr_pool_create_ex_debug` — Создать пул через отладочный вариант `apr_pool_create_ex`.
- `os\memory\apr_pool_create_unmanaged`
- `os\memory\apr_pool_create_unmanaged_ex` — Создать новый неуправляемый пул.
- `os\memory\apr_pool_create_unmanaged_ex_debug` — Создать неуправляемый пул через отладочный вариант `apr_pool_create_unmanaged_ex`.
- `os\memory\apr_pool_destroy`
- `os\memory\apr_pool_destroy_debug` — Уничтожить пул через отладочный вариант `apr_pool_destroy`.
- `os\memory\apr_pool_find` — Найти пул по выделенному в нём объекту.
- `os\memory\apr_pool_initialize` — Инициализировать внутренние структуры для работы с пулами.
- `os\memory\apr_pool_is_ancestor` — Проверить, является ли пул `a` предком пула `b`.
- `os\memory\apr_pool_join` — Обеспечить подпулу то же время жизни, что и у родительского пула.
- `os\memory\apr_pool_lock`
- `os\memory\apr_pool_num_bytes` — Получить текущее число байтов в пуле.
- `os\memory\apr_pool_parent_get` — Получить родительский пул указанного пула.
- `os\memory\apr_pool_pre_cleanup_register` — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- `os\memory\apr_pool_tag` — Присвоить пулу имя.
- `os\memory\apr_pool_terminate` — Освободить внутренние структуры для работы с пулами.
- `os\memory\apr_pool_userdata_get`
- `os\memory\apr_pool_userdata_set` — Задать данные, связанные с текущим пулом.
- `os\memory\apr_pool_userdata_setn` — Задать данные, связанные с текущим пулом.
- `os\memory\gb_arena_allocator`
- `os\memory\gb_arena_allocator_proc`
- `os\memory\gb_arena_init_from_allocator`
- `os\memory\gb_free_list_allocator`
- `os\memory\gb_free_list_allocator_proc`
- `os\memory\gb_free_list_init_from_allocator`
- `os\memory\gb_heap_allocator`
- `os\memory\gb_heap_allocator_proc`
- `os\memory\gb_pool_allocator`
- `os\memory\gb_pool_allocator_proc`
- `os\memory\gb_pool_free`
- `os\memory\gb_pool_init`
- `os\memory\tlsf_add_pool`
- `os\memory\tlsf_check_pool`
- `os\memory\tlsf_create_with_pool`
- `os\memory\tlsf_free`
- `os\memory\tlsf_get_pool`
- `os\memory\tlsf_malloc`
- `os\memory\tlsf_realloc`
- `os\memory\tlsf_remove_pool`
- `os\memory\tlsf_walk_pool`

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

- `os\memory\apr_mmap_create` — Создать отображение существующего APR-файла в память через `mmap`.
- `os\memory\apr_mmap_dup` — Скопировать указанное отображение памяти `MMAP`.
- `os\memory\apr_mmap_offset` — Сместить указатель в отображённом через `mmap` файле на указанную позицию.
- `os\memory\apr_shm_attach` — Подключиться к сегменту общей памяти, созданному другим процессом.
- `os\memory\apr_shm_attach_ex` — Подключиться к сегменту общей памяти другого процесса с обработкой особенностей платформы.
- `os\memory\apr_shm_baseaddr_get` — Получить базовый адрес сегмента общей памяти.
- `os\memory\apr_shm_create` — Создать доступный сегмент общей памяти со свойствами по умолчанию.
- `os\memory\apr_shm_create_ex` — Создать доступный сегмент общей памяти с обработкой особенностей платформы.
- `os\memory\apr_shm_destroy` — Уничтожить сегмент общей памяти и освободить связанную память.
- `os\memory\apr_shm_detach` — Отключиться от сегмента общей памяти, не уничтожая его.
- `os\memory\apr_shm_remove` — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения, но сохранив сам сегмент.
- `os\memory\apr_shm_size_get` — Получить длину сегмента общей памяти в байтах.
- `os\memory\tlsf_block_size`
- `os\memory\tlsf_block_size_max`
- `os\memory\tlsf_block_size_min`

<a id="purpose-bytes"></a>
## Копирование и сравнение байтов

Операции работают с заданными диапазонами; их длина передаётся явно.

- `os\memory\SDL_SetMemoryFunctions` — Заменить функции выделения памяти SDL пользовательским набором.
- `os\memory\SDL_memcmp` — Сравнить два буфера памяти.
- `os\memory\SDL_memcpy`
- `os\memory\SDL_memmove` — Скопировать участки памяти, которые могут перекрываться.
- `os\memory\SDL_memset` — Заполнить все байты буфера указанным значением.
- `os\memory\SDL_memset4` — Заполнить все 32-битные слова буфера указанным значением.
- `os\memory\apr_rmm_offset_get` — Вычислить смещение выделенного участка в перемещаемой памяти.
- `os\memory\gb_memcompare`
- `os\memory\gb_memcopy`
- `os\memory\gb_memmove`
- `os\memory\gb_memset`
- `os\memory\gb_memswap`
- `os\memory\lmx_ea_memcmp`
- `os\memory\lmx_ea_memcpy`
- `os\memory\lmx_ea_memmove`
- `os\memory\lmx_ea_memset`

<a id="purpose-status"></a>
## Размеры и диагностика памяти

Запросы сообщают о размерах, выравнивании и состоянии выбранного механизма памяти.

### Обработка памяти

Операции работают с явно заданным диапазоном памяти и размером.

- `os\memory\SDL_GetMemoryFunctions`
- `os\memory\SDL_GetOriginalMemoryFunctions` — Получить исходный набор функций управления памятью SDL.
- `os\memory\apr_rmm_addr_get` — Получить физический адрес выделенного участка перемещаемой памяти.
- `os\memory\apr_rmm_attach` — Подключиться к перемещаемому блоку памяти, уже управляемому API `apr_rmm`.
- `os\memory\apr_rmm_detach` — Отключиться от управляемого блока памяти.
- `os\memory\apr_rmm_init` — Инициализировать перемещаемый блок памяти для управления через API `apr_rmm`.
- `os\memory\gb_arena_check`
- `os\memory\gb_arena_init_from_memory`
- `os\memory\gb_arena_init_sub`
- `os\memory\gb_memchr`
- `os\memory\gb_memrchr`
- `os\memory\gb_virtual_memory`
- `os\memory\lmx_ea_memchr`
- `os\memory\lmx_ea_memmem`
- `os\memory\lmx_ea_memrchr`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `os\memory\apr_rmm_destroy` — Уничтожить управляемый блок памяти.

### Выравнивание и размеры

Размер и граница выравнивания определяют допустимое размещение блока.

- `os\memory\apr_rmm_overhead_get` — Вычислить дополнительный объём памяти, необходимый для `n` выделений.
- `os\memory\gb_arena_alignment_of`
- `os\memory\gb_arena_size_remaining`
- `os\memory\gb_resize`
- `os\memory\gb_resize_align`
- `os\memory\gb_virtual_memory_page_size`
- `os\memory\tlsf_align_size`
- `os\memory\tlsf_memalign`
- `os\memory\tlsf_size`

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Пример: `os\memory\tlsf_align_size`

Чтение выравнивания пула для размера машинного слова целевой платформы.

**Проверяемые значения**

| Входы | Результат |
| --- | --- |
| Без аргументов | `8` |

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

[Пример на LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L40) · [Тест на LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L53)


### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

- `os\memory\tlsf_check`
- `os\memory\tlsf_create`
- `os\memory\tlsf_destroy`

[Все группы операторов](../operators.ru.md)
