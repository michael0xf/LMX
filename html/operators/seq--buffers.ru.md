# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

- `seq\apr_brigade_cleanup` — Очистить всю цепочку bucket.
- `seq\apr_brigade_create` — Создать новую цепочку bucket.
- `seq\apr_brigade_destroy` — Уничтожить всю цепочку bucket.
- `seq\apr_brigade_flatten` — Собрать данные цепочки bucket в непрерывный буфер `char*`.
- `seq\apr_brigade_insert_file` — Добавить файл или его фрагмент в конец цепочки bucket.
- `seq\apr_brigade_length`
- `seq\apr_brigade_partition` — Разделить цепочку bucket по указанному смещению в байтах от её начала.
- `seq\apr_brigade_pflatten` — Создать в пуле строку с последовательным содержимым цепочки bucket.
- `seq\apr_brigade_printf` — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- `seq\apr_brigade_putc` — Записать символ в цепочку bucket.
- `seq\apr_brigade_puts` — Записать строку в цепочку bucket.
- `seq\apr_brigade_putstrs` — Записать произвольное число строк в цепочку bucket.
- `seq\apr_brigade_split` — Создать цепочку bucket и переместить в неё хвост существующей цепочки.
- `seq\apr_brigade_split_ex` — Переместить bucket из хвоста цепочки `b` в цепочку `a`.
- `seq\apr_brigade_split_line` — Выделить из цепочки bucket одну строку, завершаемую LF.
- `seq\apr_brigade_to_iovec` — Создать `iovec` из элементов `bucket_brigade` и вернуть число использованных элементов.
- `seq\apr_brigade_vprintf` — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- `seq\apr_brigade_vputstrs` — Записать список строк в цепочку bucket.
- `seq\apr_brigade_write` — Записать строку в цепочку bucket.
- `seq\apr_brigade_writev` — Записать несколько строк в цепочку bucket.

### Типы и операции блоков

- `seq\apr_bucket_alloc` — Выделить память для bucket.
- `seq\apr_bucket_alloc_aligned_floor` — Получить выровненный размер для запрошенного объёма за вычетом накладных расходов аллокаторов, сохранив границы выделения.
- `seq\apr_bucket_alloc_create` — Создать аллокатор bucket.
- `seq\apr_bucket_alloc_create_ex` — Создать аллокатор bucket.
- `seq\apr_bucket_alloc_destroy` — Уничтожить аллокатор bucket.
- `seq\apr_bucket_copy_notimpl` — Сообщить, что bucket не поддерживает копирование.
- `seq\apr_bucket_destroy_noop` — Выполнить пустой обработчик уничтожения bucket, которому не нужна специальная очистка.
- `seq\apr_bucket_eos_create` — Создать bucket конца потока.
- `seq\apr_bucket_eos_make` — Преобразовать переданный bucket в `EOS`.
- `seq\apr_bucket_file_create`
- `seq\apr_bucket_file_enable_mmap` — Включить или выключить отображение памяти для bucket типа `FILE`; по умолчанию оно включено.
- `seq\apr_bucket_file_make`
- `seq\apr_bucket_flush_create` — Создать bucket для сброса буфера.
- `seq\apr_bucket_flush_make` — Преобразовать переданный bucket в `FLUSH`.
- `seq\apr_bucket_free` — Освободить память, выделенную через `apr_bucket_alloc()`.
- `seq\apr_bucket_immortal_create` — Создать bucket со ссылкой на долгоживущие данные.
- `seq\apr_bucket_immortal_make` — Установить в переданном bucket ссылку на долгоживущие данные.
- `seq\apr_bucket_mmap_create` — Создать bucket со ссылкой на память, отображённую через `mmap()`.
- `seq\apr_bucket_mmap_make` — Установить в переданном bucket ссылку на файл, отображённый через `MMAP`.
- `seq\apr_bucket_pipe_create` — Создать bucket со ссылкой на канал.
- `seq\apr_bucket_pipe_make` — Установить в переданном bucket ссылку на канал.
- `seq\apr_bucket_setaside_noop` — Вернуть `APR_SUCCESS`, поскольку этому bucket не нужны действия при `setaside()`.
- `seq\apr_bucket_setaside_notimpl` — Сообщить, что bucket не поддерживает `setaside`.
- `seq\apr_bucket_shared_copy` — Скопировать bucket со счётчиком ссылок, увеличив счётчик.
- `seq\apr_bucket_shared_destroy`
- `seq\apr_bucket_shared_make`
- `seq\apr_bucket_shared_split` — Разделить bucket на два в указанной позиции и скорректировать счётчик ссылок на данные.
- `seq\apr_bucket_simple_copy` — Скопировать простой bucket.
- `seq\apr_bucket_simple_split` — Разделить простой bucket на два в указанной позиции.
- `seq\apr_bucket_socket_create` — Создать bucket со ссылкой на сокет.
- `seq\apr_bucket_socket_make` — Установить в переданном bucket ссылку на сокет.
- `seq\apr_bucket_split_notimpl` — Сообщить, что bucket не поддерживает разделение.
- `seq\apr_bucket_transient_create` — Создать bucket со ссылкой на данные в стеке.
- `seq\apr_bucket_transient_make` — Установить в переданном bucket ссылку на данные в стеке.

### Численный помощник

- `seq\kf_gammap`

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
