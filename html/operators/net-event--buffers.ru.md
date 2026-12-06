# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

evbuffer хранит последовательность байтов, а bufferevent связывает входной и выходной буферы с событиями обмена. Вход потребляют из буфера, выход добавляют в очередь; пороги и ограничения скорости управляют объёмом ожидающей работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L7762) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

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

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L9816)

  Add 'bev' to the list of bufferevents whose aggregate reading and writing is restricted by 'g'. If 'g' is NULL, remove 'bev' from its current group.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_add_to_rate_limit_group(bev := input_bev; g := input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L869) · [bufferevent.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4df48167934c523d).

- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L9737)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_decrement_read_limit(bev := input_bev; decr := input_decr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L957) · [bufferevent.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e0a4b18718b9785b).

- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L9743)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_decrement_write_limit(bev := input_bev; decr := input_decr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d4cf0fa02e4a793e).

- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L8281)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_read_limit(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ratelim.c:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L816) · [bufferevent.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9dfc9d9b9482b5f5).

- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L7980)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_token_bucket_cfg(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L938)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_18aef42f2e592723).

- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L8288)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_write_limit(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ratelim.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L835) · [bufferevent.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f8bf0b727d8709ac).

- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L9893)

  Retrieves the watermarks for read or write events. Returns non-zero if events contains not only EV_READ or EV_WRITE. Returns zero if events equal EV_READ or EV_WRITE

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_getwatermark(bufev := input_bufev; events := input_events; lowmark := input_lowmark; highmark := input_highmark)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L540) · [bufferevent.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_abf062d82d39df6d).

- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L10082)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_read(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L977) · [bufferevent.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba3dba401b5d422a).

- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L10088)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_write(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9855b531485b6d51).

- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L8476)

  Free a rate-limiting group. The group must have no members when this function is called.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L862) · [bufferevent.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d2ba573208e512e2).

- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L8460)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_read_max_() is more likely what you want

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_read_limit(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ratelim.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L942) · [bufferevent.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L940)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2988151a202248ce).

- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L10102)

  Inspect the total bytes read/written on a group.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_totals(grp := input_grp; total_read_out := input_total_read_out; total_written_out := input_total_written_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L999) · [bufferevent.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d1d8f3645de34db).

- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L8467)

  Mostly you don't want to use this function from inside libevent; bufferevent_get_write_max_() is more likely what you want.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_write_limit(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ratelim.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L955) · [bufferevent.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L953)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_98dcb7b8fada4f17).

- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L11812)

  Create a new rate-limit group for bufferevents. A rate-limit group constrains the maximum number of bytes sent and received, in toto, by all of its bufferevents.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_new(base := input_base; cfg := input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L811) · [bufferevent.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9b173be54831dae7).

- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L8485)

  Reset the total bytes read/written on a group.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_reset_totals(grp := input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1010) · [bufferevent.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9a7bf1a6e7778e83).

- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L10115)

  Change the rate-limiting settings for a given rate-limiting group.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_cfg(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L832) · [bufferevent.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L838)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_410138064b821df8).

- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L10129)

  Change the smallest quantum we're willing to allocate to any single bufferevent in a group for reading or writing at a time.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_min_share(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L842) · [bufferevent.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ac10ff53b989e93).

- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L8335)

  Remove 'bev' from its current rate-limit group (if any).

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_remove_from_rate_limit_group(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L883) · [bufferevent.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6b6df8553b0a1abe).

- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L9802)

  Set the rate-limit of a the bufferevent 'bev' to the one specified in 'cfg'. If 'cfg' is NULL, disable any per-bufferevent rate-limiting on 'bev'.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_set_rate_limit(bev := input_bev; cfg := input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L796) · [bufferevent.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4cf86460fae63aa9).

- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L9974)

  Sets the watermarks for read and write events.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_setwatermark(bufev := input_bufev; events := input_events; lowmark := input_lowmark; highmark := input_highmark)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L589) · [bufferevent.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8544342c0102e0ac).

- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L8495)

  Free all storage held in 'cfg'.

  **Форма вызова:**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_free(cfg := input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L788) · [bufferevent.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L794)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2634b817fef112ed).

- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L13225)

  Initialize and return a new object to configure the rate-limiting behavior of bufferevents.

  **Форма вызова:**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_new(read_rate := input_read_rate; read_burst := input_read_burst; write_rate := input_write_rate; write_burst := input_write_burst; tick_len := input_tick_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L766) · [bufferevent.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f0f94c534d83c796).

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

- [`net\event\bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L11754)

  Assign a bufferevent to a specific event_base.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_base_set(base := input_base; bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_sock.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L676) · [bufferevent.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63079a6cc73f92cf).

- [`net\event\bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L8420)

  Public interface to manually decrement the reference count of a bufferevent

  **Результат:** 1 if the bufferevent was freed, otherwise 0 (still referenced)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_decref(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L580) · [bufferevent.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_231dd8c497b2bede).

- [`net\event\bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L9923)

  Disable a bufferevent.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_disable(bufev := input_bufev; event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L465) · [bufferevent.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eb21bc36692ce9ad).

- [`net\event\bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L9931)

  Enable a bufferevent.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_enable(bufev := input_bufev; event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L454) · [bufferevent.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5235980c9a2d842b).

- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L9725)

  Allocate a new filtering bufferevent on top of an existing bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_filter_new(underlying := input_underlying; input_filter := input_input_filter; output_filter := input_output_filter; options := input_options; free_context := input_free_context; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L707) · [bufferevent.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L722)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9bead9ae0eb671e6).

- [`net\event\bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L9909)

  Triggers the bufferevent to produce more data if possible.

  **Результат:** -1 on failure, 0 if no data was produces, 1 if data was produced

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_flush(bufev := input_bufev; iotype := input_iotype; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L609) · [bufferevent.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d603913774b76fe3).

- [`net\event\bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L8429)

  Deallocate the storage associated with a bufferevent structure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_free(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L296) · [bufferevent.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c775bc31b21defff).

- [`net\event\bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L8309)

  Return the event_base used by a bufferevent

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_base(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L270) · [bufferevent.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0b92b2fa37a2319).

- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L8409)

  Return the events that are enabled on a given bufferevent.

  **Результат:** A combination of EV_READ | EV_WRITE

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_enabled(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L476) · [bufferevent.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_09ca7f1d93ba06fa).

- [`net\event\bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L8381)

  Returns the input buffer.

  **Результат:** the evbuffer object for the input buffer

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_input(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L427) · [bufferevent.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_145f0c07779ef50b).

- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L8258)

  Get the current size limit for single read operation.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_read(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L907) · [bufferevent.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9ad3412f6cb97319).

- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L8264)

  Get the current size limit for single write operation.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_write(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L911) · [bufferevent.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L913)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cc42169eb1ca6d58).

- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L8269)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_read(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_288c3718784a0513).

- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L8274)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_write(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L935)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2cc847475b14e168).

- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L8319)

  Return the most recent OpenSSL error reported on an SSL bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_openssl_error(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L124) · [bufferevent_ssl.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6e5f080e43b1b99a).

- [`net\event\bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L8388)

  Returns the output buffer.

  **Результат:** the evbuffer object for the output buffer

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_output(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L439) · [bufferevent.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c8f682a6417e9807).

- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L7990)

  Return the priority of a bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_priority(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L288) · [bufferevent.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_938ebc88556700c2).

- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L8370)

  Returns the underlying bufferevent associated with a bufferevent (if the bufferevent is a wrapper), or NULL if there is no underlying bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_get_underlying(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L365) · [bufferevent.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c88fb34c150bcf1).

- [`net\event\bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L10034)

  Retrieves the callbacks for a bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_getcb(bufev := input_bufev; readcb_ptr := input_readcb_ptr; writecb_ptr := input_writecb_ptr; eventcb_ptr := input_eventcb_ptr; cbarg_ptr := input_cbarg_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L327) · [bufferevent.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ffccff559e52d5d3).

- [`net\event\bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L8359)

  Returns the file descriptor associated with a bufferevent, or -1 if no file descriptor is associated with the bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_getfd(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L358) · [bufferevent.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_3f7450a88cd6114f).

- [`net\event\bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L8436)

  Public interface to manually increase the reference count of a bufferevent this is useful in situations where a user may reference the bufferevent somewhere else (unknown to libevent)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_incref(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L569) · [bufferevent.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0ec99ec19cb6454).

- [`net\event\bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L8442)

  Acquire the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_lock(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L1024) · [bufferevent.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f2aca39eb986df91).

- [`net\event\bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L9322)

  Create a new bufferevent for an fd.

  **Результат:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_new(fd := input_fd; readcb := input_readcb; writecb := input_writecb; errorcb := input_errorcb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_compat.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L36) · [bufferevent_compat.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b5c49ff44eb2cf5e).

- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L11670)

  Create a new SSL bufferevent to send its data over another bufferevent.

  **Результат:** A new bufferevent on success, or NULL on failure

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_openssl_filter_new(base := input_base; underlying := input_underlying; ssl := input_ssl; state := input_state; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L56) · [bufferevent_ssl.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4b139712bbbdbb8).

- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8329)

  Control how to report dirty SSL shutdowns.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L93) · [bufferevent_ssl.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_39a3f257e34dbd57).

- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L8398)

  Return the underlying openssl SSL * object for an SSL bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_ssl(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L115) · [bufferevent_ssl.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_cb8dd7f1d0e8c25e).

- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L9985)

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(bev := input_bev; allow_dirty_shutdown := input_allow_dirty_shutdown)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_706283a598bf318c).

- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L11607)

  Create a new SSL bufferevent to send its data over an SSL * on a socket.

  **Результат:** A new bufferevent on success, or NULL on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_openssl_socket_new(base := input_base; fd := input_fd; ssl := input_ssl; state := input_state; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L75) · [bufferevent_ssl.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f7092a1ab731d29a).

- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L8299)

  Given one bufferevent returned by bufferevent_pair_new(), returns the other one if it still exists. Otherwise returns NULL.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_pair_get_partner(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L744) · [bufferevent.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6736d7c14271b3c2).

- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L11875)

  Allocate a pair of linked bufferevents. The bufferevents behave as would two bufferevent_sock instances connected to opposite ends of a socketpair(), except that no internal socketpair is allocated.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_pair_new(base := input_base; options := input_options; pair := input_pair)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L730) · [bufferevent.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d20dd404394b1e79).

- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L9998)

  Assign a priority to a bufferevent.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_priority_set(bufev := input_bufev; pri := input_pri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_sock.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L652) · [bufferevent.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eeec07cfb0a8e9e3).

- [`net\event\bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L10050)

  Read data from a bufferevent buffer.

  **Результат:** the amount of data read, in bytes.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_read(bufev := input_bufev; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L403) · [bufferevent.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_32316a48b363b8eb).

- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L9852)

  Read data from a bufferevent buffer into an evbuffer. This avoids memory copies.

  **Результат:** 0 if successful, or -1 if an error occurred.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_read_buffer(bufev := input_bufev; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L416) · [bufferevent.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5065598a6f4c2f37).

- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L10063)

  Set the size limit for single read operation.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_read(bev := input_bev; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L887) · [bufferevent.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_52506e8a1ad8b7a1).

- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L10070)

  Set the size limit for single write operation.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_write(bev := input_bev; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L897) · [bufferevent.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_30e01e461c606b03).

- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L9875)

  Set the read and write timeout for a bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_set_timeouts(bufev := input_bufev; timeout_read := input_timeout_read; timeout_write := input_timeout_write)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L485) · [bufferevent.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d86936f97c63cd68).

- [`net\event\bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L9703)

  Changes the callbacks for a bufferevent.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_setcb(bufev := input_bufev; readcb := input_readcb; writecb := input_writecb; eventcb := input_eventcb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L308) · [bufferevent.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e2ca9b661a28719e).

- [`net\event\bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L9756)

  Changes the file descriptor on which the bufferevent operates. Not supported for all bufferevent types.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_setfd(bufev := input_bufev; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L348) · [bufferevent.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5075b5a423cec1ec).

- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L10012)

  Set the read and write timeout for a buffered event.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_settimeout(bufev := input_bufev; timeout_read := input_timeout_read; timeout_write := input_timeout_write)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L531) · [bufferevent_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_257869a5b452b88e).

- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L9772)

  Launch a connect() attempt with a socket-based bufferevent.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_socket_connect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L192) · [bufferevent.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8e11c81fc875ce47).

- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L9838)

  Resolve the hostname 'hostname' and connect to it as with bufferevent_socket_connect().

  **Результат:** 0 if successful, -1 on failure.

  Recognized hostname formats are:

  www.example.com	(hostname)
  1.2.3.4		(ipv4address)
  ::1		(ipv6address)
  [::1]		([ipv6address])

  Performance note: If you do not provide an evdns_base, this function
  may block while it waits for a DNS response.	 This is probably not
  what you want.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_socket_connect_hostname(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L215) · [bufferevent.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_af1c99d06144c004).

- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L11649)

  Create a new socket bufferevent over an existing socket.

  **Результат:** a pointer to a newly allocated bufferevent struct, or NULL if an
  error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_socket_new(base := input_base; fd := input_fd; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L176) · [bufferevent.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_51690e70e7eca968).

- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L8348)

  Tells a bufferevent to begin SSL renegotiation.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_ssl_renegotiate(bev := input_bev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent_ssl.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L120) · [bufferevent_ssl.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4c97194268e08c2e).

- [`net\event\bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L9945)

  Triggers bufferevent data callbacks.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_trigger(bufev := input_bufev; iotype := input_iotype; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L637) · [bufferevent.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_142aef84ecf6949d).

- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L9958)

  Triggers the bufferevent event callback.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_trigger_event(bufev := input_bufev; what := input_what; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L652) · [bufferevent.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_492b387935babc8f).

- [`net\event\bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L8448)

  Release the lock on a bufferevent. Has no effect if locking was not enabled with BEV_OPT_THREADSAFE.

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_unlock(bufev := input_bufev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L561) · [bufferevent.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_47ed4d90ae9b532c).

- [`net\event\bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L9788)

  Write data to a bufferevent buffer.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_write(bufev := input_bufev; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L372) · [bufferevent.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_764036394060779f).

- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L9860)

  Write data from an evbuffer to a bufferevent buffer. The evbuffer is being drained as a result.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\bufferevent_write_buffer(bufev := input_bufev; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bufferevent.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L390) · [bufferevent.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34adc39941e45758).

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

- [`net\event\evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L10558)

  Append data to the end of an evbuffer.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add(buf := input_buf; data := input_data; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1732) · [buffer.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b0e425fd988ccb6a).

- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L8563)

  Move all data from one evbuffer into another evbuffer.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_buffer(outbuf := input_outbuf; inbuf := input_inbuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L441) · [buffer.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7802a076827cbab9).

- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L8571)

  Copy data from one evbuffer into another evbuffer.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_buffer_reference(outbuf := input_outbuf; inbuf := input_inbuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L456) · [buffer.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2d9b4a1cbd5ad969).

- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L10405)

  Add a new callback to an evbuffer.

  **Результат:** a handle to the callback on success, or NULL on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_cb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L895) · [buffer.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L907)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1d1e1a9cfb4eee91).

- [`net\event\evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L10826)

  Copy data from a file into the evbuffer for writing to a socket.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_file(outbuf := input_outbuf; fd := input_fd; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L502) · [buffer.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_624540f1d381286f).

- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L10661)

  Insert some or all of an evbuffer_file_segment at the end of an evbuffer

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_file_segment(buf := input_buf; seg := input_seg; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L623) · [buffer.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_f66bed401731c3e7).

- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L10604)

  Append data from 1 or more iovec's to an evbuffer

  **Результат:** the number of bytes successfully written to the output buffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_iovec(buffer := input_buffer; vec := input_vec; n_vec := input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1057) · [buffer.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1071)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4847650a7e057a14).

- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58)

  Append a formatted string to the end of an evbuffer.

  **Результат:** The number of bytes added if successful, or -1 if an error occurred.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [buffer.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L649) · [buffer.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58).

- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L10643)

  Reference memory into an evbuffer without copying.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_reference(outbuf := input_outbuf; data := input_data; datlen := input_datlen; cleanupfn := input_cleanupfn; cleanupfn_arg := input_cleanupfn_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L482) · [buffer.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_705c425142cd951b).

- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L10770)

  Append a va_list formatted string to the end of an evbuffer.

  **Результат:** The number of bytes added if successful, or -1 if an error occurred.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_add_vprintf(buf := input_buf; fmt := input_fmt; ap := input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L668) · [buffer.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b99905c032e28617).

- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L10519)

  Change the flags that are set for a callback on a buffer by removing some

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_cb_clear_flags(buffer := input_buffer; cb := input_cb; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L948) · [buffer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b8017abb69869fec).

- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L10528)

  Change the flags that are set for a callback on a buffer by adding more.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_cb_set_flags(buffer := input_buffer; cb := input_cb; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L937) · [buffer.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L945)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0f0d9298e468b4eb).

- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L10370)

  Change the flags that are set for an evbuffer by removing some.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_clear_flags(buf := input_buf; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L217) · [buffer.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_8c934c0bbb0246b6).

- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L10589)

  Commits previously reserved space.

  **Результат:** 0 on success, -1 on error

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_commit_space(buf := input_buf; vec := input_vec; n_vecs := input_n_vecs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L302) · [buffer.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_1237d10fcae842ab).

- [`net\event\evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L10871)

  Read data from an evbuffer, and leave the buffer unchanged.

  **Результат:** the number of bytes read, or -1 if we can't drain the buffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_copyout(buf := input_buf; data_out := input_data_out; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L353) · [buffer.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_028e2337c95b04e3).

- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L10696)

  Read data from the middle of an evbuffer, and leave the buffer unchanged.

  **Результат:** the number of bytes read, or -1 if we can't drain the buffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_copyout_from(buf := input_buf; pos := input_pos; data_out := input_data_out; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L367) · [buffer.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_2f8e510e096b3774).

- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L10542)

  Force all the callbacks on an evbuffer to be run, not immediately after the evbuffer is altered, but instead from inside the event loop.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_defer_callbacks(buffer := input_buffer; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1047) · [buffer.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d63eb49f4194c8ef).

- [`net\event\evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L10967)

  Remove a specified number of bytes data from the beginning of an evbuffer.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_drain(buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L684) · [buffer.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_4b059911dfbbe405).

- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L10840)

  Enable locking on an evbuffer so that it can safely be used by multiple threads at the same time.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_enable_locking(buf := input_buf; lock := input_lock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L161) · [buffer.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c44610cd7f8a0f1d).

- [`net\event\evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L10954)

  Expands the available space in an evbuffer.

  **Результат:** 0 if successful, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_expand(buf := input_buf; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L251) · [buffer.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0389714bb2b23d99).

- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L10981)

  Add cleanup callback and argument for the callback to an evbuffer_file_segment.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_file_segment_add_cleanup_cb(seg := input_seg; cb := input_cb; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L612) · [buffer.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ae09cfaa3780e092).

- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L8581)

  Free an evbuffer_file_segment

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_file_segment_free(seg := input_seg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L602) · [buffer.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6ded1e3a9fff4faf).

- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L12993)

  Create and return a new evbuffer_file_segment for reading data from a file and sending it out via an evbuffer.

  **Результат:** a new evbuffer_file_segment, or NULL on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_file_segment_new(fd := input_fd; offset := input_offset; length := input_length; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2965) · [buffer.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_7cbec1fceb92412f).

- [`net\event\evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L10712)

  Find a string within an evbuffer.

  **Результат:** a pointer to the beginning of the search string, or NULL if the search failed.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_find(buffer := input_buffer; what := input_what; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer_compat.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L99) · [buffer_compat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_643d7c7ed8f34ea6).

- [`net\event\evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L8505)

  Deallocate storage for an evbuffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_free(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L153) · [buffer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_11158103da0a59d2).

- [`net\event\evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L10799)

  Prevent calls that modify an evbuffer from succeeding. A buffer may frozen at the front, at the back, or at both the front and the back.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_freeze(buf := input_buf; at_front := input_at_front)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1019) · [buffer.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1034)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e943363c3a6fc5d9).

- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L8002)

  Returns the number of contiguous available bytes in the first buffer chain.

  **Результат:** 0 if no data is available, otherwise the number of available bytes
  in the first buffer chain.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_get_contiguous_space(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L236) · [buffer.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_b4d4af7d8f99346d).

- [`net\event\evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L8009)

  Returns the total number of bytes stored in the evbuffer

  **Результат:** the number of bytes stored in the evbuffer

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_get_length(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L227) · [buffer.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_72cf4e02aeee7df6).

- [`net\event\evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L8511)

  Acquire the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_lock(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L176) · [buffer.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ab5f7f8fca590f64).

- [`net\event\evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L13293)

  Allocate storage for a new evbuffer.

  **Результат:** a pointer to a newly allocated evbuffer struct, or NULL if an error
  occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [buffer.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L145) · [buffer.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_a3988625fe2c8b6e).

- [`net\event\evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L10174)

  Function to peek at data inside an evbuffer without removing it or copying it out.

  **Результат:** The number of extents needed.  This may be less than n_vec
  if we didn't need all the evbuffer_iovecs we were given, or more
  than n_vec if we would need more to return all the data that was
  requested.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_peek(buffer := input_buffer; len := input_len; start_at := input_start_at; vec_out := input_vec_out; n_vec := input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L825) · [buffer.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5660f15d3f8efe3e).

- [`net\event\evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L10573)

  Prepends data to the beginning of the evbuffer

  **Результат:** 0 if successful, or -1 otherwise

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_prepend(buf := input_buf; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L996) · [buffer.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_648ced87792f0757).

- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L8541)

  Prepends all data from the src evbuffer to the beginning of the dst evbuffer.

  **Результат:** 0 if successful, or -1 otherwise

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_prepend_buffer(dst := input_dst; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1008) · [buffer.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_34e127f50a504c0d).

- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L10622)

  Sets the search pointer in the buffer to position.

  **Результат:** 0 on success or -1 otherwise

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_ptr_set(buffer := input_buffer; ptr := input_ptr; position := input_position; how := input_how)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L780) · [buffer.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L803)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5c1392d6294477ea).

- [`net\event\evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L10189)

  Makes the data at the beginning of an evbuffer contiguous.

  **Результат:** a pointer to the contiguous memory array, or NULL if param size
  requested more data than is present in the buffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_pullup(buf := input_buf; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L983) · [buffer.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_0a56f3c7e1d0dd23).

- [`net\event\evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L10484)

  Read from a file descriptor and store the result in an evbuffer.

  **Результат:** the number of bytes read, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_read(buffer := input_buffer; fd := input_fd; howmuch := input_howmuch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2286) · [buffer.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_949c8ef7e4a95156).

- [`net\event\evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L8528)

  Obsolete alias for evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

  **Результат:** pointer to a single line, or NULL if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_readline(buffer := input_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1468) · [buffer_compat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_86c5f9075ffbefcc).

- [`net\event\evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L10940)

  Read a single line from an evbuffer.

  **Результат:** pointer to a single line, or NULL if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_readln(buffer := input_buffer; n_read_out := input_n_read_out; eol_style := input_eol_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L423) · [buffer.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_ba96eb7180da3634).

- [`net\event\evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L10856)

  Read data from an evbuffer and drain the bytes read.

  **Результат:** the number of bytes read, or -1 if we can't drain the buffer.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_remove(buf := input_buf; data := input_data; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1173) · [buffer.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c4b2d2df298741c6).

- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L10678)

  Read data from an evbuffer into another evbuffer, draining the bytes from the source buffer. This function avoids copy operations to the extent possible.

  **Результат:** the number of bytes read

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_remove_buffer(src := input_src; dst := input_dst; datlen := input_datlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1263) · [buffer.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_814884cfe44fb79e).

- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L10420)

  Remove a callback from an evbuffer, given the function and argument used to add it.

  **Результат:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_remove_cb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L921) · [buffer.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L928)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d842805fe012271c).

- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L10784)

  Remove a callback from an evbuffer, given a handle returned from evbuffer_add_cb.

  **Результат:** 0 if a callback was removed, or -1 if no matching callback was
  found.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_remove_cb_entry(buffer := input_buffer; ent := input_ent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L909) · [buffer.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_9e885280a6afc133).

- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L10149)

  Reserves space in the last chain or chains of an evbuffer.

  **Результат:** the number of provided extents, or -1 on error.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_reserve_space(buf := input_buf; size := input_size; vec := input_vec; n_vec := input_n_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L264) · [buffer.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_6dc354419e0f524e).

- [`net\event\evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L10754)

  Search for a string within an evbuffer.

  **Результат:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_search(buffer := input_buffer; what := input_what; len := input_len; start := input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L737) · [buffer.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c0a03c7647626e96).

- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L10503)

  Search for an end-of-line string within an evbuffer.

  **Результат:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence EOL in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_search_eol(buffer := input_buffer; start := input_start; eol_len_out := input_eol_len_out; eol_style := input_eol_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L806) · [buffer.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L821)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_d1d5fe817e5b8610).

- [`net\event\evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L10735)

  Search for a string within part of an evbuffer.

  **Результат:** a struct evbuffer_ptr whose 'pos' field has the offset of the
  first occurrence of the string in the buffer after 'start'.  The 'pos'
  field of the result is -1 if the string was not found.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_search_range(buffer := input_buffer; what := input_what; len := input_len; start := input_start; end := input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L751) · [buffer.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_eed07744eba6205b).

- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L10378)

  Change the flags that are set for an evbuffer by adding more.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_set_flags(buf := input_buf; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L208) · [buffer.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_e02238133067da18).

- [`net\event\evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L10437)

  Replace all callbacks on an evbuffer with a single new callback, or remove them.

  **Результат:** 0 if successful, or -1 on error

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_setcb(buffer := input_buffer; cb := input_cb; cbarg := input_cbarg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L75) · [buffer_compat.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c3661f1613d8897d).

- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L10807)

  Re-enable calls that modify an evbuffer.

  **Результат:** 0 on success, -1 on failure.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_unfreeze(buf := input_buf; at_front := input_at_front)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1035) · [buffer.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1044)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c21ce1dd972764a5).

- [`net\event\evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L8517)

  Release the lock on an evbuffer. Has no effect if locking was not enabled with evbuffer_enable_locking.

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_unlock(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L183) · [buffer.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_63bb26fa61d84ce3).

- [`net\event\evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L10467)

  Write the contents of an evbuffer to a file descriptor.

  **Результат:** the number of bytes written, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_write(buffer := input_buffer; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L695) · [buffer.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_592aa37cf267c117).

- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L10453)

  Write some of the contents of an evbuffer to a file descriptor.

  **Результат:** the number of bytes written, or -1 if an error occurred

  **Форма вызова:**

  ```lm2
  net\event\libevent\evbuffer_write_atmost(buffer := input_buffer; fd := input_fd; howmuch := input_howmuch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [buffer.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L708) · [buffer.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_5fc51324cb92d00d).

- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L10313)

  **Форма вызова:**

  ```lm2
  net\event\libevent\evtag_marshal_buffer(evbuf := input_evbuf; tag := input_tag; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tag.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_405e2b7e9a581187).

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Шаблон вызова: `net\event\evbuffer_get_length`

Подсчёт трёх байтов в evbuffer без сетевого соединения.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_network_extra_libevent_readonly_struct_evbuffer_d8de71bd36: buf
        return: size_t
        run:
            return: net\event\evbuffer_get_length(buf := buf)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `buf` | A live evbuffer created by evbuffer_new, then populated by a successful evbuffer_add with the three bytes LMX. |

Условия этого примера:

- The fixture checks allocation and evbuffer_add before calling the accessor; no event loop is running on this buffer.
- The fixture owns the evbuffer and releases it with evbuffer_free after the accessor returns; the call borrows it.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.
