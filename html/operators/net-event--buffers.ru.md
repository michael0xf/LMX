# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

evbuffer хранит последовательность байтов, а bufferevent связывает входной и выходной буферы с событиями обмена. Вход потребляют из буфера, выход добавляют в очередь; пороги и ограничения скорости управляют объёмом ожидающей работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_libevent.lm3) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-buffers"></a>
## Буферы и потоковый ввод-вывод

### Пороги и ограничения скорости

Порог определяет момент уведомления, а ограничение скорости — допустимый объём передачи за интервал.

| Аргументы | Назначение и применение |
| --- | --- |
| `bev`, `bufev`, `g`, `grp`, `base`, `cfg` | Bev/bufev — соединение, g/grp — группа общего ограничения. Base обслуживает группу, cfg задаёт её token bucket; set_cfg/set_rate_limit читает конфигурацию. |
| `events`, `lowmark`, `highmark` | Events выбирает чтение/запись. Setwatermark читает пороги в байтах; getwatermark возвращает их через lowmark/highmark. |
| `read_rate`, `write_rate`, `read_burst`, `write_burst`, `tick_len`, `share`, `decr` | Rate задаёт число байтов на tick_len, burst — запас байтов bucket. Share — минимальная доля группы в байтах. Decr вычитает байты из доступного лимита; отрицательное значение увеличивает его. |
| `total_read_out`, `total_written_out` | Выходные суммарные счётчики прочитанных и записанных байтов группы. |

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4103)
- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4141)
- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4154)
- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4356) — Получить текущий размер корзины чтения или записи для `bufferevent`.
- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4368)
- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4392)
- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4432) — Получить пороги заполнения для событий чтения или записи.
- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4595)
- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4608)
- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4621) — Освободить группу ограничения скорости.
- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4633) — Получить размер корзины чтения или записи группы ограничения скорости `bufferevent`.
- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4645) — Получить суммарное число прочитанных и записанных байтов группы.
- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4659)
- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4671) — Создать группу ограничения скорости для `bufferevent`.
- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4684) — Сбросить суммарные счётчики прочитанных и записанных байтов группы.
- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4696) — Изменить параметры ограничения скорости для группы.
- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4709) — Изменить минимальный квант чтения или записи, выделяемый одному `bufferevent` в группе за один раз.
- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4749) — Удалить `bev` из текущей группы ограничения скорости, если он в ней состоит.
- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4787) — Задать ограничение скорости `bufferevent` `bev` по конфигурации `cfg`.
- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4857) — Задать пороги для событий чтения и записи.
- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5007) — Освободить всё хранилище, удерживаемое `cfg`.
- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5019) — Создать и инициализировать объект настройки ограничения скорости `bufferevent`.

### Буферизированный обмен

Входной и выходной буферы обслуживаются через события готовности и callback.

| Аргументы | Назначение и применение |
| --- | --- |
| `bufev`, `bev`, `base`, `fd`, `underlying`, `options`, `pair` | Bufev/bev — буферизированное соединение; base/fd — цикл и сокет. Underlying — нижележащее соединение фильтра; options задаёт его режим. Pair получает два связанных bufferevents. |
| `readcb`, `writecb`, `eventcb`, `errorcb`, `cbarg`, `readcb_ptr`, `writecb_ptr`, `eventcb_ptr`, `cbarg_ptr` | Setcb/new устанавливает callbacks чтения, записи и событий с cbarg. Getcb возвращает callbacks и их аргумент через соответствующие *_ptr. |
| `input_filter`, `output_filter`, `free_context`, `ctx` | Фильтры преобразуют входящий и исходящий потоки; ctx передаётся фильтрам, free_context освобождает его. |
| `data`, `size`, `buf` | Write читает size байтов data, read записывает в data до size байтов. Write_buffer переносит данные из buf в очередь отправки; read_buffer переносит принятые данные в buf. Set_max_single_* ограничивает одну операцию size байтами. |
| `event`, `iotype`, `mode`, `what`, `pri`, `timeout_read`, `timeout_write` | Event/iotype выбирает EV_READ/EV_WRITE; mode задаёт flush, what — событие trigger_event, pri — приоритет. Set_timeouts получает timeval; settimeout — целые секунды. |
| `sa`, `socklen`, `evdns_base`, `family`, `hostname`, `port` | Connect читает адрес sa размером socklen байтов. Connect_hostname использует resolver evdns_base и family для hostname/port. |
| `ssl`, `state`, `allow_dirty_shutdown` | Ssl — TLS object, state выбирает connecting/accepting/open. Allow_dirty_shutdown определяет, считать ли EOF без TLS close_notify обычным завершением. |

- [`net\event\bufferevent_base_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4116) — Назначить `bufferevent` определённой `event_base`.
- [`net\event\bufferevent_decref`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4129) — Уменьшить счётчик ссылок `bufferevent` вручную.
- [`net\event\bufferevent_disable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4167)
- [`net\event\bufferevent_enable`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4180)
- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4193) — Создать фильтрующий `bufferevent` поверх существующего.
- [`net\event\bufferevent_flush`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4210) — Потребовать от `bufferevent` подготовить дополнительные данные, если возможно.
- [`net\event\bufferevent_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4224) — Освободить хранилище структуры `bufferevent`.
- [`net\event\bufferevent_get_base`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4236)
- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4248)
- [`net\event\bufferevent_get_input`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4260)
- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4272) — Получить текущий предел размера одной операции чтения.
- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4284) — Получить текущий предел размера одной операции записи.
- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4296)
- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4308)
- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4320)
- [`net\event\bufferevent_get_output`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4332)
- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4344)
- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4380)
- [`net\event\bufferevent_getcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4404) — Получить callback объекта `bufferevent`.
- [`net\event\bufferevent_getfd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4420)
- [`net\event\bufferevent_incref`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4447) — Увеличить счётчик ссылок `bufferevent` вручную, например для ссылки, о которой Libevent не знает.
- [`net\event\bufferevent_lock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4459) — Захватить блокировку `bufferevent`.
- [`net\event\bufferevent_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4471)
- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4487) — Создать SSL `bufferevent` для передачи данных через другой `bufferevent`.
- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4503) — Настроить сообщения о некорректном завершении SSL.
- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4515)
- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4527)
- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4540) — Создать SSL `bufferevent` для передачи данных через `SSL *` на сокете.
- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4556) — Для одного `bufferevent` из `bufferevent_pair_new()` получить второй, если он ещё существует.
- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4568) — Создать пару связанных `bufferevent`.
- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4582) — Назначить приоритет `bufferevent`.
- [`net\event\bufferevent_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4722) — Прочитать данные из буфера `bufferevent`.
- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4736) — Прочитать данные из буфера `bufferevent` в `evbuffer`.
- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4761) — Задать предел размера одной операции чтения.
- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4774) — Задать предел размера одной операции записи.
- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4800) — Задать тайм-ауты чтения и записи `bufferevent`.
- [`net\event\bufferevent_setcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4814) — Заменить callback объекта `bufferevent`.
- [`net\event\bufferevent_setfd`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4830) — Заменить файловый дескриптор, с которым работает `bufferevent`.
- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4843) — Задать тайм-ауты чтения и записи буферизованного события.
- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4872) — Начать попытку `connect()` через сокетный `bufferevent`.
- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4886) — Разрешить `hostname` и подключиться к узлу как через `bufferevent_socket_connect()`.
- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4914)
- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4928) — Начать повторное согласование SSL в `bufferevent`.
- [`net\event\bufferevent_trigger`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4940) — Вызвать callback данных `bufferevent`.
- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4954) — Вызвать callback события `bufferevent`.
- [`net\event\bufferevent_unlock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4968) — Освободить блокировку `bufferevent`.
- [`net\event\bufferevent_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4980) — Записать данные в буфер `bufferevent`.
- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L4994) — Записать данные из `evbuffer` в буфер `bufferevent`.

### Байтовый буфер

В буфер добавляют данные и извлекают их из начала; часть операций работает с доступными участками без промежуточной копии.

| Аргументы | Назначение и применение |
| --- | --- |
| `buf`, `buffer`, `outbuf`, `inbuf`, `dst`, `src`, `evbuf` | Буфер назначения получает добавляемые байты. Add_buffer/prepend_buffer/remove_buffer перемещает данные из источника; add_buffer_reference сохраняет ссылку на данные inbuf. |
| `data`, `data_out`, `datlen`, `len`, `size`, `what` | Add/prepend читает data; remove записывает data и удаляет прочитанное, copyout пишет data_out без удаления. What — образец поиска. Длины/размеры — байты; pullup обеспечивает непрерывность первых size байтов. |
| `vec`, `vec_out`, `n_vec`, `n_vecs`, `start_at` | Reserve_space возвращает участки записи через vec ёмкостью n_vec элементов. После заполнения commit_space читает n_vecs участков vec с фактическими iov_len. Peek возвращает участки чтения через vec_out; add_iovec читает входной vec. |
| `fd`, `seg`, `offset`, `length`, `howmuch` | Read добавляет данные из fd, write передаёт в fd; howmuch ограничивает число байтов. File/segment добавляет участок offset/length; add_file принимает владение fd и закрывает его после использования. |
| `cb`, `cbarg`, `cleanupfn`, `cleanupfn_arg`, `ent`, `arg`, `base`, `flags`, `lock` | Cb с cbarg отслеживает изменения буфера; ent выбирает зарегистрированный callback. Reference удерживает внешние data до cleanupfn с cleanupfn_arg. Segment cleanup получает arg. Base откладывает callbacks, flags/lock задаёт режим и синхронизацию. |
| `pos`, `ptr`, `position`, `how`, `start`, `end`, `at_front` | Pos/start/end ограничивают поиск или копирование. Ptr_set меняет ptr на position байтов по правилу how. At_front выбирает начало либо конец при freeze/unfreeze. |
| `n_read_out`, `eol_len_out`, `eol_style`, `fmt`, `varargs`, `ap`, `tag` | Readln возвращает длину строки в n_read_out; search_eol — длину окончания в eol_len_out. Eol_style выбирает окончание строки. Fmt с аргументами задаёт текст; tag маркирует сериализуемый data-buffer. |

- [`net\event\evbuffer_add`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5035) — Добавить данные в конец `evbuffer`.
- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5049) — Переместить все данные из одного `evbuffer` в другой.
- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5062) — Скопировать данные из одного `evbuffer` в другой.
- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5075) — Добавить новый callback в `evbuffer`.
- [`net\event\evbuffer_add_file`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5089) — Скопировать данные файла в `evbuffer` для записи в сокет.
- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5104) — Добавить часть или весь `evbuffer_file_segment` в конец `evbuffer`.
- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5119) — Добавить в `evbuffer` данные из одного или нескольких `iovec`.
- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5133) — Добавить форматированную строку в конец `evbuffer`.
- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5147) — Добавить в `evbuffer` ссылку на память без копирования.
- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5163) — Добавить в конец `evbuffer` строку, отформатированную по `va_list`.
- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5177) — Снять часть флагов callback буфера.
- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5191) — Добавить флаги callback буфера.
- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5205) — Снять часть флагов `evbuffer`.
- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5218) — Зафиксировать ранее зарезервированное пространство.
- [`net\event\evbuffer_copyout`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5232) — Прочитать данные из `evbuffer`, сохранив его содержимое.
- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5246) — Прочитать данные из середины `evbuffer`, сохранив его содержимое.
- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5261) — Выполнять все callback `evbuffer` из цикла событий вместо немедленного вызова после изменения буфера.
- [`net\event\evbuffer_drain`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5274) — Удалить указанное число байтов из начала `evbuffer`.
- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5287) — Включить блокировку `evbuffer` для безопасного одновременного использования несколькими потоками.
- [`net\event\evbuffer_expand`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5300) — Увеличить доступное пространство в `evbuffer`.
- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5313) — Добавить в `evbuffer_file_segment` callback очистки и его аргумент.
- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5327)
- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5339) — Создать `evbuffer_file_segment` для чтения файла и отправки данных через `evbuffer`.
- [`net\event\evbuffer_find`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5354) — Найти строку в `evbuffer`.
- [`net\event\evbuffer_free`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5368) — Освободить хранилище `evbuffer`.
- [`net\event\evbuffer_freeze`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5380) — Запретить изменения `evbuffer`.
- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5393)
- [`net\event\evbuffer_get_length`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5405)
- [`net\event\evbuffer_lock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5417) — Захватить блокировку `evbuffer`.
- [`net\event\evbuffer_new`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5429) — Выделить хранилище нового `evbuffer`.
- [`net\event\evbuffer_peek`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5440) — Просмотреть данные в `evbuffer` без удаления или копирования из буфера.
- [`net\event\evbuffer_prepend`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5456) — Добавить данные в начало `evbuffer`.
- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5470) — Перенести все данные из `src` в начало `dst`, оба — `evbuffer`.
- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5483) — Переместить указатель поиска в буфере на заданную позицию.
- [`net\event\evbuffer_pullup`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5498) — Сделать данные в начале `evbuffer` непрерывными.
- [`net\event\evbuffer_read`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5511) — Прочитать данные из файлового дескриптора в `evbuffer`.
- [`net\event\evbuffer_readline`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5525)
- [`net\event\evbuffer_readln`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5537) — Прочитать одну строку из `evbuffer`.
- [`net\event\evbuffer_remove`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5551) — Прочитать данные из `evbuffer` и удалить прочитанные байты.
- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5565) — Прочитать данные из `evbuffer` в другой `evbuffer`, удаляя их из исходного буфера.
- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5579) — Удалить callback из `evbuffer` по функции и аргументу, использованным при добавлении.
- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5593) — Удалить callback из `evbuffer` по дескриптору, возвращённому `evbuffer_add_cb`.
- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5606) — Зарезервировать место в последнем звене или звеньях `evbuffer`.
- [`net\event\evbuffer_search`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5621) — Найти строку в `evbuffer`.
- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5636) — Найти конец строки в `evbuffer`.
- [`net\event\evbuffer_search_range`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5651) — Найти строку в части `evbuffer`.
- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5667) — Добавить флаги `evbuffer`.
- [`net\event\evbuffer_setcb`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5680)
- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5694) — Повторно разрешить изменения `evbuffer`.
- [`net\event\evbuffer_unlock`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5707) — Освободить блокировку `evbuffer`.
- [`net\event\evbuffer_write`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5719) — Записать содержимое `evbuffer` в файловый дескриптор.
- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L5732) — Записать часть содержимого `evbuffer` в файловый дескриптор.
- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/network_extra_libevent.lm3#L9243)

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
