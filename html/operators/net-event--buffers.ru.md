# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net.event`.

evbuffer хранит последовательность байтов, а bufferevent связывает входной и выходной буферы с событиями обмена. Вход потребляют из буфера, выход добавляют в очередь; пороги и ограничения скорости управляют объёмом ожидающей работы.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9892) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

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

- [`net.event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L11120)

  Добавьте 'bev' в список буферных событий, совокупное чтение и запись которых ограничено 'g'. Если 'g' — это NULL, удалите 'bev' из текущей группы.

  **Форма вызова [`bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L11120):**

  ```lm2
  net.event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Буферное событие может одновременно принадлежать не более чем к одной группе ограничения скорости.
  Если 'bev' уже является member группы, он будет удален из старой группы перед добавлением в 'g'.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-735)

  Источник: [bufferevent.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-869) · [LMX adapter: net.lm2:11110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11110) · [bufferevent.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-880) · [LMX adapter: net.lm2:11110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11110)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4df48167934c523d).

  <a id="reading-method-capi_4df48167934c523d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L10918)

  **Форма вызова [`bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L10918):**

  ```lm2
  net.event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
  ```

  **Реализация C:** [bufferevent_ratelim.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-969)

  Источник: [bufferevent.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-957) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10911) · [bufferevent.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-972) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10911)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e0a4b18718b9785b).

  <a id="reading-method-capi_e0a4b18718b9785b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L10924)

  **Форма вызова [`bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L10924):**

  ```lm2
  net.event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
  ```

  **Реализация C:** [bufferevent_ratelim.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-996)

  Источник: [bufferevent.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-974) · [LMX adapter: net.lm2:10911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10911)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d4cf0fa02e4a793e).

  <a id="reading-method-capi_d4cf0fa02e4a793e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14740)

  В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14740):**

  ```lm2
  net.event\libevent\bufferevent_get_read_limit(input_bev)
  ```

  <a id="worked-capi_9dfc9d9b9482b5f5"></a>
  **Пример на LMX · `bufferevent_get_read_limit`**

  Соберём входные данные для `bufferevent_get_read_limit` в одном описании метода.

  ```lm2
  ReadBuffereventGetReadLimit:
      bev :@net.event\libevent\struct_bufferevent
      return: net.event\libevent\ev_ssize_t
      run:
          return: net.event\libevent\bufferevent_get_read_limit(bev)
  ```

  При вызове `run` получим значение типа `ev_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [bufferevent_ratelim.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-819)

  Источник: [bufferevent_ratelim.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-816) · [bufferevent.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-915) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9dfc9d9b9482b5f5).

  <a id="reading-method-capi_9dfc9d9b9482b5f5"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L14424)

  **Форма вызова [`bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L14424):**

  ```lm2
  net.event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-925)

  Источник: [bufferevent.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-938) · [LMX adapter: net.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14419)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_18aef42f2e592723).

  <a id="reading-method-capi_18aef42f2e592723"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14747)

  Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14747):**

  ```lm2
  net.event\libevent\bufferevent_get_write_limit(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-838)

  Источник: [bufferevent_ratelim.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-835) · [bufferevent.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-929) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f8bf0b727d8709ac).

  <a id="reading-method-capi_f8bf0b727d8709ac"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L11261)

  Извлекает водяные знаки для событий чтения или записи. Возвращает ненулевое значение, если события содержат не только EV_READ или EV_WRITE. Возвращает ноль, если события равны EV_READ или EV_WRITE.

  **Форма вызова [`bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L11261):**

  ```lm2
  net.event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  **Реализация C:** [bufferevent.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-641)

  Источник: [bufferevent.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-540) · [LMX adapter: net.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11249) · [bufferevent.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-551) · [LMX adapter: net.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11249)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_abf062d82d39df6d).

  <a id="reading-method-capi_abf062d82d39df6d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L10987)

  **Форма вызова [`bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L10987):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
  ```

  **Реализация C:** [bufferevent_ratelim.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1025)

  Источник: [bufferevent.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-977) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10979) · [bufferevent.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-991) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10979)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ba3dba401b5d422a).

  <a id="reading-method-capi_ba3dba401b5d422a"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L10994)

  **Форма вызова [`bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L10994):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
  ```

  **Реализация C:** [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1045)

  Источник: [bufferevent.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-994) · [LMX adapter: net.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10979) · [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9855b531485b6d51).

  <a id="reading-method-capi_9855b531485b6d51"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L14927)

  Освободите группу, ограничивающую скорость. При вызове этой function в группе не должно быть участников.

  **Форма вызова [`bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L14927):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_free(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-724)

  Источник: [bufferevent.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-862) · [LMX adapter: net.lm2:14921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14921) · [bufferevent.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-867) · [LMX adapter: net.lm2:14921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14921)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d2ba573208e512e2).

  <a id="reading-method-capi_d2ba573208e512e2"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14909)

  В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L14909):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-945)

  Источник: [bufferevent_ratelim.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-942) · [bufferevent.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-940) · [LMX adapter: net.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14901)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2988151a202248ce).

  <a id="reading-method-capi_2988151a202248ce"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11023)

  Проверьте общее количество byte, прочитанных/записанных в группе.

  **Форма вызова [`bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L11023):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите для переменной, на которую указывает total_read_out, общее количество byte, когда-либо прочитанных в grp, а для переменной, на которую указывает total_written_out, — общее количество byte, когда-либо записанных в grp.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1065)

  Источник: [bufferevent.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-999) · [LMX adapter: net.lm2:11014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11014) · [bufferevent.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1006) · [LMX adapter: net.lm2:11014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11014)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d1d8f3645de34db).

  <a id="reading-method-capi_2d1d8f3645de34db"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14917)

  Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() — это, скорее всего, то, что вам нужно.

  **Форма вызова [`bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L14917):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-958)

  Источник: [bufferevent_ratelim.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-955) · [bufferevent.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-953) · [LMX adapter: net.lm2:14901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14901)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_98dcb7b8fada4f17).

  <a id="reading-method-capi_98dcb7b8fada4f17"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L12816)

  Создайте новую группу ограничения скорости для буферных событий. Группа ограничения скорости ограничивает максимальное количество отправленных и полученных byte в целом всеми ее буферными событиями.

  **Форма вызова [`bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L12816):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
  ```

  **Реализация C:** [bufferevent_ratelim.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-638)

  Источник: [bufferevent.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-811) · [LMX adapter: net.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12803) · [bufferevent.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-829) · [LMX adapter: net.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12803)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9b173be54831dae7).

  <a id="reading-method-capi_9b173be54831dae7"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L14937)

  Сброс общего количества прочитанных/записанных byte в группе.

  **Форма вызова [`bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L14937):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбросьте количество byte, прочитанных или записанных в grp, как указано в bufferevent_rate_limit_group_reset_totals().

  </details>

  **Реализация C:** [bufferevent_ratelim.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1076)

  Источник: [bufferevent.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1010) · [LMX adapter: net.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14931) · [bufferevent.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1017) · [LMX adapter: net.lm2:14931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14931)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9a7bf1a6e7778e83).

  <a id="reading-method-capi_9a7bf1a6e7778e83"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11009)

  Измените настройки ограничения скорости для данной группы ограничения скорости.

  **Форма вызова [`bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L11009):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-672)

  Источник: [bufferevent.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-832) · [LMX adapter: net.lm2:10999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10999) · [bufferevent.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-838) · [LMX adapter: net.lm2:10999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10999)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_410138064b821df8).

  <a id="reading-method-capi_410138064b821df8"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11038)

  Измените наименьший такт, который мы готовы выделить любому отдельному буферному событию в группе для одновременного чтения или записи.

  **Форма вызова [`bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L11038):**

  ```lm2
  net.event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обоснование заключается в том, что из-за накладных расходов протокола TCP/IP  и поведения ядра, если группа ограничения скорости настолько ограничена в пропускной способности, что вы готовы отправлять только 1 byte за такт на каждое буферное событие, вы можете вместо этого захотеть группировать операции чтения и записи, чтобы вы отправляли N byte на 1/N буферных событий (выбранных случайно) каждый такт, поэтому вы по-прежнему отправляете в среднем byte 1 за такт на одно буферное событие, но вы не отправляете так много крошечных packet.

  Минимальная доля по умолчанию в настоящее время составляет 64 byte.

  Возвращает 0 в случае успеха, -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-703)

  Источник: [bufferevent.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-842) · [LMX adapter: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11028) · [bufferevent.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-859) · [LMX adapter: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11028)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ac10ff53b989e93).

  <a id="reading-method-capi_9ac10ff53b989e93"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L14763)

  Удалите 'bev' из текущей группы ограничения скорости (если таковая имеется).

  **Форма вызова [`bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L14763):**

  ```lm2
  net.event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-781)

  Источник: [bufferevent.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-883) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751) · [bufferevent.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-885) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6b6df8553b0a1abe).

  <a id="reading-method-capi_6b6df8553b0a1abe"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L11135)

  Установите ограничение скорости для события буфера 'bev' на значение, указанное в 'cfg'. Если 'cfg' равен NULL, отключите любое ограничение скорости событий для каждого буфера на 'bev'.

  **Форма вызова [`bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L11135):**

  ```lm2
  net.event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что только некоторые type буферных событий в настоящее время поддерживают ограничение скорости.
  Это: буферные события на основе socket (обычные и на основе IOCP) и буферные события на основе SSL.

  Возвращает 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-560)

  Источник: [bufferevent.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-796) · [LMX adapter: net.lm2:11125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11125) · [bufferevent.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-808) · [LMX adapter: net.lm2:11125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11125)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4cf86460fae63aa9).

  <a id="reading-method-capi_4cf86460fae63aa9"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L11276)

  Устанавливает водяные знаки для событий чтения и записи.

  **Форма вызова [`bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L11276):**

  ```lm2
  net.event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При вводе буферное событие не вызывает callback чтения пользователя, если в buffer нет данных хотя бы с нижним водяным знаком.	Если buffer чтения выходит за верхнюю границу, событие buffer прекращает чтение из сети.
  Но имейте в виду, что buffer ввода/чтения bufferevent может превысить верхний предел водяного знака (типичный пример — openssl bufferevent), поэтому вам не следует ретранслировать это.

  На выходе callback пользовательской записи вызывается всякий раз, когда буферизованные данные падают ниже нижнего уровня.  Фильтры, записывающие в этот buffer, будут стараться не записывать в этот buffer больше byte, чем позволяет верхний водяной знак, за исключением случаев очистки.

  Устанавливает водяные знаки

  </details>

  **Реализация C:** [bufferevent.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-594)

  Источник: [bufferevent.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-589) · [bufferevent.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-515) · [LMX adapter: net.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11266)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8544342c0102e0ac).

  <a id="reading-method-capi_8544342c0102e0ac"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L14948)

  Освободите все storage в 'cfg'.

  **Форма вызова [`ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L14948):**

  ```lm2
  net.event\libevent\ev_token_bucket_cfg_free(input_cfg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. 'cfg' в настоящее время не учитывает ссылки; освобождать его небезопасно, пока ни одно буферное событие не использует его.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-176)

  Источник: [bufferevent.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-788) · [LMX adapter: net.lm2:14942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14942) · [bufferevent.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-794) · [LMX adapter: net.lm2:14942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14942)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2634b817fef112ed).

  <a id="reading-method-capi_2634b817fef112ed"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L14137)

  Инициализируйте и верните новый object, чтобы настроить поведение буферных событий, ограничивающее скорость.

  **Форма вызова [`ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L14137):**

  ```lm2
  net.event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
  ```

  **Реализация C:** [bufferevent_ratelim.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-143)

  Источник: [bufferevent.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-766) · [LMX adapter: net.lm2:14124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14124) · [bufferevent.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-783) · [LMX adapter: net.lm2:14124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14124)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f0f94c534d83c796).

  <a id="reading-method-capi_f0f94c534d83c796"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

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

- [`net.event\bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L12857)

  Назначьте событие буфера конкретному event_base.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L12857):**

  ```lm2
  net.event\libevent\bufferevent_base_set(input_base input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что эту function поддерживают только события буфера socket.

  XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

  см.: bufferevent_new()

  </details>

  **Реализация C:** [bufferevent_sock.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-678)

  Источник: [bufferevent_sock.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-676) · [bufferevent.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-256) · [LMX adapter: net.lm2:12848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12848)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_63079a6cc73f92cf).

  <a id="reading-method-capi_63079a6cc73f92cf"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L14829)

  Открытый интерфейс для ручного уменьшения reference count буферного события.

  **Результат:** 1, если событие буфера было освобождено, в противном случае 0 (ссылка все еще присутствует)

  **Форма вызова [`bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L14829):**

  ```lm2
  net.event\libevent\bufferevent_decref(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предупреждение: убедитесь, что вы знаете, что делаете. В основном используется вместе с bufferevent_incref(). Это освободит все данные, связанные с событием буфера, если reference count достигнет 0.

  </details>

  **Реализация C:** [bufferevent.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-799)

  Источник: [bufferevent.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-580) · [LMX adapter: net.lm2:14822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14822) · [bufferevent.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-592) · [LMX adapter: net.lm2:14822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14822)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_231dd8c497b2bede).

  <a id="reading-method-capi_231dd8c497b2bede"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L11193)

  Отключите буферное событие.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L11193):**

  ```lm2
  net.event\libevent\bufferevent_disable(input_bufev input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_enable()

  </details>

  **Реализация C:** [bufferevent.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-573)

  Источник: [bufferevent.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-465) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184) · [bufferevent.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-474) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eb21bc36692ce9ad).

  <a id="reading-method-capi_eb21bc36692ce9ad"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L11201)

  Включите буферное событие.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L11201):**

  ```lm2
  net.event\libevent\bufferevent_enable(input_bufev input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_disable()

  </details>

  **Реализация C:** [bufferevent.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-482)

  Источник: [bufferevent.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-454) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184) · [bufferevent.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-463) · [LMX adapter: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5235980c9a2d842b).

  <a id="reading-method-capi_5235980c9a2d842b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L10890)

  Выделите новое буферное событие фильтрации поверх существующего буферного события.

  **Форма вызова [`bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L10890):**

  ```lm2
  net.event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
  ```

  **Реализация C:** [bufferevent_filter.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=ru#line-170)

  Источник: [bufferevent.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-707) · [LMX adapter: net.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10874) · [bufferevent.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-722) · [LMX adapter: net.lm2:10874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10874)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9bead9ae0eb671e6).

  <a id="reading-method-capi_9bead9ae0eb671e6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L11217)

  Запускает событие буфера для создания большего количества данных, если это возможно.

  **Результат:** -1 в случае сбоя, 0, если данные не были созданы, 1, если данные были созданы

  **Форма вызова [`bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L11217):**

  ```lm2
  net.event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
  ```

  **Реализация C:** [bufferevent.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-667)

  Источник: [bufferevent.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-609) · [LMX adapter: net.lm2:11206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11206) · [bufferevent.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-618) · [LMX adapter: net.lm2:11206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11206)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d603913774b76fe3).

  <a id="reading-method-capi_d603913774b76fe3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L14877)

  Освободите память, связанную со structure bufferevent.

  **Форма вызова [`bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L14877):**

  ```lm2
  net.event\libevent\bufferevent_free(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в буфере события есть ожидающие записи данные, они, вероятно, не будут сброшены до освобождения буферного события.

  </details>

  **Реализация C:** [bufferevent.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-806)

  Источник: [bufferevent.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-296) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872) · [bufferevent.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-305) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c775bc31b21defff).

  <a id="reading-method-capi_c775bc31b21defff"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L14786)

  Вернуть event_base, используемый буферным событием.

  **Форма вызова [`bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L14786):**

  ```lm2
  net.event\libevent\bufferevent_get_base(input_bev)
  ```

  **Реализация C:** [bufferevent.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-436)

  Источник: [bufferevent.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-270) · [LMX adapter: net.lm2:14780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14780) · [bufferevent.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-274) · [LMX adapter: net.lm2:14780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14780)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b0b92b2fa37a2319).

  <a id="reading-method-capi_b0b92b2fa37a2319"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L14868)

  Возвращает события, которые включены в данном буферном событии.

  **Результат:** Комбинация EV_READ | EV_WRITE

  **Форма вызова [`bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L14868):**

  ```lm2
  net.event\libevent\bufferevent_get_enabled(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-919)

  Источник: [bufferevent.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-476) · [LMX adapter: net.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14861) · [bufferevent.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-483) · [LMX adapter: net.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14861)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_09ca7f1d93ba06fa).

  <a id="reading-method-capi_09ca7f1d93ba06fa"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L14840)

  Возвращает input buffer.

  **Результат:** object evbuffer для input buffer

  **Форма вызова [`bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L14840):**

  ```lm2
  net.event\libevent\bufferevent_get_input(input_bufev)
  ```

  <a id="worked-capi_145f0c07779ef50b"></a>
  **Пример на LMX · `bufferevent_get_input`**

  Сохраним адрес, возвращённый `bufferevent_get_input`, и проверим его перед обращением к данным.

  ```lm2
  address :@net.event\libevent\struct_evbuffer net.event\libevent\bufferevent_get_input(bufev)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь не должен устанавливать callback для этого buffer.

  </details>

  **Реализация C:** [bufferevent.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-424)

  Источник: [bufferevent.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-427) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14833) · [bufferevent.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-437) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14833)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_145f0c07779ef50b).

  <a id="reading-method-capi_145f0c07779ef50b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L14717)

  Получите текущий предел размера для одной операции чтения.

  **Форма вызова [`bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L14717):**

  ```lm2
  net.event\libevent\bufferevent_get_max_single_read(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-883)

  Источник: [bufferevent.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-907) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711) · [bufferevent.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-909) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ad3412f6cb97319).

  <a id="reading-method-capi_9ad3412f6cb97319"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L14723)

  Получите текущий предел размера для одной операции записи.

  **Форма вызова [`bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L14723):**

  ```lm2
  net.event\libevent\bufferevent_get_max_single_write(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-894)

  Источник: [bufferevent.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-911) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711) · [bufferevent.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-913) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cc42169eb1ca6d58).

  <a id="reading-method-capi_cc42169eb1ca6d58"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L14728)

  **Форма вызова [`bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L14728):**

  ```lm2
  net.event\libevent\bufferevent_get_max_to_read(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-905)

  Источник: [bufferevent.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-933) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_288c3718784a0513).

  <a id="reading-method-capi_288c3718784a0513"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L14733)

  **Форма вызова [`bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L14733):**

  ```lm2
  net.event\libevent\bufferevent_get_max_to_write(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-915)

  Источник: [bufferevent.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-935) · [LMX adapter: net.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14711)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2cc847475b14e168).

  <a id="reading-method-capi_2cc847475b14e168"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L14796)

  Возвращает самую последнюю ошибку OpenSSL, зарегистрированную в событии буфера SSL.

  **Форма вызова [`bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L14796):**

  ```lm2
  net.event\libevent\bufferevent_get_openssl_error(input_bev)
  ```

  Источник: [bufferevent_ssl.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-124) · [LMX adapter: net.lm2:14790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14790) · [bufferevent_ssl.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-126) · [LMX adapter: net.lm2:14790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14790)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6e5f080e43b1b99a).

  <a id="reading-method-capi_6e5f080e43b1b99a"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L14847)

  Возвращает output buffer.

  **Результат:** object evbuffer для output buffer

  **Форма вызова [`bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L14847):**

  ```lm2
  net.event\libevent\bufferevent_get_output(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь не должен устанавливать callback для этого buffer.

  При использовании фильтров их необходимо запускать вручную, если были манипуляции с output buffer.

  </details>

  **Реализация C:** [bufferevent.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-430)

  Источник: [bufferevent.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-439) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14833) · [bufferevent.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-452) · [LMX adapter: net.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14833)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c8f682a6417e9807).

  <a id="reading-method-capi_c8f682a6417e9807"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L14434)

  Возвращает приоритет буферного события.

  **Форма вызова [`bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L14434):**

  ```lm2
  net.event\libevent\bufferevent_get_priority(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поддерживается только для событий буфера socket.

  </details>

  **Реализация C:** [bufferevent.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-442)

  Источник: [bufferevent.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-288) · [LMX adapter: net.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14428) · [bufferevent.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-294) · [LMX adapter: net.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14428)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_938ebc88556700c2).

  <a id="reading-method-capi_938ebc88556700c2"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L14807)

  Возвращает базовое событие буфера, связанное с событием буфера (если событие буфера является оболочкой), или NULL, если базовое событие буфера отсутствует.

  **Форма вызова [`bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L14807):**

  ```lm2
  net.event\libevent\bufferevent_get_underlying(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-929)

  Источник: [bufferevent.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-365) · [LMX adapter: net.lm2:14800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14800) · [bufferevent.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-370) · [LMX adapter: net.lm2:14800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14800)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8c88fb34c150bcf1).

  <a id="reading-method-capi_8c88fb34c150bcf1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L11075)

  Получает callback для буферного события.

  **Форма вызова [`bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L11075):**

  ```lm2
  net.event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: buffervent_setcb()

  </details>

  **Реализация C:** [bufferevent.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-404)

  Источник: [bufferevent.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-327) · [LMX adapter: net.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11059) · [bufferevent.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-342) · [LMX adapter: net.lm2:11059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11059)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ffccff559e52d5d3).

  <a id="reading-method-capi_ffccff559e52d5d3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L14818)

  Возвращает file descriptor, связанный с событием буфера, или -1, если с событием буфера не связан ни один file descriptor.

  **Форма вызова [`bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L14818):**

  ```lm2
  net.event\libevent\bufferevent_getfd(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-880)

  Источник: [bufferevent.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-358) · [LMX adapter: net.lm2:14811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14811) · [bufferevent.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-363) · [LMX adapter: net.lm2:14811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14811)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3f7450a88cd6114f).

  <a id="reading-method-capi_3f7450a88cd6114f"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L14884)

  Открытый интерфейс для ручного увеличения reference count буферного события. Это полезно в ситуациях, когда пользователь может ссылаться на буферное событие где-то еще (неизвестно libevent).

  **Форма вызова [`bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L14884):**

  ```lm2
  net.event\libevent\bufferevent_incref(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-815)

  Источник: [bufferevent.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-569) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872) · [bufferevent.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-578) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c0ec99ec19cb6454).

  <a id="reading-method-capi_c0ec99ec19cb6454"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L14890)

  Получите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

  **Форма вызова [`bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L14890):**

  ```lm2
  net.event\libevent\bufferevent_lock(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Только для использования пользовательскими программами; внутри мы должны вызывать либо bufferevent_incref_and_lock_(), либо BEV_LOCK.

  </details>

  **Реализация C:** [bufferevent.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1027)

  Источник: [bufferevent.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1024) · [bufferevent.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-554) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f2aca39eb986df91).

  <a id="reading-method-capi_f2aca39eb986df91"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L10483)

  Создайте новое буферное событие для fd.

  **Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

  **Форма вызова [`bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L10483):**

  ```lm2
  net.event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устарела.  Вместо этого используйте bufferevent_socket_new и bufferevent_set_callbacks.

  Libevent предоставляет абстракцию поверх обычных callback событий.
  Эта абстракция называется буферизованным событием.  Буферизованное событие предоставляет входные и output buffer, которые автоматически заполняются и опустошаются.  Пользователь буферизованного события больше не имеет дело непосредственно с вводом-выводом, а вместо этого читает входные данные и записывает в output buffer.

  После инициализации structure bufferevent можно повторно использовать с помощью bufferevent_enable() и bufferevent_disable().

  Если чтение включено, событие bufferevent попытается прочитать file descriptor и вызвать callback чтения.  callback записи выполняется всякий раз, когда output buffer опустошается ниже нижней границы записи, которая по умолчанию равна 0.

  Если используются несколько баз, перед первым включением события buffer необходимо вызвать bufferevent_base_set().

  устарела: эта function устарела, поскольку она использует текущую базу событий и поэтому может быть подвержена ошибкам в многопоточных программах.
  Вместо этого используйте bufferevent_socket_new().

  см.: bufferevent_base_set(), bufferevent_free()

  </details>

  **Реализация C:** [bufferevent_sock.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-559)

  Источник: [bufferevent_compat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-36) · [LMX adapter: net.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10467) · [bufferevent_compat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-78) · [LMX adapter: net.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10467)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b5c49ff44eb2cf5e).

  <a id="reading-method-capi_b5c49ff44eb2cf5e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12878)

  Создайте новое буферное событие SSL для отправки его данных через другое буферное событие.

  **Результат:** Новое событие буфера в случае успеха или NULL в случае неудачи.

  **Форма вызова [`bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12878):**

  ```lm2
  net.event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
  ```

  Источник: [bufferevent_ssl.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-56) · [LMX adapter: net.lm2:12862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12862) · [bufferevent_ssl.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-69) · [LMX adapter: net.lm2:12862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12862)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4b139712bbbdbb8).

  <a id="reading-method-capi_b4b139712bbbdbb8"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L14757)

  Контролируйте, как сообщать о некорректных отключениях SSL.

  **Форма вызова [`bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L14757):**

  ```lm2
  net.event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если партнер (или сеть, или злоумышленник) закрывает соединение TCP до закрытия канала SSL, а протокол SSL >= v3, это означает отключение "dirty".  Если allow_dirty_shutdown — 0 (по умолчанию), это отображается как BEV_EVENT_ERROR.

  Если вместо allow_dirty_shutdown=1, a о грязном отключении сообщается как BEV_EVENT_EOF.

  (Обратите внимание, что если протокол < SSLv3, вы всегда получите BEV_EVENT_EOF, поскольку SSL 2  и более ранние версии не могут распознать безопасный
  соединение близко от грязного.  Это одна из причин (среди многих) не использовать SSL 2.).

  </details>

  Источник: [bufferevent_ssl.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-93) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751) · [bufferevent_ssl.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-110) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_39a3f257e34dbd57).

  <a id="reading-method-capi_39a3f257e34dbd57"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L14857)

  Верните базовый object openssl SSL * для события буфера SSL.

  **Форма вызова [`bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L14857):**

  ```lm2
  net.event\libevent\bufferevent_openssl_get_ssl(input_bufev)
  ```

  Источник: [bufferevent_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-115) · [LMX adapter: net.lm2:14851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14851) · [bufferevent_ssl.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-118) · [LMX adapter: net.lm2:14851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14851)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cb8dd7f1d0e8c25e).

  <a id="reading-method-capi_cb8dd7f1d0e8c25e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L10948)

  **Форма вызова [`bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L10948):**

  ```lm2
  net.event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
  ```

  Источник: [bufferevent_ssl.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-112) · [LMX adapter: net.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10942)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_706283a598bf318c).

  <a id="reading-method-capi_706283a598bf318c"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12667)

  Создайте новое событие буфера SSL для отправки его данных через SSL * в socket.

  **Результат:** Новое буферное событие в случае успеха или NULL в случае неудачи.

  **Форма вызова [`bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12667):**

  ```lm2
  net.event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
  ```

  Источник: [bufferevent_ssl.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-75) · [LMX adapter: net.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12652) · [bufferevent_ssl.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-87) · [LMX adapter: net.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12652)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f7092a1ab731d29a).

  <a id="reading-method-capi_f7092a1ab731d29a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L14707)

  Учитывая одно буферное событие, возвращенное bufferevent_pair_new(), возвращает другое, если оно все еще существует. В противном случае возвращается NULL.

  **Форма вызова [`bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L14707):**

  ```lm2
  net.event\libevent\bufferevent_pair_get_partner(input_bev)
  ```

  **Реализация C:** [bufferevent_pair.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-340)

  Источник: [bufferevent.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-744) · [LMX adapter: net.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14700) · [bufferevent.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-749) · [LMX adapter: net.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14700)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6736d7c14271b3c2).

  <a id="reading-method-capi_6736d7c14271b3c2"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L12786)

  Выделите пару связанных буферных событий. События буфера ведут себя так же, как два instance bufferevent_sock, подключенные к противоположным концам пары сокетов(), за исключением того, что внутренняя пара сокетов не выделяется.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L12786):**

  ```lm2
  net.event\libevent\bufferevent_pair_new(input_base input_options input_pair)
  ```

  **Реализация C:** [bufferevent_pair.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-115)

  Источник: [bufferevent.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-730) · [LMX adapter: net.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12774) · [bufferevent.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-741) · [LMX adapter: net.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12774)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d20dd404394b1e79).

  <a id="reading-method-capi_d20dd404394b1e79"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L10961)

  Назначьте приоритет буферному событию.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L10961):**

  ```lm2
  net.event\libevent\bufferevent_priority_set(input_bufev input_pri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поддерживается только для событий буфера socket.

  XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

  </details>

  **Реализация C:** [bufferevent_sock.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-654)

  Источник: [bufferevent_sock.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-652) · [bufferevent.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-276) · [LMX adapter: net.lm2:10952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10952)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eeec07cfb0a8e9e3).

  <a id="reading-method-capi_eeec07cfb0a8e9e3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11054)

  Чтение данных из buffer buffer событий.

  **Результат:** объем прочитанных данных в byte.

  **Форма вызова [`bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L11054):**

  ```lm2
  net.event\libevent\bufferevent_read(input_bufev input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function bufferevent_read() используется для чтения данных из input buffer.

  </details>

  **Реализация C:** [bufferevent.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-470)

  Источник: [bufferevent.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-403) · [LMX adapter: net.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11043) · [bufferevent.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-414) · [LMX adapter: net.lm2:11043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11043)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_32316a48b363b8eb).

  <a id="reading-method-capi_32316a48b363b8eb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L11149)

  Считайте данные из buffer bufferevent в evbuffer. Это позволяет избежать копирования memory.

  **Результат:** 0 в случае успеха или -1 в случае возникновения ошибки.

  **Форма вызова [`bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L11149):**

  ```lm2
  net.event\libevent\bufferevent_read_buffer(input_bufev input_buf)
  ```

  **Реализация C:** [bufferevent.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-476)

  Источник: [bufferevent.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-416) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11140) · [bufferevent.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-425) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11140)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5065598a6f4c2f37).

  <a id="reading-method-capi_5065598a6f4c2f37"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L11289)

  Установите ограничение размера для одной операции чтения.

  **Форма вызова [`bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L11289):**

  ```lm2
  net.event\libevent\bufferevent_set_max_single_read(input_bev input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите значение 0 для разумного значения по умолчанию.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-855)

  Источник: [bufferevent.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-887) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11281) · [bufferevent.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-895) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11281)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_52506e8a1ad8b7a1).

  <a id="reading-method-capi_52506e8a1ad8b7a1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L11296)

  Установите ограничение размера для одной операции записи.

  **Форма вызова [`bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L11296):**

  ```lm2
  net.event\libevent\bufferevent_set_max_single_write(input_bev input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите значение 0 для разумного значения по умолчанию.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-869)

  Источник: [bufferevent.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-897) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11281) · [bufferevent.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-905) · [LMX adapter: net.lm2:11281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11281)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_30e01e461c606b03).

  <a id="reading-method-capi_30e01e461c606b03"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L11105)

  Установите timeout чтения и записи для буферного события.

  **Форма вызова [`bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L11105):**

  ```lm2
  net.event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  timeout буферного события сработает в первый раз, когда пройдет указанное количество времени с момента успешной операции чтения или записи, во время которой буферное событие пыталось выполнить чтение или запись.

  (Другими словами, если чтение или запись отключены или если операция чтения или записи буферного события была приостановлена из-за отсутствия данных для записи, недостаточной пропускной способности и т. д., timeout не активен. timeout становится активным только тогда, когда мы действительно хотим читать или писать.)

  Вызов bufferevent_enable или установка timeout для буферного события, timeout которого уже ожидает, сбрасывает его timeout.

  По истечении timeout соответствующая операция (EV_READ или EV_WRITE) становится неактивной до тех пор, пока вы не включите ее снова.  callback события буферного события вызывается с помощью BEV_EVENT_TIMEOUT|BEV_EVENT_READING  или BEV_EVENT_TIMEOUT|BEV_EVENT_WRITING..

  </details>

  **Реализация C:** [bufferevent.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-506)

  Источник: [bufferevent.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-485) · [LMX adapter: net.lm2:11096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11096) · [bufferevent.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-512) · [LMX adapter: net.lm2:11096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11096)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d86936f97c63cd68).

  <a id="reading-method-capi_d86936f97c63cd68"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L10869)

  Изменяет callback для буферного события.

  **Форма вызова [`bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L10869):**

  ```lm2
  net.event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_new()

  </details>

  **Реализация C:** [bufferevent.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-389)

  Источник: [bufferevent.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-308) · [LMX adapter: net.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10855) · [bufferevent.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-323) · [LMX adapter: net.lm2:10855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10855)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e2ca9b661a28719e).

  <a id="reading-method-capi_e2ca9b661a28719e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L10937)

  Изменяет file descriptor, с которым работает буферное событие. Не поддерживается для всех type буферных событий.

  **Форма вызова [`bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L10937):**

  ```lm2
  net.event\libevent\bufferevent_setfd(input_bufev input_fd)
  ```

  **Реализация C:** [bufferevent.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-865)

  Источник: [bufferevent.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-348) · [LMX adapter: net.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10929) · [bufferevent.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-356) · [LMX adapter: net.lm2:10929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10929)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5075b5a423cec1ec).

  <a id="reading-method-capi_5075b5a423cec1ec"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L10974)

  Установите timeout чтения и записи для буферизованного события.

  **Форма вызова [`bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L10974):**

  ```lm2
  net.event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устарело; используйте bufferevent_set_timeouts

  </details>

  **Реализация C:** [bufferevent.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-533)

  Источник: [bufferevent.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-531) · [bufferevent_compat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-82) · [LMX adapter: net.lm2:10966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10966)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_257869a5b452b88e).

  <a id="reading-method-capi_257869a5b452b88e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L11091)

  Запустите попытку подключения() с буферным событием на основе socket.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L11091):**

  ```lm2
  net.event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При успешном подключении будет вызван eventcb с установленным BEV_EVENT_CONNECTED.

  Если для буферного события еще не установлен socket, мы выделяем здесь новый socket и делаем его неблокирующим, прежде чем начать.

  Если адрес не указан, мы предполагаем, что socket уже подключается, и настраиваем событие буфера так, чтобы после завершения соединения было получено событие BEV_EVENT_CONNECTED.

  </details>

  **Реализация C:** [bufferevent_sock.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-384)

  Источник: [bufferevent.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-192) · [LMX adapter: net.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11080) · [bufferevent.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-212) · [LMX adapter: net.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11080)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8e11c81fc875ce47).

  <a id="reading-method-capi_8e11c81fc875ce47"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L11179)

  Разрешите имя хоста 'hostname' и подключитесь к нему, как в случае с bufferevent_socket_connect().

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  Распознаваемые format имен хостов:

  www.example.com	(hostname)
  1.2.3.4		(ipv4address)
  ::1		(ipv6address)
  [::1]		([ipv6address])

  Примечание по производительности: если вы не укажете evdns_base, эта function может заблокироваться, пока она ожидает ответа DNS.	 Вероятно, это не то, чего вы хотите.

  **Форма вызова [`bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L11179):**

  ```lm2
  net.event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [bufferevent_sock.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-501)

  Источник: [bufferevent.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-215) · [LMX adapter: net.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11162) · [bufferevent.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-242) · [LMX adapter: net.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11162)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_af1c99d06144c004).

  <a id="reading-method-capi_af1c99d06144c004"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.event\bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12627)

  Создайте новое событие буфера socket поверх существующего socket.

  **Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

  **Форма вызова [`bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L12627):**

  ```lm2
  net.event\libevent\bufferevent_socket_new(input_base input_fd input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_free()

  </details>

  **Реализация C:** [bufferevent_sock.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-348)

  Источник: [bufferevent.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-176) · [LMX adapter: net.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12614) · [bufferevent.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-190) · [LMX adapter: net.lm2:12614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12614)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_51690e70e7eca968).

  <a id="reading-method-capi_51690e70e7eca968"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L14776)

  Сообщает буферному событию начать повторное согласование SSL.

  **Форма вызова [`bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L14776):**

  ```lm2
  net.event\libevent\bufferevent_ssl_renegotiate(input_bev)
  ```

  Источник: [bufferevent_ssl.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-120) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751) · [bufferevent_ssl.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-122) · [LMX adapter: net.lm2:14751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14751)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4c97194268e08c2e).

  <a id="reading-method-capi_4c97194268e08c2e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L11231)

  Запускает callback данных буферного события.

  **Форма вызова [`bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L11231):**

  ```lm2
  net.event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function будет учитывать водяные знаки, если параметры не содержат BEV_TRIG_IGNORE_WATERMARKS. Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

  </details>

  **Реализация C:** [bufferevent.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-277)

  Источник: [bufferevent.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-637) · [LMX adapter: net.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11222) · [bufferevent.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-649) · [LMX adapter: net.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11222)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_142aef84ecf6949d).

  <a id="reading-method-capi_142aef84ecf6949d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L11244)

  Запускает callback события bufferevent.

  **Форма вызова [`bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L11244):**

  ```lm2
  net.event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

  </details>

  **Реализация C:** [bufferevent.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-301)

  Источник: [bufferevent.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-652) · [LMX adapter: net.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11235) · [bufferevent.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-662) · [LMX adapter: net.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_492b387935babc8f).

  <a id="reading-method-capi_492b387935babc8f"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L14896)

  Снимите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

  **Форма вызова [`bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L14896):**

  ```lm2
  net.event\libevent\bufferevent_unlock(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1033)

  Источник: [bufferevent.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-561) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872) · [bufferevent.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-566) · [LMX adapter: net.lm2:14872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14872)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_47ed4d90ae9b532c).

  <a id="reading-method-capi_47ed4d90ae9b532c"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L10906)

  Запись данных в buffer buffer событий.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L10906):**

  ```lm2
  net.event\libevent\bufferevent_write(input_bufev input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function bufferevent_write() можно использовать для записи данных в file descriptor.  Данные добавляются в output buffer и автоматически записываются в descriptor, когда он становится доступным для записи.

  см.: bufferevent_write_buffer()

  </details>

  **Реализация C:** [bufferevent.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-452)

  Источник: [bufferevent.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-372) · [LMX adapter: net.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10895) · [bufferevent.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-386) · [LMX adapter: net.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10895)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_764036394060779f).

  <a id="reading-method-capi_764036394060779f"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L11157)

  Запись данных из evbuffer в buffer bufferevent. В результате evbuffer опустошается.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L11157):**

  ```lm2
  net.event\libevent\bufferevent_write_buffer(input_bufev input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_write()

  </details>

  **Реализация C:** [bufferevent.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-461)

  Источник: [bufferevent.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-390) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11140) · [bufferevent.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-400) · [LMX adapter: net.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11140)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_34adc39941e45758).

  <a id="reading-method-capi_34adc39941e45758"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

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

- [`net.event\evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L11385)

  Добавить данные в конец evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L11385):**

  ```lm2
  net.event\libevent\evbuffer_add(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет данные в buffer событий

  </details>

  **Реализация C:** [buffer.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1735)

  Источник: [buffer.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1732) · [buffer.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-327) · [LMX adapter: net.lm2:11374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11374)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b0e425fd988ccb6a).

  <a id="reading-method-capi_b0e425fd988ccb6a"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15014)

  Переместите все данные из одного евбуфера в другой евбуфер.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L15014):**

  ```lm2
  net.event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это деструктивное дополнение.  Данные из одного buffer перемещаются в другой buffer.  Однако ненужных копий memory не происходит.

  см.: evbuffer_remove_buffer()

  </details>

  **Реализация C:** [buffer.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-966)

  Источник: [buffer.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-441) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15006) · [buffer.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-454) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7802a076827cbab9).

  <a id="reading-method-capi_7802a076827cbab9"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15022)

  Скопируйте данные из одного евбуфера в другой евбуфер.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L15022):**

  ```lm2
  net.event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это неразрушающее дополнение.  Данные из одного buffer копируются в другой buffer.  Однако ненужных копий memory не происходит.

  Обратите внимание, что buffer, уже содержащие ссылки на buffer, не могут быть добавлены к другим buffer.

  </details>

  **Реализация C:** [buffer.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1012)

  Источник: [buffer.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-456) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15006) · [buffer.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-470) · [LMX adapter: net.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d9b4a1cbd5ad969).

  <a id="reading-method-capi_2d9b4a1cbd5ad969"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L11711)

  Добавьте новый callback в evbuffer.

  **Результат:** handle callback в случае успеха или NULL в случае неудачи.

  **Форма вызова [`evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L11711):**

  ```lm2
  net.event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы evbuffer_add_cb() добавляют новые callback.  Чтобы удалить этот callback, позвоните evbuffer_remove_cb или evbuffer_remove_cb_entry.

  </details>

  **Реализация C:** [buffer.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3339)

  Источник: [buffer.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-895) · [LMX adapter: net.lm2:11699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11699) · [buffer.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-907) · [LMX adapter: net.lm2:11699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11699)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1d1e1a9cfb4eee91).

  <a id="reading-method-capi_1d1e1a9cfb4eee91"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L11831)

  Скопируйте данные из файла в evbuffer для записи в socket.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L11831):**

  ```lm2
  net.event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Если файл отправки доступен и установлен flag EVBUFFER_FLAG_DRAINS_TO_FD, он использует эти function.  В противном случае он пытается использовать mmap (или CreateFileMapping в Windows).

  function владеет полученным file descriptor и закроет его после завершения передачи данных.

  Результаты использования evbuffer_remove() или evbuffer_pullup() для evbuffers, данные которых были добавлены с помощью этой function, не определены.

  Для более детального управления используйте evbuffer_add_file_segment.

  </details>

  **Реализация C:** [buffer.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3301)

  Источник: [buffer.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-502) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11818) · [buffer.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-527) · [LMX adapter: net.lm2:11818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11818)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_624540f1d381286f).

  <a id="reading-method-capi_624540f1d381286f"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12019)

  Вставьте часть или весь evbuffer_file_segment в конец evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L12019):**

  ```lm2
  net.event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что parameter offset и длины этой function имеют значение, отличное от значений, предоставленных evbuffer_file_segment_new: при создании сегмента offset — это offset _внутри file_, а длина — это длина _segment_, тогда как при добавлении сегмента в evbuffer offset равно _внутри segment_, а длина — длина _part сегмента, который вы хотите использовать.

  Другими словами, если у вас есть KiB-файл 10 и вы создаете для него evbuffer_file_segment со offset 20 и длиной 1000, он будет ссылаться на byte 20..1019  включительно.  Если вы затем передадите этот сегмент в evbuffer_add_file_segment и укажете offset 20 и длину 50, вы добавите byte 40..99  включительно.

  </details>

  **Реализация C:** [buffer.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3199)

  Источник: [buffer.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-623) · [LMX adapter: net.lm2:12007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12007) · [buffer.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-646) · [LMX adapter: net.lm2:12007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12007)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f66bed401731c3e7).

  <a id="reading-method-capi_f66bed401731c3e7"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L12050)

  Добавить данные из 1 или более iovec в evbuffer.

  **Результат:** количество byte, успешно записанных в output buffer.

  **Форма вызова [`evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L12050):**

  ```lm2
  net.event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет количество byte, необходимых для structure iovec, и гарантирует, что все данные поместятся в одну цепочку. Может использоваться вместо функции, которая постоянно вызывает evbuffer_add() перед использованием для повышения производительности.

  </details>

  **Реализация C:** [buffer.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-635)

  Источник: [buffer.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1057) · [LMX adapter: net.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12039) · [buffer.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1071) · [LMX adapter: net.lm2:12039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12039)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4847650a7e057a14).

  <a id="reading-method-capi_4847650a7e057a14"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_printf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58)

  Добавьте отформатированную string в конец evbuffer.

  **Результат:** Количество добавленных byte в случае успеха или -1 в случае возникновения ошибки.

  **Форма вызова `evbuffer_add_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  string имеет формат printf.

  ... argument, которые будут переданы в printf(3)

  см.: evutil_printf(), evbuffer_add_vprintf()

  </details>

  **Реализация C:** [buffer.c:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2913)

  Источник: [buffer.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-649) · [Описание LMX: network_extra_libevent.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=ru#line-212) · [buffer.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-662) · [Описание LMX: network_extra_libevent.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_libevent.lmx&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c35aa7a491da2b58).

  <a id="reading-method-capi_c35aa7a491da2b58"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L11421)

  Ссылка на memory в евбуфер без копирования.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L11421):**

  ```lm2
  net.event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory должна оставаться действительной до тех пор, пока все добавленные данные не будут прочитаны.  Эта function сохраняет только ссылку на memory, фактически не создавая накладных расходов на копирование.

  </details>

  **Реализация C:** [buffer.c:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2926)

  Источник: [buffer.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-482) · [LMX adapter: net.lm2:11405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11405) · [buffer.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-498) · [LMX adapter: net.lm2:11405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11405)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_705c425142cd951b).

  <a id="reading-method-capi_705c425142cd951b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L11353)

  Добавьте string в формате va_list в конец evbuffer.

  **Результат:** Количество добавленных byte в случае успеха или -1 в случае возникновения ошибки.

  **Форма вызова [`evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L11353):**

  ```lm2
  net.event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
  ```

  **Реализация C:** [buffer.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2849)

  Источник: [buffer.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-668) · [LMX adapter: net.lm2:11342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11342) · [buffer.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-677) · [LMX adapter: net.lm2:11342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11342)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b99905c032e28617).

  <a id="reading-method-capi_b99905c032e28617"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11993)

  Измените flag, установленные для callback в buffer, удалив некоторые

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11993):**

  ```lm2
  net.event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
  ```

  **Реализация C:** [buffer.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3394)

  Источник: [buffer.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-948) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11982) · [buffer.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-956) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11982)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b8017abb69869fec).

  <a id="reading-method-capi_b8017abb69869fec"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12002)

  Измените flag, установленные для callback в buffer, добавив дополнительные.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12002):**

  ```lm2
  net.event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
  ```

  **Реализация C:** [buffer.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3382)

  Источник: [buffer.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-937) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11982) · [buffer.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-945) · [LMX adapter: net.lm2:11982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11982)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0f0d9298e468b4eb).

  <a id="reading-method-capi_0f0d9298e468b4eb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11661)

  Измените flag, установленные для evbuffer, удалив некоторые из них.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L11661):**

  ```lm2
  net.event\libevent\evbuffer_clear_flags(input_buf input_flags)
  ```

  **Реализация C:** [buffer.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-387)

  Источник: [buffer.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-217) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11652) · [buffer.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-225) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8c934c0bbb0246b6).

  <a id="reading-method-capi_8c934c0bbb0246b6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12035)

  Зафиксирует ранее зарезервированное пространство.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L12035):**

  ```lm2
  net.event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фиксирует часть пространства, ранее зарезервированного с помощью evbuffer_reserve_space().  После этого он становится доступен для чтения.

  Эта function может вернуть ошибку, если pointer в экстентах не совпадает с pointer, возвращаемым из evbuffer_reserve_space, или если данные были добавлены в buffer после того, как место было зарезервировано.

  Если вы хотите зафиксировать меньше данных, чем у вас есть зарезервированное пространство, измените pointer iov_len соответствующего экстента на меньшее значение.  Обратите внимание, что вы могли бы получить больше места, чем запрашивали, если бы оно было доступно!

  см.: evbuffer_reserve_space()

  </details>

  **Реализация C:** [buffer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-724)

  Источник: [buffer.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-302) · [LMX adapter: net.lm2:12024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12024) · [buffer.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-324) · [LMX adapter: net.lm2:12024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12024)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1237d10fcae842ab).

  <a id="reading-method-capi_1237d10fcae842ab"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L11876)

  Считайте данные из evbuffer и оставьте buffer без изменений.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L11876):**

  ```lm2
  net.event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  </details>

  **Реализация C:** [buffer.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1189)

  Источник: [buffer.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-353) · [LMX adapter: net.lm2:11865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11865) · [buffer.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-365) · [LMX adapter: net.lm2:11865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11865)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_028e2337c95b04e3).

  <a id="reading-method-capi_028e2337c95b04e3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L11894)

  Считайте данные из середины евбуфера и оставьте buffer без изменений.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L11894):**

  ```lm2
  net.event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  </details>

  **Реализация C:** [buffer.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1195)

  Источник: [buffer.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-367) · [LMX adapter: net.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11881) · [buffer.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-380) · [LMX adapter: net.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11881)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2f8e510e096b3774).

  <a id="reading-method-capi_2f8e510e096b3774"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L12117)

  Принудительно запускать все callback в evbuffer не сразу после изменения evbuffer, а изнутри event loop.

  **Форма вызова [`evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L12117):**

  ```lm2
  net.event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать для сериализации всех callback в один thread выполнения.

  </details>

  **Реализация C:** [buffer.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-411)

  Источник: [buffer.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1047) · [LMX adapter: net.lm2:12108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12108) · [buffer.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1055) · [LMX adapter: net.lm2:12108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12108)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d63eb49f4194c8ef).

  <a id="reading-method-capi_d63eb49f4194c8ef"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L12144)

  Удалить указанное количество byte данных из начала evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L12144):**

  ```lm2
  net.event\libevent\evbuffer_drain(input_buf input_len)
  ```

  **Реализация C:** [buffer.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1106)

  Источник: [buffer.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-684) · [LMX adapter: net.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12135) · [buffer.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-692) · [LMX adapter: net.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12135)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4b059911dfbbe405).

  <a id="reading-method-capi_4b059911dfbbe405"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L11845)

  Включите блокировку evbuffer, чтобы его можно было безопасно использовать несколькими thread одновременно.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L11845):**

  ```lm2
  net.event\libevent\evbuffer_enable_locking(input_buf input_lock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если lock включена, lock будет удерживаться при вызове callback.  Если вы не будете осторожны, это может привести к тупику.  Планируйте соответственно!

  </details>

  **Реализация C:** [buffer.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-424)

  Источник: [buffer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-161) · [LMX adapter: net.lm2:11836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11836) · [buffer.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-174) · [LMX adapter: net.lm2:11836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11836)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c44610cd7f8a0f1d).

  <a id="reading-method-capi_c44610cd7f8a0f1d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L12131)

  Расширяет доступное пространство в evbuffer.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L12131):**

  ```lm2
  net.event\libevent\evbuffer_expand(input_buf input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширяет доступное пространство в evbuffer как минимум до datlen, так что добавление дополнительных byte datlen не потребует каких-либо новых выделений.

  </details>

  **Реализация C:** [buffer.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2166)

  Источник: [buffer.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-251) · [LMX adapter: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12122) · [buffer.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-262) · [LMX adapter: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12122)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0389714bb2b23d99).

  <a id="reading-method-capi_0389714bb2b23d99"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L11790)

  Добавьте callback очистки и argument для callback в evbuffer_file_segment.

  **Форма вызова [`evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L11790):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback очистки будет вызван, когда больше не будет ссылок на evbuffer_file_segment.

  </details>

  **Реализация C:** [buffer.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3151)

  Источник: [buffer.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-612) · [LMX adapter: net.lm2:11780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11780) · [buffer.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-620) · [LMX adapter: net.lm2:11780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11780)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ae09cfaa3780e092).

  <a id="reading-method-capi_ae09cfaa3780e092"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15033)

  Бесплатно evbuffer_file_segment

  **Форма вызова [`evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L15033):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_free(input_seg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно безопасно вызывать, даже если сегмент был добавлен в один или несколько evbuffers.  evbuffer_file_segment не будет освобожден до тех пор, пока на него больше не останется ссылок.

  </details>

  **Реализация C:** [buffer.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3160)

  Источник: [buffer.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-602) · [LMX adapter: net.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15027) · [buffer.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-610) · [LMX adapter: net.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15027)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6ded1e3a9fff4faf).

  <a id="reading-method-capi_6ded1e3a9fff4faf"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L10600)

  Создайте и верните новый evbuffer_file_segment для чтения данных из файла и отправки их через evbuffer.

  **Результат:** новый evbuffer_file_segment или NULL в случае сбоя.

  **Форма вызова [`evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L10600):**

  ```lm2
  net.event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Там, где это возможно, он использует файл отправки или соединение.

  file descriptor не должен закрываться, пока какой-либо evbuffer использует этот сегмент.

  Результаты использования evbuffer_remove() или evbuffer_pullup() или любой другой function, которая считывает byte из evbuffer в любом evbuffer, содержащем вновь возвращенный сегмент, не определены, если вы не передадите flag EVBUF_FS_DISABLE_SENDFILE этой function.

  TODO(niels): мы можем добавить автоматическое преобразование в mmap, если используются evbuffer_remove() или evbuffer_pullup().

  </details>

  **Реализация C:** [buffer.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2969)

  Источник: [buffer.c:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2965) · [buffer.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-576) · [LMX adapter: net.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10587)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7cbec1fceb92412f).

  <a id="reading-method-capi_7cbec1fceb92412f"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L11369)

  Найдите string в evbuffer.

  **Результат:** pointer на начало string поиска или NULL, если поиск не удался.

  **Форма вызова [`evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L11369):**

  ```lm2
  net.event\libevent\evbuffer_find(input_buffer input_what input_len)
  ```

  **Реализация C:** [buffer.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2583)

  Источник: [buffer_compat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-99) · [LMX adapter: net.lm2:11358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11358) · [buffer_compat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-108) · [LMX adapter: net.lm2:11358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11358)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_643d7c7ed8f34ea6).

  <a id="reading-method-capi_643d7c7ed8f34ea6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L14958)

  Освободите память для evbuffer.

  **Форма вызова [`evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L14958):**

  ```lm2
  net.event\libevent\evbuffer_free(input_buf)
  ```

  **Реализация C:** [buffer.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-588)

  Источник: [buffer.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-153) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953) · [buffer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-159) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_11158103da0a59d2).

  <a id="reading-method-capi_11158103da0a59d2"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L11805)

  Предотвратите успешные вызовы, которые изменяют evbuffer. buffer может быть заморожен спереди, сзади или одновременно спереди и сзади.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L11805):**

  ```lm2
  net.event\libevent\evbuffer_freeze(input_buf input_at_front)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если передняя часть buffer заморожена, операции, которые сливают данные из передней части buffer или добавляют данные в buffer, завершатся неудачно, пока он не будет разморожен.   Если задний buffer заморожен, операции по добавлению данных из buffer завершатся неудачно, пока он не будет разморожен.

  </details>

  **Реализация C:** [buffer.c:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3406)

  Источник: [buffer.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1019) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11795) · [buffer.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1034) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11795)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e943363c3a6fc5d9).

  <a id="reading-method-capi_e943363c3a6fc5d9"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L14446)

  Возвращает количество смежных доступных byte в первой цепочке buffer.

  **Результат:** 0, если данные недоступны, в противном случае количество доступных byte в первой цепочке buffer.

  **Форма вызова [`evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L14446):**

  ```lm2
  net.event\libevent\evbuffer_get_contiguous_space(input_buf)
  ```

  <a id="worked-capi_b4d4af7d8f99346d"></a>
  **Пример на LMX · `evbuffer_get_contiguous_space`**

  Сверим ответ `evbuffer_get_contiguous_space` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t net.event\libevent\evbuffer_get_contiguous_space(buf)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно при обработке данных, которые могут быть разделены на несколько цепочек или все они могут находиться в первой цепочке.  Таким образом, можно избежать вызовов evbuffer_pullup(), которые вызывают перераспределение и копирование данных.

  </details>

  **Реализация C:** [buffer.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-621)

  Источник: [buffer.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-236) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14439) · [buffer.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-249) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14439)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4d4af7d8f99346d).

  <a id="reading-method-capi_b4d4af7d8f99346d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L14453)

  Возвращает общее количество byte, хранящихся в evbuffer

  **Результат:** количество byte, хранящихся в evbuffer

  **Форма вызова [`evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L14453):**

  ```lm2
  net.event\libevent\evbuffer_get_length(input_buf)
  ```

  **Реализация C:** [buffer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-607)

  Источник: [buffer.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-227) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14439) · [buffer.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-234) · [LMX adapter: net.lm2:14439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14439)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_72cf4e02aeee7df6).

  <a id="reading-method-capi_72cf4e02aeee7df6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L14964)

  Получите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

  **Форма вызова [`evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L14964):**

  ```lm2
  net.event\libevent\evbuffer_lock(input_buf)
  ```

  **Реализация C:** [buffer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-595)

  Источник: [buffer.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-176) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953) · [buffer.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-181) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ab5f7f8fca590f64).

  <a id="reading-method-capi_ab5f7f8fca590f64"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L14285)

  Выделите память для нового evbuffer.

  **Результат:** pointer на вновь выделенную структуру evbuffer или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L14285):**

  ```lm2
  net.event\libevent\evbuffer_new()
  ```

  **Реализация C:** [buffer.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-362)

  Источник: [buffer.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-145) · [LMX adapter: net.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14278) · [buffer.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-152) · [LMX adapter: net.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14278)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a3988625fe2c8b6e).

  <a id="reading-method-capi_a3988625fe2c8b6e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

  <a id="scenario-more_systems_event_split_lines"></a>
  **Читать строки, разделитель которых пришёл частями**

  В evbuffer сначала поступает «alpha» и возврат каретки, затем перевод строки и «beta». Строгий режим CRLF ждёт оба байта разделителя.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/network_extra_libevent.lm2"

  MoreSystemsEventSplitLines:
      return: int
      run:
          buffer :@net.event\libevent\struct_evbuffer net.event\libevent\evbuffer_new()
          standard.assert(buffer != 0)
          standard.assert(net.event\libevent\evbuffer_add(buffer "alpha\r" 6) = 0)
          length :size_t 0
          standard.assert(net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT()) = 0)
          standard.assert(net.event\libevent\evbuffer_add(buffer "\nbeta\r\n" 7) = 0)
          line :@char net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT())
          standard.assert(line != 0 && length = 5 && standard.strcmp(line "alpha") = 0)
          standard.free(line)
          line := net.event\libevent\evbuffer_readln(buffer @length network_extra_libevent.EVBUFFER_EOL_CRLF_STRICT())
          standard.assert(line != 0 && length = 4 && standard.strcmp(line "beta") = 0)
          standard.free(line)
          standard.assert(net.event\libevent\evbuffer_get_length(buffer) = 0)
          net.event\libevent\evbuffer_free(buffer)
          standard.puts("buffered lines = alpha, beta; remaining = 0")
          return: 0
  ```

  До получения LF готовой строки нет. Затем извлекаются «alpha» и «beta», а буфер становится пустым.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.lm3&lang=ru&ref=main#line-1)

- [`net.event\evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L11481)

  function для просмотра данных внутри evbuffer без их удаления или копирования.

  **Результат:** Необходимое количество экстентов.  Это может быть меньше, чем n_vec, если нам не нужны все данные evbuffer_iovecs, или больше, чем n_vec, если нам нужно больше, чтобы вернуть все запрошенные данные.

  **Форма вызова [`evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L11481):**

  ```lm2
  net.event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer на данные возвращаются путем заполнения array 'vec_out' pointer на один или несколько экстентов данных внутри buffer.

  Общий объем данных в экстентах, которые вы получаете обратно, может быть больше, чем вы запрашивали (если в последнем экстенте данных больше, чем вы запросили) или меньше (если вы не предоставили достаточное количество evbuffer_iovecs или если в buffer не так много данных, как вы просили).

  </details>

  **Реализация C:** [buffer.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2790)

  Источник: [buffer.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-825) · [LMX adapter: net.lm2:11461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11461) · [buffer.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-854) · [LMX adapter: net.lm2:11461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11461)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5660f15d3f8efe3e).

  <a id="reading-method-capi_5660f15d3f8efe3e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L11400)

  Добавляет данные в начало evbuffer

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L11400):**

  ```lm2
  net.event\libevent\evbuffer_prepend(input_buf input_data input_size)
  ```

  **Реализация C:** [buffer.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1832)

  Источник: [buffer.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-996) · [LMX adapter: net.lm2:11389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11389) · [buffer.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1006) · [LMX adapter: net.lm2:11389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11389)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_648ced87792f0757).

  <a id="reading-method-capi_648ced87792f0757"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L14993)

  Добавляет все данные из src evbuffer в начало dst evbuffer.

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L14993):**

  ```lm2
  net.event\libevent\evbuffer_prepend_buffer(input_dst input_src)
  ```

  **Реализация C:** [buffer.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1060)

  Источник: [buffer.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1008) · [LMX adapter: net.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14985) · [buffer.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1017) · [LMX adapter: net.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14985)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_34e127f50a504c0d).

  <a id="reading-method-capi_34e127f50a504c0d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L12087)

  Устанавливает pointer поиска в buffer в положение.

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L12087):**

  ```lm2
  net.event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Есть два способа использовать эту function: вы можете вызвать evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET), чтобы переместить 'pos' на позицию 'N' byte после начала buffer, или evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD), чтобы переместить 'pos' вперед на 'N' byte.

  Если evbuffer_ptr не инициализирован, эту function можно вызвать только с помощью EVBUFFER_PTR_SET.

  evbuffer_ptr может представлять любую позицию от начала buffer до позиции сразу после конца buffer.

  </details>

  **Реализация C:** [buffer.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2628)

  Источник: [buffer.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-780) · [LMX adapter: net.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12074) · [buffer.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-803) · [LMX adapter: net.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12074)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5c1392d6294477ea).

  <a id="reading-method-capi_5c1392d6294477ea"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L11436)

  Делает данные в начале evbuffer непрерывными.

  **Результат:** pointer на непрерывный array memory или NULL, если размер параметра запрашивает больше данных, чем присутствует в buffer.

  **Форма вызова [`evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L11436):**

  ```lm2
  net.event\libevent\evbuffer_pullup(input_buf input_size)
  ```

  **Реализация C:** [buffer.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1355)

  Источник: [buffer.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-983) · [LMX adapter: net.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11426) · [buffer.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-994) · [LMX adapter: net.lm2:11426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11426)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0a56f3c7e1d0dd23).

  <a id="reading-method-capi_0a56f3c7e1d0dd23"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L11775)

  Прочитайте file descriptor и сохраните результат в evbuffer.

  **Результат:** количество прочитанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L11775):**

  ```lm2
  net.event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO(niels): должна ли эта function возвращать ev_ssize_t и сколько принимать ev_ssize_t?

  см.: evbuffer_write()

  </details>

  **Реализация C:** [buffer.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2289)

  Источник: [buffer.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2286) · [buffer.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-724) · [LMX adapter: net.lm2:11763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11763)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_949c8ef7e4a95156).

  <a id="reading-method-capi_949c8ef7e4a95156"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L14981)

  Устаревший псевдоним для evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

  **Результат:** pointer на одну строку или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L14981):**

  ```lm2
  net.event\libevent\evbuffer_readline(input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает строку, оканчивающуюся либо '\r\n', '\n\r', либо '\r', либо '\n'.
  Возвращенный buffer должен быть освобожден вызываемым объектом.

  устарела: эта function признана устаревшей, поскольку ее поведение некорректно практически для любого протокола, а также потому, что она полностью включена в состав evbuffer_readln().

  </details>

  **Реализация C:** [buffer.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1473)

  Источник: [buffer.c:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1468) · [buffer_compat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-39) · [LMX adapter: net.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14974)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_86c5f9075ffbefcc).

  <a id="reading-method-capi_86c5f9075ffbefcc"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L11963)

  Прочитайте одну строку из evbuffer.

  **Результат:** pointer на одну строку или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L11963):**

  ```lm2
  net.event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает строку, оканчивающуюся EOL, как определено argument evbuffer_eol_style.  Возвращает вновь выделенную строку, завершающуюся нулем; вызывающая сторона должна освободить возвращаемое значение.  EOL не включен в возвращаемую строку.

  </details>

  **Реализация C:** [buffer.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1692)

  Источник: [buffer.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-423) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11951) · [buffer.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-438) · [LMX adapter: net.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11951)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ba96eb7180da3634).

  <a id="reading-method-capi_ba96eb7180da3634"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L11861)

  Считайте данные из evbuffer и очистите прочитанные byte.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L11861):**

  ```lm2
  net.event\libevent\evbuffer_remove(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  Считывает данные из buffer событий и сливает прочитанные byte.

  </details>

  **Реализация C:** [buffer.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1175)

  Источник: [buffer.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1173) · [buffer.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-339) · [LMX adapter: net.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11850)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c4b2d2df298741c6).

  <a id="reading-method-capi_c4b2d2df298741c6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L12103)

  Считайте данные из евбуфера в другой евбуфер, сливая byte из исходного buffer. Эта function позволяет избежать операций копирования, насколько это возможно.

  **Результат:** количество прочитанных byte

  **Форма вызова [`evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L12103):**

  ```lm2
  net.event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в src, buffer src полностью опорожняется.

  XXXX должен вернуть ev_ssize_t.

  </details>

  **Реализация C:** [buffer.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1265)

  Источник: [buffer.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1263) · [buffer.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-382) · [LMX adapter: net.lm2:12092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12092)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_814884cfe44fb79e).

  <a id="reading-method-capi_814884cfe44fb79e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L11695)

  Удалите callback из evbuffer, учитывая function и argument, использованные для его добавления.

  **Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

  **Форма вызова [`evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L11695):**

  ```lm2
  net.event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
  ```

  **Реализация C:** [buffer.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3365)

  Источник: [buffer.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-921) · [LMX adapter: net.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11684) · [buffer.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-928) · [LMX adapter: net.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11684)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d842805fe012271c).

  <a id="reading-method-capi_d842805fe012271c"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L11977)

  Удалить callback из евбуфера, учитывая handle, возвращенный из evbuffer_add_cb.

  **Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

  **Форма вызова [`evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L11977):**

  ```lm2
  net.event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function делает handle недействительным.

  </details>

  **Реализация C:** [buffer.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3354)

  Источник: [buffer.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-909) · [LMX adapter: net.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11968) · [buffer.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-918) · [LMX adapter: net.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11968)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9e885280a6afc133).

  <a id="reading-method-capi_9e885280a6afc133"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L11456)

  Резервирует место в последней цепочке или цепочках евбуфера.

  **Результат:** количество предоставленных экстентов или -1 в случае ошибки.

  **Форма вызова [`evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L11456):**

  ```lm2
  net.event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставляет пространство в последней цепочке или цепочках evbuffer, куда пользователь может произвольно записывать.  Пространство не станет доступным для чтения, пока оно не будет зафиксировано с помощью evbuffer_commit_space().

  Пространство доступно в виде одного или нескольких экстентов, представленных начальным pointer и длиной.  Вы можете сделать memory доступной только в одном экстенте.  Однако разрешение большего количества экстентов делает function более эффективной.

  Несколько последующих вызовов этой function сделают одно и то же пространство доступным до тех пор, пока не будет вызван evbuffer_commit_space().

  Делать что-либо, что перемещается по structure внутренней memory buffer, прежде чем зафиксировать пространство, является ошибкой.

  Примечание. В настоящее время код не использует более двух экстентов.
  Это может измениться в будущих версиях.

  см.: evbuffer_commit_space()

  </details>

  **Реализация C:** [buffer.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-671)

  Источник: [buffer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-264) · [LMX adapter: net.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11441) · [buffer.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-299) · [LMX adapter: net.lm2:11441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11441)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6dc354419e0f524e).

  <a id="reading-method-capi_6dc354419e0f524e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L11337)

  Найдите string в evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L11337):**

  ```lm2
  net.event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
  ```

  **Реализация C:** [buffer.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2720)

  Источник: [buffer.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-737) · [LMX adapter: net.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11323) · [buffer.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-749) · [LMX adapter: net.lm2:11323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11323)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c0a03c7647626e96).

  <a id="reading-method-capi_c0a03c7647626e96"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L12069)

  Найдите строку конца строки в evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения EOL в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L12069):**

  ```lm2
  net.event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
  ```

  **Реализация C:** [buffer.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1602)

  Источник: [buffer.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-806) · [LMX adapter: net.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12055) · [buffer.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-821) · [LMX adapter: net.lm2:12055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12055)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d1d5fe817e5b8610).

  <a id="reading-method-capi_d1d5fe817e5b8610"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L11318)

  Поиск string внутри части evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L11318):**

  ```lm2
  net.event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
  ```

  **Реализация C:** [buffer.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2726)

  Источник: [buffer.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-751) · [LMX adapter: net.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11301) · [buffer.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-766) · [LMX adapter: net.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11301)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eed07744eba6205b).

  <a id="reading-method-capi_eed07744eba6205b"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11669)

  Измените flag, установленные для evbuffer, добавив дополнительные.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L11669):**

  ```lm2
  net.event\libevent\evbuffer_set_flags(input_buf input_flags)
  ```

  **Реализация C:** [buffer.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-378)

  Источник: [buffer.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-208) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11652) · [buffer.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-216) · [LMX adapter: net.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e02238133067da18).

  <a id="reading-method-capi_e02238133067da18"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L11728)

  Замените все callback в evbuffer одним новым callback или удалите их.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L11728):**

  ```lm2
  net.event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы evbuffer_setcb() заменяют callback, установленные предыдущими вызовами.  Установка callback на NULL удаляет любой ранее установленный callback.

  устарела: эта function устарела, поскольку она очищает все предыдущие callback, установленные в evbuffer, что может привести к путанице в поведении, если несколько частей кода хотят добавить свои собственные callback в buffer.  Вместо этого используйте evbuffer_add(), evbuffer_del(),  и evbuffer_setflags() для управления собственными callback evbuffer, не мешая callback, установленным другими.

  </details>

  **Реализация C:** [buffer.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3317)

  Источник: [buffer_compat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-75) · [LMX adapter: net.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11716) · [buffer_compat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-96) · [LMX adapter: net.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11716)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c3661f1613d8897d).

  <a id="reading-method-capi_c3661f1613d8897d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L11813)

  Повторно включите вызовы, которые изменяют evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L11813):**

  ```lm2
  net.event\libevent\evbuffer_unfreeze(input_buf input_at_front)
  ```

  **Реализация C:** [buffer.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3418)

  Источник: [buffer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1035) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11795) · [buffer.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1044) · [LMX adapter: net.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11795)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c21ce1dd972764a5).

  <a id="reading-method-capi_c21ce1dd972764a5"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L14970)

  Снимите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

  **Форма вызова [`evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L14970):**

  ```lm2
  net.event\libevent\evbuffer_unlock(input_buf)
  ```

  **Реализация C:** [buffer.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-601)

  Источник: [buffer.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-183) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953) · [buffer.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-188) · [LMX adapter: net.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14953)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_63bb26fa61d84ce3).

  <a id="reading-method-capi_63bb26fa61d84ce3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L11742)

  Запишите содержимое evbuffer в file descriptor.

  **Результат:** количество записанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L11742):**

  ```lm2
  net.event\libevent\evbuffer_write(input_buffer input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Евбуфер будет опустошен после успешной записи byte.

  см.: evbuffer_read()

  </details>

  **Реализация C:** [buffer.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2577)

  Источник: [buffer.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-695) · [LMX adapter: net.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11733) · [buffer.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-706) · [LMX adapter: net.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11733)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_592aa37cf267c117).

  <a id="reading-method-capi_592aa37cf267c117"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L11758)

  Запишите часть содержимого evbuffer в file descriptor.

  **Результат:** количество записанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L11758):**

  ```lm2
  net.event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Евбуфер будет опустошен после успешной записи byte.

  см.: evbuffer_read()

  </details>

  **Реализация C:** [buffer.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2529)

  Источник: [buffer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-708) · [LMX adapter: net.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11747) · [buffer.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-721) · [LMX adapter: net.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11747)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5fc51324cb92d00d).

  <a id="reading-method-capi_5fc51324cb92d00d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L11621)

  **Форма вызова [`evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L11621):**

  ```lm2
  net.event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
  ```

  **Реализация C:** [event_tagging.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-271)

  Источник: [tag.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-80) · [LMX adapter: net.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11613)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_405e2b7e9a581187).

  <a id="reading-method-capi_405e2b7e9a581187"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Пример на LMX · `evbuffer_get_length`

В пустую очередь Libevent поместим три байта `abc` через `evbuffer_add`. Прочитаем размер очереди до извлечения данных.

```lm2
BytesQueued:
    const: queue :@net.event\libevent\struct_evbuffer
    return: size_t
    run:
        return: net.event\libevent\evbuffer_get_length(queue)
```

В очереди 3 байта. Запрос длины оставляет их доступными для последующего чтения.

[`evbuffer_get_length`](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_72cf4e02aeee7df6) · [Исходные данные](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L61)

**Практические примеры**

- [Читать строки, разделитель которых пришёл частями](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#scenario-more_systems_event_split_lines)
