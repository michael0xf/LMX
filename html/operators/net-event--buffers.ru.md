# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Группа: `net\event`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_libevent.lmx) |

<a id="purpose-buffers"></a>
## Буферы и потоковый ввод-вывод

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L125)
- [`net\event\bufferevent_base_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L126) — Назначить `bufferevent` определённой `event_base`.
- [`net\event\bufferevent_decref`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L128) — Уменьшить счётчик ссылок `bufferevent` вручную.
- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L129)
- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L130)
- [`net\event\bufferevent_disable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L131)
- [`net\event\bufferevent_enable`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L132)
- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L135) — Создать фильтрующий `bufferevent` поверх существующего.
- [`net\event\bufferevent_flush`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L136) — Потребовать от `bufferevent` подготовить дополнительные данные, если возможно.
- [`net\event\bufferevent_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L137) — Освободить хранилище структуры `bufferevent`.
- [`net\event\bufferevent_get_base`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L138)
- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L139)
- [`net\event\bufferevent_get_input`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L140)
- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L141) — Получить текущий предел размера одной операции чтения.
- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L142) — Получить текущий предел размера одной операции записи.
- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L143)
- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L144)
- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L145)
- [`net\event\bufferevent_get_output`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L146)
- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L147)
- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L148) — Получить текущий размер корзины чтения или записи для `bufferevent`.
- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L149)
- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L150)
- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L151)
- [`net\event\bufferevent_getcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L152) — Получить callback объекта `bufferevent`.
- [`net\event\bufferevent_getfd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L153)
- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L154) — Получить пороги заполнения для событий чтения или записи.
- [`net\event\bufferevent_incref`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L155) — Увеличить счётчик ссылок `bufferevent` вручную, например для ссылки, о которой Libevent не знает.
- [`net\event\bufferevent_lock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L156) — Захватить блокировку `bufferevent`.
- [`net\event\bufferevent_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L157)
- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L158) — Создать SSL `bufferevent` для передачи данных через другой `bufferevent`.
- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L159) — Настроить сообщения о некорректном завершении SSL.
- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L160)
- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L161)
- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L162) — Создать SSL `bufferevent` для передачи данных через `SSL *` на сокете.
- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L163) — Для одного `bufferevent` из `bufferevent_pair_new()` получить второй, если он ещё существует.
- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L164) — Создать пару связанных `bufferevent`.
- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L165) — Назначить приоритет `bufferevent`.
- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L166)
- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L167)
- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L168) — Освободить группу ограничения скорости.
- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L169) — Получить размер корзины чтения или записи группы ограничения скорости `bufferevent`.
- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L170) — Получить суммарное число прочитанных и записанных байтов группы.
- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L171)
- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L172) — Создать группу ограничения скорости для `bufferevent`.
- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L173) — Сбросить суммарные счётчики прочитанных и записанных байтов группы.
- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L174) — Изменить параметры ограничения скорости для группы.
- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L175) — Изменить минимальный квант чтения или записи, выделяемый одному `bufferevent` в группе за один раз.
- [`net\event\bufferevent_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L176) — Прочитать данные из буфера `bufferevent`.
- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L177) — Прочитать данные из буфера `bufferevent` в `evbuffer`.
- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L178) — Удалить `bev` из текущей группы ограничения скорости, если он в ней состоит.
- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L179) — Задать предел размера одной операции чтения.
- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L180) — Задать предел размера одной операции записи.
- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L181) — Задать ограничение скорости `bufferevent` `bev` по конфигурации `cfg`.
- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L182) — Задать тайм-ауты чтения и записи `bufferevent`.
- [`net\event\bufferevent_setcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L183) — Заменить callback объекта `bufferevent`.
- [`net\event\bufferevent_setfd`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L184) — Заменить файловый дескриптор, с которым работает `bufferevent`.
- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L185) — Задать тайм-ауты чтения и записи буферизованного события.
- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L186) — Задать пороги для событий чтения и записи.
- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L187) — Начать попытку `connect()` через сокетный `bufferevent`.
- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L188) — Разрешить `hostname` и подключиться к узлу как через `bufferevent_socket_connect()`.
- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L190)
- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L191) — Начать повторное согласование SSL в `bufferevent`.
- [`net\event\bufferevent_trigger`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L192) — Вызвать callback данных `bufferevent`.
- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L193) — Вызвать callback события `bufferevent`.
- [`net\event\bufferevent_unlock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L194) — Освободить блокировку `bufferevent`.
- [`net\event\bufferevent_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L195) — Записать данные в буфер `bufferevent`.
- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L196) — Записать данные из `evbuffer` в буфер `bufferevent`.
- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L203) — Освободить всё хранилище, удерживаемое `cfg`.
- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L204) — Создать и инициализировать объект настройки ограничения скорости `bufferevent`.
- [`net\event\evbuffer_add`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L205) — Добавить данные в конец `evbuffer`.
- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L206) — Переместить все данные из одного `evbuffer` в другой.
- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L207) — Скопировать данные из одного `evbuffer` в другой.
- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L208) — Добавить новый callback в `evbuffer`.
- [`net\event\evbuffer_add_file`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L209) — Скопировать данные файла в `evbuffer` для записи в сокет.
- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L210) — Добавить часть или весь `evbuffer_file_segment` в конец `evbuffer`.
- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L211) — Добавить в `evbuffer` данные из одного или нескольких `iovec`.
- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L212) — Добавить форматированную строку в конец `evbuffer`.
- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L213) — Добавить в `evbuffer` ссылку на память без копирования.
- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L214) — Добавить в конец `evbuffer` строку, отформатированную по `va_list`.
- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L216) — Снять часть флагов callback буфера.
- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L218) — Добавить флаги callback буфера.
- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L221) — Снять часть флагов `evbuffer`.
- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L222) — Зафиксировать ранее зарезервированное пространство.
- [`net\event\evbuffer_copyout`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L223) — Прочитать данные из `evbuffer`, сохранив его содержимое.
- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L224) — Прочитать данные из середины `evbuffer`, сохранив его содержимое.
- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L225) — Выполнять все callback `evbuffer` из цикла событий вместо немедленного вызова после изменения буфера.
- [`net\event\evbuffer_drain`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L226) — Удалить указанное число байтов из начала `evbuffer`.
- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L227) — Включить блокировку `evbuffer` для безопасного одновременного использования несколькими потоками.
- [`net\event\evbuffer_expand`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L228) — Увеличить доступное пространство в `evbuffer`.
- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L229) — Добавить в `evbuffer_file_segment` callback очистки и его аргумент.
- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L231)
- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L232) — Создать `evbuffer_file_segment` для чтения файла и отправки данных через `evbuffer`.
- [`net\event\evbuffer_find`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L233) — Найти строку в `evbuffer`.
- [`net\event\evbuffer_free`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L234) — Освободить хранилище `evbuffer`.
- [`net\event\evbuffer_freeze`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L235) — Запретить изменения `evbuffer`.
- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L236)
- [`net\event\evbuffer_get_length`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L237)
- [`net\event\evbuffer_lock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L238) — Захватить блокировку `evbuffer`.
- [`net\event\evbuffer_new`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L239) — Выделить хранилище нового `evbuffer`.
- [`net\event\evbuffer_peek`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L240) — Просмотреть данные в `evbuffer` без удаления или копирования из буфера.
- [`net\event\evbuffer_prepend`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L241) — Добавить данные в начало `evbuffer`.
- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L242) — Перенести все данные из `src` в начало `dst`, оба — `evbuffer`.
- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L243) — Переместить указатель поиска в буфере на заданную позицию.
- [`net\event\evbuffer_pullup`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L244) — Сделать данные в начале `evbuffer` непрерывными.
- [`net\event\evbuffer_read`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L245) — Прочитать данные из файлового дескриптора в `evbuffer`.
- [`net\event\evbuffer_readline`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L246)
- [`net\event\evbuffer_readln`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L247) — Прочитать одну строку из `evbuffer`.
- [`net\event\evbuffer_remove`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L249) — Прочитать данные из `evbuffer` и удалить прочитанные байты.
- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L250) — Прочитать данные из `evbuffer` в другой `evbuffer`, удаляя их из исходного буфера.
- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L251) — Удалить callback из `evbuffer` по функции и аргументу, использованным при добавлении.
- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L252) — Удалить callback из `evbuffer` по дескриптору, возвращённому `evbuffer_add_cb`.
- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L253) — Зарезервировать место в последнем звене или звеньях `evbuffer`.
- [`net\event\evbuffer_search`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L254) — Найти строку в `evbuffer`.
- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L255) — Найти конец строки в `evbuffer`.
- [`net\event\evbuffer_search_range`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L256) — Найти строку в части `evbuffer`.
- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L257) — Добавить флаги `evbuffer`.
- [`net\event\evbuffer_setcb`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L258)
- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L259) — Повторно разрешить изменения `evbuffer`.
- [`net\event\evbuffer_unlock`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L260) — Освободить блокировку `evbuffer`.
- [`net\event\evbuffer_write`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L261) — Записать содержимое `evbuffer` в файловый дескриптор.
- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L262) — Записать часть содержимого `evbuffer` в файловый дескриптор.
- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/catalog/network_extra_libevent.lmx#L566)

<a id="example-capi_72cf4e02aeee7df6"></a>
### Пример: `net\event\evbuffer_get_length`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx)

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
