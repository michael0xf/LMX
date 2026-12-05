# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\apr_brigade_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2939) — Очистить всю цепочку bucket.
- [`seq\apr_brigade_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2951) — Создать новую цепочку bucket.
- [`seq\apr_brigade_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2964) — Уничтожить всю цепочку bucket.
- [`seq\apr_brigade_flatten`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2976) — Собрать данные цепочки bucket в непрерывный буфер `char*`.
- [`seq\apr_brigade_insert_file`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2990) — Добавить файл или его фрагмент в конец цепочки bucket.
- [`seq\apr_brigade_length`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3006)
- [`seq\apr_brigade_partition`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3020) — Разделить цепочку bucket по указанному смещению в байтах от её начала.
- [`seq\apr_brigade_pflatten`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3034) — Создать в пуле строку с последовательным содержимым цепочки bucket.
- [`seq\apr_brigade_printf`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3049) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\apr_brigade_putc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3065) — Записать символ в цепочку bucket.
- [`seq\apr_brigade_puts`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3080) — Записать строку в цепочку bucket.
- [`seq\apr_brigade_putstrs`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3095) — Записать произвольное число строк в цепочку bucket.
- [`seq\apr_brigade_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3110) — Создать цепочку bucket и переместить в неё хвост существующей цепочки.
- [`seq\apr_brigade_split_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3123) — Переместить bucket из хвоста цепочки `b` в цепочку `a`.
- [`seq\apr_brigade_split_line`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3137) — Выделить из цепочки bucket одну строку, завершаемую LF.
- [`seq\apr_brigade_to_iovec`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3152) — Создать `iovec` из элементов `bucket_brigade` и вернуть число использованных элементов.
- [`seq\apr_brigade_vprintf`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3166) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\apr_brigade_vputstrs`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3182) — Записать список строк в цепочку bucket.
- [`seq\apr_brigade_write`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3197) — Записать строку в цепочку bucket.
- [`seq\apr_brigade_writev`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3213) — Записать несколько строк в цепочку bucket.

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\apr_bucket_alloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3229) — Выделить память для bucket.
- [`seq\apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3242) — Получить выровненный размер для запрошенного объёма за вычетом накладных расходов аллокаторов, сохранив границы выделения.
- [`seq\apr_bucket_alloc_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3255) — Создать аллокатор bucket.
- [`seq\apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3267) — Создать аллокатор bucket.
- [`seq\apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3279) — Уничтожить аллокатор bucket.
- [`seq\apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3291) — Сообщить, что bucket не поддерживает копирование.
- [`seq\apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3304) — Выполнить пустой обработчик уничтожения bucket, которому не нужна специальная очистка.
- [`seq\apr_bucket_eos_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3316) — Создать bucket конца потока.
- [`seq\apr_bucket_eos_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3328) — Преобразовать переданный bucket в `EOS`.
- [`seq\apr_bucket_file_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3340)
- [`seq\apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3356) — Включить или выключить отображение памяти для bucket типа `FILE`; по умолчанию оно включено.
- [`seq\apr_bucket_file_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3369)
- [`seq\apr_bucket_flush_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3398) — Создать bucket для сброса буфера.
- [`seq\apr_bucket_flush_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3410) — Преобразовать переданный bucket в `FLUSH`.
- [`seq\apr_bucket_free`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3422) — Освободить память, выделенную через `apr_bucket_alloc()`.
- [`seq\apr_bucket_immortal_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3464) — Создать bucket со ссылкой на долгоживущие данные.
- [`seq\apr_bucket_immortal_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3478) — Установить в переданном bucket ссылку на долгоживущие данные.
- [`seq\apr_bucket_mmap_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3492) — Создать bucket со ссылкой на память, отображённую через `mmap()`.
- [`seq\apr_bucket_mmap_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3507) — Установить в переданном bucket ссылку на файл, отображённый через `MMAP`.
- [`seq\apr_bucket_pipe_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3522) — Создать bucket со ссылкой на канал.
- [`seq\apr_bucket_pipe_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3535) — Установить в переданном bucket ссылку на канал.
- [`seq\apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3578) — Вернуть `APR_SUCCESS`, поскольку этому bucket не нужны действия при `setaside()`.
- [`seq\apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3591) — Сообщить, что bucket не поддерживает `setaside`.
- [`seq\apr_bucket_shared_copy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3604) — Скопировать bucket со счётчиком ссылок, увеличив счётчик.
- [`seq\apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3617)
- [`seq\apr_bucket_shared_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3629)
- [`seq\apr_bucket_shared_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3644) — Разделить bucket на два в указанной позиции и скорректировать счётчик ссылок на данные.
- [`seq\apr_bucket_simple_copy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3657) — Скопировать простой bucket.
- [`seq\apr_bucket_simple_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3670) — Разделить простой bucket на два в указанной позиции.
- [`seq\apr_bucket_socket_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3683) — Создать bucket со ссылкой на сокет.
- [`seq\apr_bucket_socket_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3696) — Установить в переданном bucket ссылку на сокет.
- [`seq\apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3709) — Сообщить, что bucket не поддерживает разделение.
- [`seq\apr_bucket_transient_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3722) — Создать bucket со ссылкой на данные в стеке.
- [`seq\apr_bucket_transient_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3736) — Установить в переданном bucket ссылку на данные в стеке.

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/base_klib.lm3#L1307)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
