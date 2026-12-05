# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

evbuffer хранит последовательность байтов, а bufferevent связывает входной и выходной буферы с событиями обмена. Вход потребляют из буфера, выход добавляют в очередь; пороги и ограничения скорости управляют объёмом ожидающей работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-buffers"></a>
## Буферы и потоковый ввод-вывод

### Пороги и ограничения скорости

Порог определяет момент уведомления, а ограничение скорости — допустимый объём передачи за интервал.

- `net\event\bufferevent_add_to_rate_limit_group`
- `net\event\bufferevent_decrement_read_limit`
- `net\event\bufferevent_decrement_write_limit`
- `net\event\bufferevent_get_read_limit` — Получить текущий размер корзины чтения или записи для `bufferevent`.
- `net\event\bufferevent_get_token_bucket_cfg`
- `net\event\bufferevent_get_write_limit`
- `net\event\bufferevent_getwatermark` — Получить пороги заполнения для событий чтения или записи.
- `net\event\bufferevent_rate_limit_group_decrement_read`
- `net\event\bufferevent_rate_limit_group_decrement_write`
- `net\event\bufferevent_rate_limit_group_free` — Освободить группу ограничения скорости.
- `net\event\bufferevent_rate_limit_group_get_read_limit` — Получить размер корзины чтения или записи группы ограничения скорости `bufferevent`.
- `net\event\bufferevent_rate_limit_group_get_totals` — Получить суммарное число прочитанных и записанных байтов группы.
- `net\event\bufferevent_rate_limit_group_get_write_limit`
- `net\event\bufferevent_rate_limit_group_new` — Создать группу ограничения скорости для `bufferevent`.
- `net\event\bufferevent_rate_limit_group_reset_totals` — Сбросить суммарные счётчики прочитанных и записанных байтов группы.
- `net\event\bufferevent_rate_limit_group_set_cfg` — Изменить параметры ограничения скорости для группы.
- `net\event\bufferevent_rate_limit_group_set_min_share` — Изменить минимальный квант чтения или записи, выделяемый одному `bufferevent` в группе за один раз.
- `net\event\bufferevent_remove_from_rate_limit_group` — Удалить `bev` из текущей группы ограничения скорости, если он в ней состоит.
- `net\event\bufferevent_set_rate_limit` — Задать ограничение скорости `bufferevent` `bev` по конфигурации `cfg`.
- `net\event\bufferevent_setwatermark` — Задать пороги для событий чтения и записи.
- `net\event\ev_token_bucket_cfg_free` — Освободить всё хранилище, удерживаемое `cfg`.
- `net\event\ev_token_bucket_cfg_new` — Создать и инициализировать объект настройки ограничения скорости `bufferevent`.

### Буферизированный обмен

Входной и выходной буферы обслуживаются через события готовности и callback.

- `net\event\bufferevent_base_set` — Назначить `bufferevent` определённой `event_base`.
- `net\event\bufferevent_decref` — Уменьшить счётчик ссылок `bufferevent` вручную.
- `net\event\bufferevent_disable`
- `net\event\bufferevent_enable`
- `net\event\bufferevent_filter_new` — Создать фильтрующий `bufferevent` поверх существующего.
- `net\event\bufferevent_flush` — Потребовать от `bufferevent` подготовить дополнительные данные, если возможно.
- `net\event\bufferevent_free` — Освободить хранилище структуры `bufferevent`.
- `net\event\bufferevent_get_base`
- `net\event\bufferevent_get_enabled`
- `net\event\bufferevent_get_input`
- `net\event\bufferevent_get_max_single_read` — Получить текущий предел размера одной операции чтения.
- `net\event\bufferevent_get_max_single_write` — Получить текущий предел размера одной операции записи.
- `net\event\bufferevent_get_max_to_read`
- `net\event\bufferevent_get_max_to_write`
- `net\event\bufferevent_get_openssl_error`
- `net\event\bufferevent_get_output`
- `net\event\bufferevent_get_priority`
- `net\event\bufferevent_get_underlying`
- `net\event\bufferevent_getcb` — Получить callback объекта `bufferevent`.
- `net\event\bufferevent_getfd`
- `net\event\bufferevent_incref` — Увеличить счётчик ссылок `bufferevent` вручную, например для ссылки, о которой Libevent не знает.
- `net\event\bufferevent_lock` — Захватить блокировку `bufferevent`.
- `net\event\bufferevent_new`
- `net\event\bufferevent_openssl_filter_new` — Создать SSL `bufferevent` для передачи данных через другой `bufferevent`.
- `net\event\bufferevent_openssl_get_allow_dirty_shutdown` — Настроить сообщения о некорректном завершении SSL.
- `net\event\bufferevent_openssl_get_ssl`
- `net\event\bufferevent_openssl_set_allow_dirty_shutdown`
- `net\event\bufferevent_openssl_socket_new` — Создать SSL `bufferevent` для передачи данных через `SSL *` на сокете.
- `net\event\bufferevent_pair_get_partner` — Для одного `bufferevent` из `bufferevent_pair_new()` получить второй, если он ещё существует.
- `net\event\bufferevent_pair_new` — Создать пару связанных `bufferevent`.
- `net\event\bufferevent_priority_set` — Назначить приоритет `bufferevent`.
- `net\event\bufferevent_read` — Прочитать данные из буфера `bufferevent`.
- `net\event\bufferevent_read_buffer` — Прочитать данные из буфера `bufferevent` в `evbuffer`.
- `net\event\bufferevent_set_max_single_read` — Задать предел размера одной операции чтения.
- `net\event\bufferevent_set_max_single_write` — Задать предел размера одной операции записи.
- `net\event\bufferevent_set_timeouts` — Задать тайм-ауты чтения и записи `bufferevent`.
- `net\event\bufferevent_setcb` — Заменить callback объекта `bufferevent`.
- `net\event\bufferevent_setfd` — Заменить файловый дескриптор, с которым работает `bufferevent`.
- `net\event\bufferevent_settimeout` — Задать тайм-ауты чтения и записи буферизованного события.
- `net\event\bufferevent_socket_connect` — Начать попытку `connect()` через сокетный `bufferevent`.
- `net\event\bufferevent_socket_connect_hostname` — Разрешить `hostname` и подключиться к узлу как через `bufferevent_socket_connect()`.
- `net\event\bufferevent_socket_new`
- `net\event\bufferevent_ssl_renegotiate` — Начать повторное согласование SSL в `bufferevent`.
- `net\event\bufferevent_trigger` — Вызвать callback данных `bufferevent`.
- `net\event\bufferevent_trigger_event` — Вызвать callback события `bufferevent`.
- `net\event\bufferevent_unlock` — Освободить блокировку `bufferevent`.
- `net\event\bufferevent_write` — Записать данные в буфер `bufferevent`.
- `net\event\bufferevent_write_buffer` — Записать данные из `evbuffer` в буфер `bufferevent`.

### Байтовый буфер

В буфер добавляют данные и извлекают их из начала; часть операций работает с доступными участками без промежуточной копии.

- `net\event\evbuffer_add` — Добавить данные в конец `evbuffer`.
- `net\event\evbuffer_add_buffer` — Переместить все данные из одного `evbuffer` в другой.
- `net\event\evbuffer_add_buffer_reference` — Скопировать данные из одного `evbuffer` в другой.
- `net\event\evbuffer_add_cb` — Добавить новый callback в `evbuffer`.
- `net\event\evbuffer_add_file` — Скопировать данные файла в `evbuffer` для записи в сокет.
- `net\event\evbuffer_add_file_segment` — Добавить часть или весь `evbuffer_file_segment` в конец `evbuffer`.
- `net\event\evbuffer_add_iovec` — Добавить в `evbuffer` данные из одного или нескольких `iovec`.
- `net\event\evbuffer_add_printf` — Добавить форматированную строку в конец `evbuffer`.
- `net\event\evbuffer_add_reference` — Добавить в `evbuffer` ссылку на память без копирования.
- `net\event\evbuffer_add_vprintf` — Добавить в конец `evbuffer` строку, отформатированную по `va_list`.
- `net\event\evbuffer_cb_clear_flags` — Снять часть флагов callback буфера.
- `net\event\evbuffer_cb_set_flags` — Добавить флаги callback буфера.
- `net\event\evbuffer_clear_flags` — Снять часть флагов `evbuffer`.
- `net\event\evbuffer_commit_space` — Зафиксировать ранее зарезервированное пространство.
- `net\event\evbuffer_copyout` — Прочитать данные из `evbuffer`, сохранив его содержимое.
- `net\event\evbuffer_copyout_from` — Прочитать данные из середины `evbuffer`, сохранив его содержимое.
- `net\event\evbuffer_defer_callbacks` — Выполнять все callback `evbuffer` из цикла событий вместо немедленного вызова после изменения буфера.
- `net\event\evbuffer_drain` — Удалить указанное число байтов из начала `evbuffer`.
- `net\event\evbuffer_enable_locking` — Включить блокировку `evbuffer` для безопасного одновременного использования несколькими потоками.
- `net\event\evbuffer_expand` — Увеличить доступное пространство в `evbuffer`.
- `net\event\evbuffer_file_segment_add_cleanup_cb` — Добавить в `evbuffer_file_segment` callback очистки и его аргумент.
- `net\event\evbuffer_file_segment_free`
- `net\event\evbuffer_file_segment_new` — Создать `evbuffer_file_segment` для чтения файла и отправки данных через `evbuffer`.
- `net\event\evbuffer_find` — Найти строку в `evbuffer`.
- `net\event\evbuffer_free` — Освободить хранилище `evbuffer`.
- `net\event\evbuffer_freeze` — Запретить изменения `evbuffer`.
- `net\event\evbuffer_get_contiguous_space`
- `net\event\evbuffer_get_length`
- `net\event\evbuffer_lock` — Захватить блокировку `evbuffer`.
- `net\event\evbuffer_new` — Выделить хранилище нового `evbuffer`.
- `net\event\evbuffer_peek` — Просмотреть данные в `evbuffer` без удаления или копирования из буфера.
- `net\event\evbuffer_prepend` — Добавить данные в начало `evbuffer`.
- `net\event\evbuffer_prepend_buffer` — Перенести все данные из `src` в начало `dst`, оба — `evbuffer`.
- `net\event\evbuffer_ptr_set` — Переместить указатель поиска в буфере на заданную позицию.
- `net\event\evbuffer_pullup` — Сделать данные в начале `evbuffer` непрерывными.
- `net\event\evbuffer_read` — Прочитать данные из файлового дескриптора в `evbuffer`.
- `net\event\evbuffer_readline`
- `net\event\evbuffer_readln` — Прочитать одну строку из `evbuffer`.
- `net\event\evbuffer_remove` — Прочитать данные из `evbuffer` и удалить прочитанные байты.
- `net\event\evbuffer_remove_buffer` — Прочитать данные из `evbuffer` в другой `evbuffer`, удаляя их из исходного буфера.
- `net\event\evbuffer_remove_cb` — Удалить callback из `evbuffer` по функции и аргументу, использованным при добавлении.
- `net\event\evbuffer_remove_cb_entry` — Удалить callback из `evbuffer` по дескриптору, возвращённому `evbuffer_add_cb`.
- `net\event\evbuffer_reserve_space` — Зарезервировать место в последнем звене или звеньях `evbuffer`.
- `net\event\evbuffer_search` — Найти строку в `evbuffer`.
- `net\event\evbuffer_search_eol` — Найти конец строки в `evbuffer`.
- `net\event\evbuffer_search_range` — Найти строку в части `evbuffer`.
- `net\event\evbuffer_set_flags` — Добавить флаги `evbuffer`.
- `net\event\evbuffer_setcb`
- `net\event\evbuffer_unfreeze` — Повторно разрешить изменения `evbuffer`.
- `net\event\evbuffer_unlock` — Освободить блокировку `evbuffer`.
- `net\event\evbuffer_write` — Записать содержимое `evbuffer` в файловый дескриптор.
- `net\event\evbuffer_write_atmost` — Записать часть содержимого `evbuffer` в файловый дескриптор.
- `net\event\evtag_marshal_buffer`

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Пример: `net\event\evbuffer_get_length`

Подсчёт трёх байтов в evbuffer без сетевого соединения.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_libevent\capi_72cf4e02aeee7df6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_buf` | Живой `evbuffer`, созданный через `evbuffer_new` и заполненный тремя байтами `LMX` успешным вызовом `evbuffer_add`. |

Условия примера:

- Перед выполнением запроса пример проверяет выделение памяти и `evbuffer_add`; цикл событий с этим буфером не работает.
- Пример владеет `evbuffer` и освобождает его через `evbuffer_free` после возврата метода чтения; вызов заимствует буфер.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx#L62)


[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
