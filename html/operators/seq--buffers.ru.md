# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2513) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L859) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1461) — Очистить всю цепочку bucket.
- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1539) — Создать новую цепочку bucket.
- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1349) — Уничтожить всю цепочку bucket.
- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1428) — Собрать данные цепочки bucket в непрерывный буфер `char*`.
- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1271) — Добавить файл или его фрагмент в конец цепочки bucket.
- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L910)
- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1167) — Разделить цепочку bucket по указанному смещению в байтах от её начала.
- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1441) — Создать в пуле строку с последовательным содержимым цепочки bucket.
- [`seq\brigade_printf`](../../docs/core_catalog/bindings/seq.lm2#L983) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1025) — Записать символ в цепочку bucket.
- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1011) — Записать строку в цепочку bucket.
- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/seq.lm2#L997) — Записать произвольное число строк в цепочку bucket.
- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1370) — Создать цепочку bucket и переместить в неё хвост существующей цепочки.
- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1382) — Переместить bucket из хвоста цепочки `b` в цепочку `a`.
- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1242) — Выделить из цепочки bucket одну строку, завершаемую LF.
- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1416) — Создать `iovec` из элементов `bucket_brigade` и вернуть число использованных элементов.
- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L939) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L924) — Записать список строк в цепочку bucket.
- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L954) — Записать строку в цепочку bucket.
- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L968) — Записать несколько строк в цепочку bucket.

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L866) — Выделить память для bucket.
- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1075) — Получить выровненный размер для запрошенного объёма за вычетом накладных расходов аллокаторов, сохранив границы выделения.
- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L1528) — Создать аллокатор bucket.
- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1339) — Создать аллокатор bucket.
- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1508) — Уничтожить аллокатор bucket.
- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1498) — Сообщить, что bucket не поддерживает копирование.
- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1466) — Выполнить пустой обработчик уничтожения bucket, которому не нужна специальная очистка.
- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1513) — Создать bucket конца потока.
- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1354) — Преобразовать переданный bucket в `EOS`.
- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1126)
- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L878) — Включить или выключить отображение памяти для bucket типа `FILE`; по умолчанию оно включено.
- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1257)
- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1518) — Создать bucket для сброса буфера.
- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1359) — Преобразовать переданный bucket в `FLUSH`.
- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1451) — Освободить память, выделенную через `apr_bucket_alloc()`.
- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1179) — Создать bucket со ссылкой на долгоживущие данные.
- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1197) — Установить в переданном bucket ссылку на долгоживущие данные.
- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1154) — Создать bucket со ссылкой на память, отображённую через `mmap()`.
- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1229) — Установить в переданном bucket ссылку на файл, отображённый через `MMAP`.
- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1637) — Создать bucket со ссылкой на канал.
- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1393) — Установить в переданном bucket ссылку на канал.
- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1482) — Вернуть `APR_SUCCESS`, поскольку этому bucket не нужны действия при `setaside()`.
- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1487) — Сообщить, что bucket не поддерживает `setaside`.
- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1324) — Скопировать bucket со счётчиком ссылок, увеличив счётчик.
- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1471)
- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1216)
- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1037) — Разделить bucket на два в указанной позиции и скорректировать счётчик ссылок на данные.
- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1329) — Скопировать простой bucket.
- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1042) — Разделить простой bucket на два в указанной позиции.
- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1648) — Создать bucket со ссылкой на сокет.
- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1404) — Установить в переданном bucket ссылку на сокет.
- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1064) — Сообщить, что bucket не поддерживает разделение.
- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1184) — Создать bucket со ссылкой на данные в стеке.
- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1202) — Установить в переданном bucket ссылку на данные в стеке.

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L3954)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
