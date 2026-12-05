# Память

Память — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 и TLSF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\memory`.

Размер запрашиваемой памяти и её выравнивание задаются до выделения. Возвращённый блок используют в пределах выделенного диапазона и освобождают тем же механизмом, который его создал. Пулы и отображения добавляют свои правила времени жизни.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5509) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5686) | Память, строки, контейнеры, файлы и системные службы. |
| TLSF | [Справка](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6875) | Быстрое выделение и освобождение памяти в заранее заданных пулах. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L4007) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L5274) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6560) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L7212) — Получить число выделений памяти, которая ещё не освобождена.
- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L7273) — Удалить отображение файла в память через `mmap`.
- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L7339) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения к нему.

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

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L7215) — Выделить память с указанным выравниванием.
- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L7216) — Освободить память, выделенную через `SDL_aligned_alloc()`.
- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L7225) — Получить фактически выделяемый объём памяти для заданного размера с учётом заголовка и выравнивания.
- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L7218)
- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L7220)
- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L7307)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L7346)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L7359)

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

- [`os\memory\calloc`](../../docs/core_catalog/bindings/os.lm2#L7244) — Выделить массив, заполненный нулями.
- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L7261)
- [`os\memory\realloc`](../../docs/core_catalog/bindings/os.lm2#L7320) — Изменить размер выделенной памяти.
- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L7276) — Выделить блок памяти из пула.
- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L7277) — Выделить память через отладочный вариант `apr_palloc`.
- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L7278)
- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L7279) — Выделить обнулённую память через отладочный вариант `apr_pcalloc`.
- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L7325) — Выделить память из перемещаемого блока и заполнить нулями.
- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L7330) — Выделить память из перемещаемого блока.
- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L7333) — Изменить размер выделения в перемещаемом блоке памяти.
- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L7217)
- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L7219)
- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L7221)
- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L7222)
- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L7223)
- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L7224)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L7253)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Блок SDL для освобождения через SDL_free. |
| `rmm`, `entity` | Rmm — владелец выделения; entity здесь является смещением apr_rmm_off_t, возвращённым выделением RMM, а не адресом. |
| `a`, `ptr` | Gb_free передаёт ptr тому средству a, которое выделило блок. Gb_free_all отправляет a запрос на освобождение всех его блоков; поддержка зависит от реализации a. |
| `arena` | Gb_arena_free освобождает память арены через сохранённое backing-средство, если оно задано; внешняя память арены не получает такого владельца автоматически. |
| `fl`, `start`, `size` | Gb_free_list_init инициализирует свободный список fl на внешней памяти start длиной size байтов. |

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L6867)
- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L7328) — Освободить память, выделенную через `apr_rmm_malloc` или `apr_rmm_calloc`.
- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L7239)
- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L7245)
- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L7246)
- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L7249)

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

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L7226) — Выделить блок памяти через аллокатор.
- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L7227) — Создать новый аллокатор.
- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L7228)
- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L7229) — Освободить список блоков памяти, вернув их аллокатору.
- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L7230) — Задать порог, при достижении которого аллокатор начинает возвращать блоки системе.
- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L7231) — Получить mutex, установленный для аллокатора.
- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L7232) — Задать mutex для аллокатора.
- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L7233) — Получить текущего владельца аллокатора.
- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L7234)
- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L7280) — Получить функцию аварийного завершения, связанную с указанным пулом.
- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L7281) — Задать callback ошибки выделения памяти; он может выполнить очистку и завершить программу.
- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L7283) — Найти аллокатор пула.
- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L7285) — Заменить функцию очистки дочернего процесса в ранее зарегистрированной очистке.
- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L7286) — Выполнить зарегистрированные функции очистки в дочернем процессе после `fork` перед `exec()`: закрыть файлы и другие ресурсы, не сбрасывая буферы ввода-вывода, не ожидая подпроцессы и не освобождая память.
- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L7287)
- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L7288) — Выполнить пустую функцию очистки.
- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L7289) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L7290)
- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L7291) — Очистить всю память пула и выполнить все функции очистки.
- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L7292) — Очистить пул через отладочный вариант `apr_pool_clear`.
- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L7293)
- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L7294)
- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L7295)
- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L7296)
- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L7297) — Создать новый пул.
- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L7298) — Создать пул через отладочный вариант `apr_pool_create_ex`.
- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L7299)
- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L7300) — Создать новый неуправляемый пул.
- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L7301) — Создать неуправляемый пул через отладочный вариант `apr_pool_create_unmanaged_ex`.
- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L7302)
- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L7303) — Уничтожить пул через отладочный вариант `apr_pool_destroy`.
- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L7304) — Найти пул по выделенному в нём объекту.
- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L7308) — Инициализировать внутренние структуры для работы с пулами.
- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L7309) — Проверить, является ли пул `a` предком пула `b`.
- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L7310) — Обеспечить подпулу то же время жизни, что и у родительского пула.
- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L7311)
- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L7312) — Получить текущее число байтов в пуле.
- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L7313) — Получить родительский пул указанного пула.
- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L7314) — Зарегистрировать функцию для вызова при очистке или уничтожении пула.
- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L7315) — Присвоить пулу имя.
- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L7316) — Освободить внутренние структуры для работы с пулами.
- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L7317)
- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L7318) — Задать данные, связанные с текущим пулом.
- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L7319) — Задать данные, связанные с текущим пулом.
- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L7236)
- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L7237)
- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L7240)
- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L7247)
- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L7248)
- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L7250)
- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L7251)
- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L7252)
- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L7282)
- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L7284)
- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L7305)
- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L7306)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L7344)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L7351)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L7353)
- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L7355)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L7356)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L7357)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L7360)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L7361)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L7363)

<a id="purpose-mapping"></a>
## Отображение и защита памяти

Отображение связывает диапазон памяти с ресурсом, а защита задаёт допустимые обращения к диапазону.

| Аргументы | Назначение и применение |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create записывает отображение через newmmap: file — открытый файл, offset и size — смещение и длина в байтах, flag — права отображения, cntxt — пул его описания. Dup создаёт описание new_mmap из old_mmap в пуле p. Mmap_offset возвращает через addr адрес на offset байтов от начала mm. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach записывает новое описание сегмента через m; остальные методы получают существующее m. Reqsize — байты нового сегмента, filename — имя ресурса (NULL у create запрашивает анонимный сегмент), pool — владелец описания, flags — маска APR_SHM_*. Detach отключает присоединённый сегмент, destroy уничтожает созданный, remove удаляет именованный ресурс. |
| `ptr` | Блок, ранее выделенный TLSF: block_size возвращает внутренний размер блока в байтах, который может превышать первоначально запрошенный. |

Tlsf_block_size_min/max без аргументов возвращают пределы размера внутренних блоков.

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L7272) — Создать отображение существующего APR-файла в память через `mmap`.
- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L7274) — Скопировать указанное отображение памяти `MMAP`.
- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L7275) — Сместить указатель в отображённом через `mmap` файле на указанную позицию.
- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L7334) — Подключиться к сегменту общей памяти, созданному другим процессом.
- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L7335) — Подключиться к сегменту общей памяти другого процесса с обработкой особенностей платформы.
- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L7336) — Получить базовый адрес сегмента общей памяти.
- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L7337) — Создать доступный сегмент общей памяти со свойствами по умолчанию.
- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L7338) — Создать доступный сегмент общей памяти с обработкой особенностей платформы.
- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L7340) — Уничтожить сегмент общей памяти и освободить связанную память.
- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L7341) — Отключиться от сегмента общей памяти, не уничтожая его.
- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L7342) — Удалить именованный ресурс сегмента общей памяти, запретив новые подключения, но сохранив сам сегмент.
- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L7343) — Получить длину сегмента общей памяти в байтах.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L7347)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L7348)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L7349)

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

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L7214) — Заменить функции выделения памяти SDL пользовательским набором.
- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L7263) — Сравнить два буфера памяти.
- [`os\memory\memcpy`](../../docs/core_catalog/bindings/os.lm2#L7266)
- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/os.lm2#L6871) — Скопировать участки памяти, которые могут перекрываться.
- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/os.lm2#L6872) — Заполнить все байты буфера указанным значением.
- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L7270) — Заполнить все 32-битные слова буфера указанным значением.
- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L7331) — Вычислить смещение выделенного участка в перемещаемой памяти.
- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L7264)
- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L7265)
- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L7267)
- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L7269)
- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L7271)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L7255)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L7256)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L7258)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L7260)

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

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L7211)
- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L7213) — Получить исходный набор функций управления памятью SDL.
- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L7323) — Получить физический адрес выделенного участка перемещаемой памяти.
- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L7324) — Подключиться к перемещаемому блоку памяти, уже управляемому API `apr_rmm`.
- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L7327) — Отключиться от управляемого блока памяти.
- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L7329) — Инициализировать перемещаемый блок памяти для управления через API `apr_rmm`.
- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L7238)
- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L7241)
- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L7242)
- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L7262)
- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L7268)
- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L7364)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L7254)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L7257)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L7259)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

| Аргументы | Назначение и применение |
| --- | --- |
| `rmm` | Менеджер APR RMM, который уничтожается вместе со служебной структурой управления перемещаемой областью; внешний буфер остаётся ответственностью его владельца. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L7326) — Уничтожить управляемый блок памяти.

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

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L7332) — Вычислить дополнительный объём памяти, необходимый для `n` выделений.
- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L7235)
- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L7243)
- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L7321)
- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L7322)
- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L7365)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L7345)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L7358)
- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L7362)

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
            return: os\memory\tlsf_align_size()
```

Условия примера:

- Используемая реализация задаёт выравнивание 4 для 32-битного профиля и 8 для 64-битного. Переносимая проверка принимает ровно эти два значения; проверка конкретного ABI может дополнительно требовать значение своей целевой платформы.

В проверке примера ожидается: `8`.

[Пример на LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L42) · [Тест на LMX](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L55)


### Пулы и распределение блоков

Пул объединяет память под общим временем жизни или распределяет блоки из предоставленной области.

| Аргументы | Назначение и применение |
| --- | --- |
| `mem` | Внешняя память для управляющей структуры TLSF: не менее tlsf_size() байтов с выравниванием tlsf_align_size(). Tlsf_create инициализирует структуру на месте; рабочие пулы добавляют отдельно. |
| `tlsf` | Созданный менеджер TLSF. Check возвращает 0 при целостном состоянии. Destroy в поставляемой реализации не освобождает внешнюю память; её владелец завершает использование пулов и освобождает их сам. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L7350)
- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L7352)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L7354)

[Все группы операторов](../operators.ru.md)
