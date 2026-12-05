# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_klib.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

- [`seq\apr_brigade_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L152) — Очистить всю цепочку bucket.
- [`seq\apr_brigade_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L153) — Создать новую цепочку bucket.
- [`seq\apr_brigade_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L154) — Уничтожить всю цепочку bucket.
- [`seq\apr_brigade_flatten`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L155) — Собрать данные цепочки bucket в непрерывный буфер `char*`.
- [`seq\apr_brigade_insert_file`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L157) — Добавить файл или его фрагмент в конец цепочки bucket.
- [`seq\apr_brigade_length`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L158)
- [`seq\apr_brigade_partition`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L159) — Разделить цепочку bucket по указанному смещению в байтах от её начала.
- [`seq\apr_brigade_pflatten`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L160) — Создать в пуле строку с последовательным содержимым цепочки bucket.
- [`seq\apr_brigade_printf`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L161) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\apr_brigade_putc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L162) — Записать символ в цепочку bucket.
- [`seq\apr_brigade_puts`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L163) — Записать строку в цепочку bucket.
- [`seq\apr_brigade_putstrs`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L164) — Записать произвольное число строк в цепочку bucket.
- [`seq\apr_brigade_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L165) — Создать цепочку bucket и переместить в неё хвост существующей цепочки.
- [`seq\apr_brigade_split_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L166) — Переместить bucket из хвоста цепочки `b` в цепочку `a`.
- [`seq\apr_brigade_split_line`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L167) — Выделить из цепочки bucket одну строку, завершаемую LF.
- [`seq\apr_brigade_to_iovec`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L168) — Создать `iovec` из элементов `bucket_brigade` и вернуть число использованных элементов.
- [`seq\apr_brigade_vprintf`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L169) — Отформатировать строку как в `printf` и добавить её в конец цепочки bucket.
- [`seq\apr_brigade_vputstrs`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L170) — Записать список строк в цепочку bucket.
- [`seq\apr_brigade_write`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L171) — Записать строку в цепочку bucket.
- [`seq\apr_brigade_writev`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L172) — Записать несколько строк в цепочку bucket.
- [`seq\apr_bucket_alloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L173) — Выделить память для bucket.
- [`seq\apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L174) — Получить выровненный размер для запрошенного объёма за вычетом накладных расходов аллокаторов, сохранив границы выделения.
- [`seq\apr_bucket_alloc_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L175) — Создать аллокатор bucket.
- [`seq\apr_bucket_alloc_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L176) — Создать аллокатор bucket.
- [`seq\apr_bucket_alloc_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L177) — Уничтожить аллокатор bucket.
- [`seq\apr_bucket_copy_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L179) — Сообщить, что bucket не поддерживает копирование.
- [`seq\apr_bucket_destroy_noop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L182) — Выполнить пустой обработчик уничтожения bucket, которому не нужна специальная очистка.
- [`seq\apr_bucket_eos_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L183) — Создать bucket конца потока.
- [`seq\apr_bucket_eos_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L184) — Преобразовать переданный bucket в `EOS`.
- [`seq\apr_bucket_file_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L185)
- [`seq\apr_bucket_file_enable_mmap`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L186) — Включить или выключить отображение памяти для bucket типа `FILE`; по умолчанию оно включено.
- [`seq\apr_bucket_file_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L187)
- [`seq\apr_bucket_flush_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L189) — Создать bucket для сброса буфера.
- [`seq\apr_bucket_flush_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L190) — Преобразовать переданный bucket в `FLUSH`.
- [`seq\apr_bucket_free`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L191) — Освободить память, выделенную через `apr_bucket_alloc()`.
- [`seq\apr_bucket_immortal_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L194) — Создать bucket со ссылкой на долгоживущие данные.
- [`seq\apr_bucket_immortal_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L195) — Установить в переданном bucket ссылку на долгоживущие данные.
- [`seq\apr_bucket_mmap_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L196) — Создать bucket со ссылкой на память, отображённую через `mmap()`.
- [`seq\apr_bucket_mmap_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L197) — Установить в переданном bucket ссылку на файл, отображённый через `MMAP`.
- [`seq\apr_bucket_pipe_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L198) — Создать bucket со ссылкой на канал.
- [`seq\apr_bucket_pipe_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L199) — Установить в переданном bucket ссылку на канал.
- [`seq\apr_bucket_setaside_noop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L204) — Вернуть `APR_SUCCESS`, поскольку этому bucket не нужны действия при `setaside()`.
- [`seq\apr_bucket_setaside_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L205) — Сообщить, что bucket не поддерживает `setaside`.
- [`seq\apr_bucket_shared_copy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L206) — Скопировать bucket со счётчиком ссылок, увеличив счётчик.
- [`seq\apr_bucket_shared_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L207)
- [`seq\apr_bucket_shared_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L208)
- [`seq\apr_bucket_shared_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L209) — Разделить bucket на два в указанной позиции и скорректировать счётчик ссылок на данные.
- [`seq\apr_bucket_simple_copy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L210) — Скопировать простой bucket.
- [`seq\apr_bucket_simple_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L211) — Разделить простой bucket на два в указанной позиции.
- [`seq\apr_bucket_socket_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L212) — Создать bucket со ссылкой на сокет.
- [`seq\apr_bucket_socket_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L213) — Установить в переданном bucket ссылку на сокет.
- [`seq\apr_bucket_split_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L215) — Сообщить, что bucket не поддерживает разделение.
- [`seq\apr_bucket_transient_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L216) — Создать bucket со ссылкой на данные в стеке.
- [`seq\apr_bucket_transient_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L217) — Установить в переданном bucket ссылку на данные в стеке.
- [`seq\kf_gammap`](../../docs/core_catalog/catalog/base_klib.lmx#L325)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
