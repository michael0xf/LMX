# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `mm` | Отображение файла APR, которое apr_mmap_delete снимает с памяти. |
| `m` | Сегмент общей памяти APR: apr_shm_delete удаляет связанное с ним имя ресурса и запрещает новые подключения; это не обычное освобождение блока памяти. |

SDL_GetNumAllocations вызывается без аргументов и возвращает число ещё не освобождённых выделений SDL.

- [`os\memory\SDL_GetNumAllocations`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41695) — Получить число выделений памяти, которая ещё не освобождена.
- [`os\memory\apr_mmap_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7847) — Удалить отображение файла в память через `mmap`.
- [`os\memory\apr_shm_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10286) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения к нему.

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

- [`os\memory\SDL_aligned_alloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57246) — Выделить память с указанным выравниванием.
- [`os\memory\SDL_aligned_free`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57259) — Освободить память, выделенную через `SDL_aligned_alloc()`.
- [`os\memory\apr_allocator_align`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5031) — Получить фактически выделяемый объём памяти для заданного размера с учётом заголовка и выравнивания.
- [`os\memory\gb_alloc_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2745)
- [`os\memory\gb_alloc_copy_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2773)
- [`os\memory\gb_pool_init_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4977)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L142)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L160)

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

- [`os\memory\SDL_calloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57342) — Выделить массив, заполненный нулями.
- [`os\memory\SDL_malloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57833)
- [`os\memory\SDL_realloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58046) — Изменить размер выделенной памяти.
- [`os\memory\apr_palloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8317) — Выделить блок памяти из пула.
- [`os\memory\apr_palloc_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8330) — Выделить память через отладочный вариант `apr_palloc`.
- [`os\memory\apr_pcalloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8374)
- [`os\memory\apr_pcalloc_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8387) — Выделить обнулённую память через отладочный вариант `apr_pcalloc`.
- [`os\memory\apr_rmm_calloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6109) — Выделить память из перемещаемого блока и заполнить нулями.
- [`os\memory\apr_rmm_malloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6175) — Выделить память из перемещаемого блока.
- [`os\memory\apr_rmm_realloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6213) — Изменить размер выделения в перемещаемом блоке памяти.
- [`os\memory\gb_alloc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2732)
- [`os\memory\gb_alloc_copy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2759)
- [`os\memory\gb_alloc_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2788)
- [`os\memory\gb_alloc_str_len`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2801)
- [`os\memory\gb_allocation_header`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2815)
- [`os\memory\gb_allocation_header_fill`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2827)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L723)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Блок SDL для освобождения через SDL_free. |
| `rmm`, `entity` | Rmm — владелец выделения; entity здесь является смещением apr_rmm_off_t, возвращённым выделением RMM, а не адресом. |
| `a`, `ptr` | Gb_free передаёт ptr тому средству a, которое выделило блок. Gb_free_all отправляет a запрос на освобождение всех его блоков; поддержка зависит от реализации a. |
| `arena` | Gb_arena_free освобождает память арены через сохранённое backing-средство, если оно задано; внешняя память арены не получает такого владельца автоматически. |
| `fl`, `start`, `size` | Gb_free_list_init инициализирует свободный список fl на внешней памяти start длиной size байтов. |

- [`os\memory\SDL_free`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57383)
- [`os\memory\apr_rmm_free`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6146) — Освободить память, выделенную через `apr_rmm_malloc` или `apr_rmm_calloc`.
- [`os\memory\gb_arena_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2896)
- [`os\memory\gb_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4104)
- [`os\memory\gb_free_all`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4117)
- [`os\memory\gb_free_list_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4159)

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

- [`os\memory\apr_allocator_alloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5044) — Выделить блок памяти через аллокатор.
- [`os\memory\apr_allocator_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5057) — Создать новый аллокатор.
- [`os\memory\apr_allocator_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5069)
- [`os\memory\apr_allocator_free`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5081) — Освободить список блоков памяти, вернув их аллокатору.
- [`os\memory\apr_allocator_max_free_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5094) — Задать порог, при достижении которого аллокатор начинает возвращать блоки системе.
- [`os\memory\apr_allocator_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5107) — Получить mutex, установленный для аллокатора.
- [`os\memory\apr_allocator_mutex_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5119) — Задать mutex для аллокатора.
- [`os\memory\apr_allocator_owner_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5132) — Получить текущего владельца аллокатора.
- [`os\memory\apr_allocator_owner_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5144)
- [`os\memory\apr_pool_abort_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8948) — Получить функцию аварийного завершения, связанную с указанным пулом.
- [`os\memory\apr_pool_abort_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8960) — Задать callback ошибки выделения памяти; он может выполнить очистку и завершить программу.
- [`os\memory\apr_pool_allocator_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8973) — Найти аллокатор пула.
- [`os\memory\apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8985) — Заменить функцию очистки дочернего процесса в ранее зарегистрированной очистке.
- [`os\memory\apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9000) — Выполнить зарегистрированные функции очистки в дочернем процессе после `fork` перед `exec()`: закрыть файлы и другие ресурсы, не сбрасывая буферы ввода-вывода, не ожидая подпроцессы и не освобождая память.
- [`os\memory\apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9011)
- [`os\memory\apr_pool_cleanup_null`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9025) — Выполнить пустую функцию очистки.
- [`os\memory\apr_pool_cleanup_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9037) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\apr_pool_cleanup_run`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9052)
- [`os\memory\apr_pool_clear`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9066) — Очистить всю память пула и выполнить все функции очистки.
- [`os\memory\apr_pool_clear_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9078) — Очистить пул через отладочный вариант `apr_pool_clear`.
- [`os\memory\apr_pool_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9091)
- [`os\memory\apr_pool_create_core`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9104)
- [`os\memory\apr_pool_create_core_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9116)
- [`os\memory\apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9130)
- [`os\memory\apr_pool_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9145) — Создать новый пул.
- [`os\memory\apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9160) — Создать пул через отладочный вариант `apr_pool_create_ex`.
- [`os\memory\apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9176)
- [`os\memory\apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9188) — Создать новый неуправляемый пул.
- [`os\memory\apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9202) — Создать неуправляемый пул через отладочный вариант `apr_pool_create_unmanaged_ex`.
- [`os\memory\apr_pool_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9217)
- [`os\memory\apr_pool_destroy_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9229) — Уничтожить пул через отладочный вариант `apr_pool_destroy`.
- [`os\memory\apr_pool_find`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9242) — Найти пул по выделенному в нём объекту.
- [`os\memory\apr_pool_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9254) — Инициализировать внутренние структуры для работы с пулами.
- [`os\memory\apr_pool_is_ancestor`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9265) — Проверить, является ли пул `a` предком пула `b`.
- [`os\memory\apr_pool_join`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9278) — Обеспечить подпулу то же время жизни, что и у родительского пула.
- [`os\memory\apr_pool_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9291)
- [`os\memory\apr_pool_num_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9318) — Получить текущее число байтов в пуле.
- [`os\memory\apr_pool_parent_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9331) — Получить родительский пул указанного пула.
- [`os\memory\apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9343) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\apr_pool_tag`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9357) — Присвоить пулу имя.
- [`os\memory\apr_pool_terminate`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9370) — Освободить внутренние структуры для работы с пулами.
- [`os\memory\apr_pool_userdata_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9381)
- [`os\memory\apr_pool_userdata_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9395) — Задать данные, связанные с текущим пулом.
- [`os\memory\apr_pool_userdata_setn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9410) — Задать данные, связанные с текущим пулом.
- [`os\memory\gb_arena_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2854)
- [`os\memory\gb_arena_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2866)
- [`os\memory\gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2908)
- [`os\memory\gb_free_list_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4129)
- [`os\memory\gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4141)
- [`os\memory\gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4173)
- [`os\memory\gb_heap_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4187)
- [`os\memory\gb_heap_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4198)
- [`os\memory\gb_pool_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4920)
- [`os\memory\gb_pool_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4932)
- [`os\memory\gb_pool_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4950)
- [`os\memory\gb_pool_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4962)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L174)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L212)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L236)
- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L261)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L274)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L286)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L313)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L327)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L340)

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

| Аргументы | Назначение и применение |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create записывает отображение через newmmap: file — открытый файл, offset и size — смещение и длина в байтах, flag — права отображения, cntxt — пул его описания. Dup создаёт описание new_mmap из old_mmap в пуле p. Mmap_offset возвращает через addr адрес на offset байтов от начала mm. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach записывает новое описание сегмента через m; остальные методы получают существующее m. Reqsize — байты нового сегмента, filename — имя ресурса (NULL у create запрашивает анонимный сегмент), pool — владелец описания, flags — маска APR_SHM_*. Detach отключает присоединённый сегмент, destroy уничтожает созданный, remove удаляет именованный ресурс. |
| `ptr` | Блок, ранее выделенный TLSF: block_size возвращает внутренний размер блока в байтах, который может превышать первоначально запрошенный. |

Tlsf_block_size_min/max без аргументов возвращают пределы размера внутренних блоков.

- [`os\memory\apr_mmap_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7830) — Создать отображение существующего APR-файла в память через `mmap`.
- [`os\memory\apr_mmap_dup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7859) — Скопировать указанное отображение памяти `MMAP`.
- [`os\memory\apr_mmap_offset`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7873) — Сместить указатель в отображённом через `mmap` файле на указанную позицию.
- [`os\memory\apr_shm_attach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10214) — Подключиться к сегменту общей памяти, созданному другим процессом.
- [`os\memory\apr_shm_attach_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10228) — Подключиться к сегменту общей памяти другого процесса с обработкой особенностей платформы.
- [`os\memory\apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10243) — Получить базовый адрес сегмента общей памяти.
- [`os\memory\apr_shm_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10255) — Создать доступный сегмент общей памяти со свойствами по умолчанию.
- [`os\memory\apr_shm_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10270) — Создать доступный сегмент общей памяти с обработкой особенностей платформы.
- [`os\memory\apr_shm_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10298) — Уничтожить сегмент общей памяти и освободить связанную память.
- [`os\memory\apr_shm_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10310) — Отключиться от сегмента общей памяти, не уничтожая его.
- [`os\memory\apr_shm_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10322) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения, но сохранив сам сегмент.
- [`os\memory\apr_shm_size_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10335) — Получить длину сегмента общей памяти в байтах.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L188)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L148)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L154)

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

- [`os\memory\SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54793) — Заменить функции выделения памяти SDL пользовательским набором.
- [`os\memory\SDL_memcmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57845) — Сравнить два буфера памяти.
- [`os\memory\SDL_memcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57859)
- [`os\memory\SDL_memmove`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57873) — Скопировать участки памяти, которые могут перекрываться.
- [`os\memory\SDL_memset`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57887) — Заполнить все байты буфера указанным значением.
- [`os\memory\SDL_memset4`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57901) — Заполнить все 32-битные слова буфера указанным значением.
- [`os\memory\apr_rmm_offset_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6188) — Вычислить смещение выделенного участка в перемещаемой памяти.
- [`os\memory\gb_memcompare`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4332)
- [`os\memory\gb_memcopy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4346)
- [`os\memory\gb_memmove`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4360)
- [`os\memory\gb_memset`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4388)
- [`os\memory\gb_memswap`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4402)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1037)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1051)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1080)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1108)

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

- [`os\memory\SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48683)
- [`os\memory\SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48868) — Получить исходный набор функций управления памятью SDL.
- [`os\memory\apr_rmm_addr_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6081) — Получить физический адрес выделенного участка перемещаемой памяти.
- [`os\memory\apr_rmm_attach`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6094) — Подключиться к перемещаемому блоку памяти, уже управляемому API `apr_rmm`.
- [`os\memory\apr_rmm_detach`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6134) — Отключиться от управляемого блока памяти.
- [`os\memory\apr_rmm_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6159) — Инициализировать перемещаемый блок памяти для управления через API `apr_rmm`.
- [`os\memory\gb_arena_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2884)
- [`os\memory\gb_arena_init_from_memory`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2922)
- [`os\memory\gb_arena_init_sub`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2936)
- [`os\memory\gb_memchr`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4318)
- [`os\memory\gb_memrchr`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4374)
- [`os\memory\gb_virtual_memory`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6381)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1023)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1065)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1094)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os\memory\apr_rmm_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6122) — Уничтожить управляемый блок памяти.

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

- [`os\memory\apr_rmm_overhead_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6201) — Вычислить дополнительный объём памяти, необходимый для `n` выделений.
- [`os\memory\gb_arena_alignment_of`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2841)
- [`os\memory\gb_arena_size_remaining`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2950)
- [`os\memory\gb_resize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5214)
- [`os\memory\gb_resize_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5229)
- [`os\memory\gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6394)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L136)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L299)
- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L166)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Внешняя память для управляющей структуры TLSF: не менее tlsf_size() байтов с выравниванием tlsf_align_size(). Tlsf_create инициализирует структуру на месте; рабочие пулы добавляют отдельно. |
| `tlsf` | Созданный менеджер TLSF. Check возвращает 0 при целостном состоянии. Destroy в поставляемой реализации не освобождает внешнюю память; её владелец завершает использование пулов и освобождает их сам. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L200)
- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L224)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L249)

[Все группы операторов](../operators.ru.md)
