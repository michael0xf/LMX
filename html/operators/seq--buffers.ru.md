# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2782) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L956) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L9612) — Очистить всю цепочку bucket.
- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L9613) — Создать новую цепочку bucket.
- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9614) — Уничтожить всю цепочку bucket.
- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L9615) — Собрать данные цепочки bucket в непрерывный буфер `char*`.
- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L9616) — Добавить файл или его фрагмент в конец цепочки bucket.
- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L9617)
- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L9618) — Разделить цепочку bucket по указанному смещению в байтах от её начала.
- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L9619) — Создать в пуле строку с последовательным содержимым цепочки bucket.
- [`seq\brigade_printf`](../../docs/core_catalog/bindings/seq.lm2#L9620) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L9621) — Записать символ в цепочку bucket.
- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L9622) — Записать строку в цепочку bucket.
- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/seq.lm2#L9623) — Записать произвольное число строк в цепочку bucket.
- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L9624) — Создать цепочку bucket и переместить в неё хвост существующей цепочки.
- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L9625) — Переместить bucket из хвоста цепочки `b` в цепочку `a`.
- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L9626) — Выделить из цепочки bucket одну строку, завершаемую LF.
- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L9627) — Создать `iovec` из элементов `bucket_brigade` и вернуть число использованных элементов.
- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L9628) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L9629) — Записать список строк в цепочку bucket.
- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L9630) — Записать строку в цепочку bucket.
- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L9631) — Записать несколько строк в цепочку bucket.

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L9634) — Выделить память для bucket.
- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L9635) — Получить выровненный размер для запрошенного объёма за вычетом накладных расходов аллокаторов, сохранив границы выделения.
- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L9636) — Создать аллокатор bucket.
- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L9637) — Создать аллокатор bucket.
- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9638) — Уничтожить аллокатор bucket.
- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L9639) — Сообщить, что bucket не поддерживает копирование.
- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L9640) — Выполнить пустой обработчик уничтожения bucket, которому не нужна специальная очистка.
- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L9641) — Создать bucket конца потока.
- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L9642) — Преобразовать переданный bucket в `EOS`.
- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L9643)
- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L9644) — Включить или выключить отображение памяти для bucket типа `FILE`; по умолчанию оно включено.
- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L9645)
- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L9647) — Создать bucket для сброса буфера.
- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L9648) — Преобразовать переданный bucket в `FLUSH`.
- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L9649) — Освободить память, выделенную через `apr_bucket_alloc()`.
- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L9652) — Создать bucket со ссылкой на долгоживущие данные.
- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L9653) — Установить в переданном bucket ссылку на долгоживущие данные.
- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L9654) — Создать bucket со ссылкой на память, отображённую через `mmap()`.
- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L9655) — Установить в переданном bucket ссылку на файл, отображённый через `MMAP`.
- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L9656) — Создать bucket со ссылкой на канал.
- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L9657) — Установить в переданном bucket ссылку на канал.
- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L9660) — Вернуть `APR_SUCCESS`, поскольку этому bucket не нужны действия при `setaside()`.
- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L9661) — Сообщить, что bucket не поддерживает `setaside`.
- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L9662) — Скопировать bucket со счётчиком ссылок, увеличив счётчик.
- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9663)
- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L9664)
- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L9665) — Разделить bucket на два в указанной позиции и скорректировать счётчик ссылок на данные.
- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L9666) — Скопировать простой bucket.
- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L9667) — Разделить простой bucket на два в указанной позиции.
- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L9668) — Создать bucket со ссылкой на сокет.
- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L9669) — Установить в переданном bucket ссылку на сокет.
- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L9670) — Сообщить, что bucket не поддерживает разделение.
- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L9671) — Создать bucket со ссылкой на данные в стеке.
- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L9672) — Установить в переданном bucket ссылку на данные в стеке.

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L9848)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
