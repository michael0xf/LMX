# Буферы и потоковый ввод-вывод

Буферы и потоковый ввод-вывод — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

evbuffer хранит последовательность байтов, а bufferevent связывает входной и выходной буферы с событиями обмена. Вход потребляют из буфера, выход добавляют в очередь; пороги и ограничения скорости управляют объёмом ожидающей работы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10293) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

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

- [`net\event\bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L12368)

  Добавьте 'bev' в список буферных событий, совокупное чтение и запись которых ограничено 'g'. Если 'g' — это NULL, удалите 'bev' из текущей группы.

  **Форма вызова [`bufferevent_add_to_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L12368):**

  ```lm2
  net\event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Буферное событие может одновременно принадлежать не более чем к одной группе ограничения скорости.
  Если 'bev' уже является member группы, он будет удален из старой группы перед добавлением в 'g'.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-735)

  Источник: [bufferevent.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-869) · [Адаптер LMX: net.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12358) · [bufferevent.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-880) · [Адаптер LMX: net.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12358)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4df48167934c523d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L12166)

  **Форма вызова [`bufferevent_decrement_read_limit`](../../docs/core_catalog/bindings/net.lm2#L12166):**

  ```lm2
  net\event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
  ```

  **Реализация C:** [bufferevent_ratelim.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-969)

  Источник: [bufferevent.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-957) · [Адаптер LMX: net.lm2:12159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12159) · [bufferevent.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-972) · [Адаптер LMX: net.lm2:12159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12159)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e0a4b18718b9785b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L12172)

  **Форма вызова [`bufferevent_decrement_write_limit`](../../docs/core_catalog/bindings/net.lm2#L12172):**

  ```lm2
  net\event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
  ```

  **Реализация C:** [bufferevent_ratelim.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-996)

  Источник: [bufferevent.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-974) · [Адаптер LMX: net.lm2:12159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12159)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d4cf0fa02e4a793e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15988)

  В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L15988):**

  ```lm2
  net\event\libevent\bufferevent_get_read_limit(input_bev)
  ```

  <a id="worked-capi_9dfc9d9b9482b5f5"></a>
  **Пример на LMX · `bufferevent_get_read_limit`**

  Соберём входные данные для `bufferevent_get_read_limit` в одном описании метода.

  ```lm2
  ReadBuffereventGetReadLimit:
      @net\event\libevent\struct_bufferevent: bev
      return: net\event\libevent\ev_ssize_t
      run:
          return: net\event\libevent\bufferevent_get_read_limit(bev)
  ```

  При вызове `run` получим значение типа `ev_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [bufferevent_ratelim.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-819)

  Источник: [bufferevent_ratelim.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-816) · [bufferevent.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-915) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9dfc9d9b9482b5f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L15672)

  **Форма вызова [`bufferevent_get_token_bucket_cfg`](../../docs/core_catalog/bindings/net.lm2#L15672):**

  ```lm2
  net\event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-925)

  Источник: [bufferevent.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-938) · [Адаптер LMX: net.lm2:15667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15667)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_18aef42f2e592723).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15995)

  Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L15995):**

  ```lm2
  net\event\libevent\bufferevent_get_write_limit(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-838)

  Источник: [bufferevent_ratelim.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-835) · [bufferevent.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-929) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f8bf0b727d8709ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L12509)

  Извлекает водяные знаки для событий чтения или записи. Возвращает ненулевое значение, если события содержат не только EV_READ или EV_WRITE. Возвращает ноль, если события равны EV_READ или EV_WRITE.

  **Форма вызова [`bufferevent_getwatermark`](../../docs/core_catalog/bindings/net.lm2#L12509):**

  ```lm2
  net\event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  **Реализация C:** [bufferevent.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-641)

  Источник: [bufferevent.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12497) · [bufferevent.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-551) · [Адаптер LMX: net.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12497)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_abf062d82d39df6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L12235)

  **Форма вызова [`bufferevent_rate_limit_group_decrement_read`](../../docs/core_catalog/bindings/net.lm2#L12235):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
  ```

  **Реализация C:** [bufferevent_ratelim.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1025)

  Источник: [bufferevent.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-977) · [Адаптер LMX: net.lm2:12227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12227) · [bufferevent.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-991) · [Адаптер LMX: net.lm2:12227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12227)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ba3dba401b5d422a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L12242)

  **Форма вызова [`bufferevent_rate_limit_group_decrement_write`](../../docs/core_catalog/bindings/net.lm2#L12242):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
  ```

  **Реализация C:** [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1045)

  Источник: [bufferevent.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-994) · [Адаптер LMX: net.lm2:12227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12227) · [bufferevent_ratelim.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9855b531485b6d51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L16175)

  Освободите группу, ограничивающую скорость. При вызове этой function в группе не должно быть участников.

  **Форма вызова [`bufferevent_rate_limit_group_free`](../../docs/core_catalog/bindings/net.lm2#L16175):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_free(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-724)

  Источник: [bufferevent.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-862) · [Адаптер LMX: net.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16169) · [bufferevent.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-867) · [Адаптер LMX: net.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16169)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d2ba573208e512e2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L16157)

  В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

  **Форма вызова [`bufferevent_rate_limit_group_get_read_limit`](../../docs/core_catalog/bindings/net.lm2#L16157):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-945)

  Источник: [bufferevent_ratelim.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-942) · [bufferevent.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-940) · [Адаптер LMX: net.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16149)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2988151a202248ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L12271)

  Проверьте общее количество byte, прочитанных/записанных в группе.

  **Форма вызова [`bufferevent_rate_limit_group_get_totals`](../../docs/core_catalog/bindings/net.lm2#L12271):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите для переменной, на которую указывает total_read_out, общее количество byte, когда-либо прочитанных в grp, а для переменной, на которую указывает total_written_out, — общее количество byte, когда-либо записанных в grp.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1065)

  Источник: [bufferevent.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-999) · [Адаптер LMX: net.lm2:12262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12262) · [bufferevent.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1006) · [Адаптер LMX: net.lm2:12262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12262)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d1d8f3645de34db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L16165)

  Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() — это, скорее всего, то, что вам нужно.

  **Форма вызова [`bufferevent_rate_limit_group_get_write_limit`](../../docs/core_catalog/bindings/net.lm2#L16165):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
  ```

  **Реализация C:** [bufferevent_ratelim.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-958)

  Источник: [bufferevent_ratelim.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-955) · [bufferevent.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-953) · [Адаптер LMX: net.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16149)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_98dcb7b8fada4f17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L14064)

  Создайте новую группу ограничения скорости для буферных событий. Группа ограничения скорости ограничивает максимальное количество отправленных и полученных byte в целом всеми ее буферными событиями.

  **Форма вызова [`bufferevent_rate_limit_group_new`](../../docs/core_catalog/bindings/net.lm2#L14064):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
  ```

  **Реализация C:** [bufferevent_ratelim.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-638)

  Источник: [bufferevent.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-811) · [Адаптер LMX: net.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14051) · [bufferevent.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-829) · [Адаптер LMX: net.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14051)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9b173be54831dae7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L16185)

  Сброс общего количества прочитанных/записанных byte в группе.

  **Форма вызова [`bufferevent_rate_limit_group_reset_totals`](../../docs/core_catalog/bindings/net.lm2#L16185):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбросьте количество byte, прочитанных или записанных в grp, как указано в bufferevent_rate_limit_group_reset_totals().

  </details>

  **Реализация C:** [bufferevent_ratelim.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1076)

  Источник: [bufferevent.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1010) · [Адаптер LMX: net.lm2:16179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16179) · [bufferevent.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-1017) · [Адаптер LMX: net.lm2:16179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16179)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9a7bf1a6e7778e83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L12257)

  Измените настройки ограничения скорости для данной группы ограничения скорости.

  **Форма вызова [`bufferevent_rate_limit_group_set_cfg`](../../docs/core_catalog/bindings/net.lm2#L12257):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-672)

  Источник: [bufferevent.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-832) · [Адаптер LMX: net.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12247) · [bufferevent.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-838) · [Адаптер LMX: net.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12247)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_410138064b821df8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L12286)

  Измените наименьший такт, который мы готовы выделить любому отдельному буферному событию в группе для одновременного чтения или записи.

  **Форма вызова [`bufferevent_rate_limit_group_set_min_share`](../../docs/core_catalog/bindings/net.lm2#L12286):**

  ```lm2
  net\event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обоснование заключается в том, что из-за накладных расходов протокола TCP/IP  и поведения ядра, если группа ограничения скорости настолько ограничена в пропускной способности, что вы готовы отправлять только 1 byte за такт на каждое буферное событие, вы можете вместо этого захотеть группировать операции чтения и записи, чтобы вы отправляли N byte на 1/N буферных событий (выбранных случайно) каждый такт, поэтому вы по-прежнему отправляете в среднем byte 1 за такт на одно буферное событие, но вы не отправляете так много крошечных packet.

  Минимальная доля по умолчанию в настоящее время составляет 64 byte.

  Возвращает 0 в случае успеха, -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-703)

  Источник: [bufferevent.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-842) · [Адаптер LMX: net.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12276) · [bufferevent.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-859) · [Адаптер LMX: net.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12276)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ac10ff53b989e93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L16011)

  Удалите 'bev' из текущей группы ограничения скорости (если таковая имеется).

  **Форма вызова [`bufferevent_remove_from_rate_limit_group`](../../docs/core_catalog/bindings/net.lm2#L16011):**

  ```lm2
  net\event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-781)

  Источник: [bufferevent.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-883) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999) · [bufferevent.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-885) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6b6df8553b0a1abe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L12383)

  Установите ограничение скорости для события буфера 'bev' на значение, указанное в 'cfg'. Если 'cfg' равен NULL, отключите любое ограничение скорости событий для каждого буфера на 'bev'.

  **Форма вызова [`bufferevent_set_rate_limit`](../../docs/core_catalog/bindings/net.lm2#L12383):**

  ```lm2
  net\event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что только некоторые type буферных событий в настоящее время поддерживают ограничение скорости.
  Это: буферные события на основе socket (обычные и на основе IOCP) и буферные события на основе SSL.

  Возвращает 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-560)

  Источник: [bufferevent.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-796) · [Адаптер LMX: net.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12373) · [bufferevent.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-808) · [Адаптер LMX: net.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12373)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4cf86460fae63aa9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L12524)

  Устанавливает водяные знаки для событий чтения и записи.

  **Форма вызова [`bufferevent_setwatermark`](../../docs/core_catalog/bindings/net.lm2#L12524):**

  ```lm2
  net\event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При вводе буферное событие не вызывает callback чтения пользователя, если в buffer нет данных хотя бы с нижним водяным знаком.	Если buffer чтения выходит за верхнюю границу, событие buffer прекращает чтение из сети.
  Но имейте в виду, что buffer ввода/чтения bufferevent может превысить верхний предел водяного знака (типичный пример — openssl bufferevent), поэтому вам не следует ретранслировать это.

  На выходе callback пользовательской записи вызывается всякий раз, когда буферизованные данные падают ниже нижнего уровня.  Фильтры, записывающие в этот buffer, будут стараться не записывать в этот buffer больше byte, чем позволяет верхний водяной знак, за исключением случаев очистки.

  Устанавливает водяные знаки

  </details>

  **Реализация C:** [bufferevent.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-594)

  Источник: [bufferevent.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-589) · [bufferevent.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-515) · [Адаптер LMX: net.lm2:12514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12514)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8544342c0102e0ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L16196)

  Освободите все storage в 'cfg'.

  **Форма вызова [`ev_token_bucket_cfg_free`](../../docs/core_catalog/bindings/net.lm2#L16196):**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_free(input_cfg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. 'cfg' в настоящее время не учитывает ссылки; освобождать его небезопасно, пока ни одно буферное событие не использует его.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-176)

  Источник: [bufferevent.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-788) · [Адаптер LMX: net.lm2:16190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16190) · [bufferevent.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-794) · [Адаптер LMX: net.lm2:16190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16190)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2634b817fef112ed).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L15385)

  Инициализируйте и верните новый object, чтобы настроить поведение буферных событий, ограничивающее скорость.

  **Форма вызова [`ev_token_bucket_cfg_new`](../../docs/core_catalog/bindings/net.lm2#L15385):**

  ```lm2
  net\event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
  ```

  **Реализация C:** [bufferevent_ratelim.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-143)

  Источник: [bufferevent.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-766) · [Адаптер LMX: net.lm2:15372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15372) · [bufferevent.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-783) · [Адаптер LMX: net.lm2:15372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15372)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f0f94c534d83c796).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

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

- [`net\event\bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L14105)

  Назначьте событие буфера конкретному event_base.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_base_set`](../../docs/core_catalog/bindings/net.lm2#L14105):**

  ```lm2
  net\event\libevent\bufferevent_base_set(input_base input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обратите внимание, что эту function поддерживают только события буфера socket.

  XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

  см.: bufferevent_new()

  </details>

  **Реализация C:** [bufferevent_sock.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-678)

  Источник: [bufferevent_sock.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-676) · [bufferevent.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-256) · [Адаптер LMX: net.lm2:14096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14096)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_63079a6cc73f92cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L16077)

  Открытый интерфейс для ручного уменьшения reference count буферного события.

  **Результат:** 1, если событие буфера было освобождено, в противном случае 0 (ссылка все еще присутствует)

  **Форма вызова [`bufferevent_decref`](../../docs/core_catalog/bindings/net.lm2#L16077):**

  ```lm2
  net\event\libevent\bufferevent_decref(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предупреждение: убедитесь, что вы знаете, что делаете. В основном используется вместе с bufferevent_incref(). Это освободит все данные, связанные с событием буфера, если reference count достигнет 0.

  </details>

  **Реализация C:** [bufferevent.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-799)

  Источник: [bufferevent.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:16070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16070) · [bufferevent.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-592) · [Адаптер LMX: net.lm2:16070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16070)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_231dd8c497b2bede).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L12441)

  Отключите буферное событие.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_disable`](../../docs/core_catalog/bindings/net.lm2#L12441):**

  ```lm2
  net\event\libevent\bufferevent_disable(input_bufev input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_enable()

  </details>

  **Реализация C:** [bufferevent.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-573)

  Источник: [bufferevent.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12432) · [bufferevent.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12432)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eb21bc36692ce9ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L12449)

  Включите буферное событие.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_enable`](../../docs/core_catalog/bindings/net.lm2#L12449):**

  ```lm2
  net\event\libevent\bufferevent_enable(input_bufev input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_disable()

  </details>

  **Реализация C:** [bufferevent.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-482)

  Источник: [bufferevent.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12432) · [bufferevent.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12432)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5235980c9a2d842b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12138)

  Выделите новое буферное событие фильтрации поверх существующего буферного события.

  **Форма вызова [`bufferevent_filter_new`](../../docs/core_catalog/bindings/net.lm2#L12138):**

  ```lm2
  net\event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
  ```

  **Реализация C:** [bufferevent_filter.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=ru#line-170)

  Источник: [bufferevent.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-707) · [Адаптер LMX: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12122) · [bufferevent.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-722) · [Адаптер LMX: net.lm2:12122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12122)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9bead9ae0eb671e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L12465)

  Запускает событие буфера для создания большего количества данных, если это возможно.

  **Результат:** -1 в случае сбоя, 0, если данные не были созданы, 1, если данные были созданы

  **Форма вызова [`bufferevent_flush`](../../docs/core_catalog/bindings/net.lm2#L12465):**

  ```lm2
  net\event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
  ```

  **Реализация C:** [bufferevent.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-667)

  Источник: [bufferevent.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12454) · [bufferevent.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-618) · [Адаптер LMX: net.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12454)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d603913774b76fe3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L16125)

  Освободите память, связанную со structure bufferevent.

  **Форма вызова [`bufferevent_free`](../../docs/core_catalog/bindings/net.lm2#L16125):**

  ```lm2
  net\event\libevent\bufferevent_free(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в буфере события есть ожидающие записи данные, они, вероятно, не будут сброшены до освобождения буферного события.

  </details>

  **Реализация C:** [bufferevent.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-806)

  Источник: [bufferevent.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120) · [bufferevent.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c775bc31b21defff).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L16034)

  Вернуть event_base, используемый буферным событием.

  **Форма вызова [`bufferevent_get_base`](../../docs/core_catalog/bindings/net.lm2#L16034):**

  ```lm2
  net\event\libevent\bufferevent_get_base(input_bev)
  ```

  **Реализация C:** [bufferevent.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-436)

  Источник: [bufferevent.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-270) · [Адаптер LMX: net.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16028) · [bufferevent.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-274) · [Адаптер LMX: net.lm2:16028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16028)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b0b92b2fa37a2319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L16116)

  Возвращает события, которые включены в данном буферном событии.

  **Результат:** Комбинация EV_READ | EV_WRITE

  **Форма вызова [`bufferevent_get_enabled`](../../docs/core_catalog/bindings/net.lm2#L16116):**

  ```lm2
  net\event\libevent\bufferevent_get_enabled(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-919)

  Источник: [bufferevent.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:16109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16109) · [bufferevent.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-483) · [Адаптер LMX: net.lm2:16109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16109)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_09ca7f1d93ba06fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L16088)

  Возвращает input buffer.

  **Результат:** object evbuffer для input buffer

  **Форма вызова [`bufferevent_get_input`](../../docs/core_catalog/bindings/net.lm2#L16088):**

  ```lm2
  net\event\libevent\bufferevent_get_input(input_bufev)
  ```

  <a id="worked-capi_145f0c07779ef50b"></a>
  **Пример на LMX · `bufferevent_get_input`**

  Сохраним адрес, возвращённый `bufferevent_get_input`, и проверим его перед обращением к данным.

  ```lm2
  @net\event\libevent\struct_evbuffer: address := net\event\libevent\bufferevent_get_input(bufev)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь не должен устанавливать callback для этого buffer.

  </details>

  **Реализация C:** [bufferevent.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-424)

  Источник: [bufferevent.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-427) · [Адаптер LMX: net.lm2:16081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16081) · [bufferevent.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:16081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16081)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_145f0c07779ef50b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L15965)

  Получите текущий предел размера для одной операции чтения.

  **Форма вызова [`bufferevent_get_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L15965):**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_read(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-883)

  Источник: [bufferevent.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-907) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959) · [bufferevent.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-909) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ad3412f6cb97319).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L15971)

  Получите текущий предел размера для одной операции записи.

  **Форма вызова [`bufferevent_get_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L15971):**

  ```lm2
  net\event\libevent\bufferevent_get_max_single_write(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-894)

  Источник: [bufferevent.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-911) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959) · [bufferevent.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-913) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cc42169eb1ca6d58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L15976)

  **Форма вызова [`bufferevent_get_max_to_read`](../../docs/core_catalog/bindings/net.lm2#L15976):**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_read(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-905)

  Источник: [bufferevent.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-933) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_288c3718784a0513).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L15981)

  **Форма вызова [`bufferevent_get_max_to_write`](../../docs/core_catalog/bindings/net.lm2#L15981):**

  ```lm2
  net\event\libevent\bufferevent_get_max_to_write(input_bev)
  ```

  **Реализация C:** [bufferevent_ratelim.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-915)

  Источник: [bufferevent.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-935) · [Адаптер LMX: net.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2cc847475b14e168).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L16044)

  Возвращает самую последнюю ошибку OpenSSL, зарегистрированную в событии буфера SSL.

  **Форма вызова [`bufferevent_get_openssl_error`](../../docs/core_catalog/bindings/net.lm2#L16044):**

  ```lm2
  net\event\libevent\bufferevent_get_openssl_error(input_bev)
  ```

  Источник: [bufferevent_ssl.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:16038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16038) · [bufferevent_ssl.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:16038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16038)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6e5f080e43b1b99a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L16095)

  Возвращает output buffer.

  **Результат:** object evbuffer для output buffer

  **Форма вызова [`bufferevent_get_output`](../../docs/core_catalog/bindings/net.lm2#L16095):**

  ```lm2
  net\event\libevent\bufferevent_get_output(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь не должен устанавливать callback для этого buffer.

  При использовании фильтров их необходимо запускать вручную, если были манипуляции с output buffer.

  </details>

  **Реализация C:** [bufferevent.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-430)

  Источник: [bufferevent.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:16081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16081) · [bufferevent.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-452) · [Адаптер LMX: net.lm2:16081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16081)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c8f682a6417e9807).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15682)

  Возвращает приоритет буферного события.

  **Форма вызова [`bufferevent_get_priority`](../../docs/core_catalog/bindings/net.lm2#L15682):**

  ```lm2
  net\event\libevent\bufferevent_get_priority(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поддерживается только для событий буфера socket.

  </details>

  **Реализация C:** [bufferevent.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-442)

  Источник: [bufferevent.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-288) · [Адаптер LMX: net.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15676) · [bufferevent.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15676)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_938ebc88556700c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L16055)

  Возвращает базовое событие буфера, связанное с событием буфера (если событие буфера является оболочкой), или NULL, если базовое событие буфера отсутствует.

  **Форма вызова [`bufferevent_get_underlying`](../../docs/core_catalog/bindings/net.lm2#L16055):**

  ```lm2
  net\event\libevent\bufferevent_get_underlying(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-929)

  Источник: [bufferevent.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-365) · [Адаптер LMX: net.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16048) · [bufferevent.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16048)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8c88fb34c150bcf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L12323)

  Получает callback для буферного события.

  **Форма вызова [`bufferevent_getcb`](../../docs/core_catalog/bindings/net.lm2#L12323):**

  ```lm2
  net\event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: buffervent_setcb()

  </details>

  **Реализация C:** [bufferevent.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-404)

  Источник: [bufferevent.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:12307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12307) · [bufferevent.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:12307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12307)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ffccff559e52d5d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L16066)

  Возвращает file descriptor, связанный с событием буфера, или -1, если с событием буфера не связан ни один file descriptor.

  **Форма вызова [`bufferevent_getfd`](../../docs/core_catalog/bindings/net.lm2#L16066):**

  ```lm2
  net\event\libevent\bufferevent_getfd(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-880)

  Источник: [bufferevent.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-358) · [Адаптер LMX: net.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16059) · [bufferevent.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-363) · [Адаптер LMX: net.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16059)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3f7450a88cd6114f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L16132)

  Открытый интерфейс для ручного увеличения reference count буферного события. Это полезно в ситуациях, когда пользователь может ссылаться на буферное событие где-то еще (неизвестно libevent).

  **Форма вызова [`bufferevent_incref`](../../docs/core_catalog/bindings/net.lm2#L16132):**

  ```lm2
  net\event\libevent\bufferevent_incref(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-815)

  Источник: [bufferevent.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120) · [bufferevent.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c0ec99ec19cb6454).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L16138)

  Получите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

  **Форма вызова [`bufferevent_lock`](../../docs/core_catalog/bindings/net.lm2#L16138):**

  ```lm2
  net\event\libevent\bufferevent_lock(input_bufev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Только для использования пользовательскими программами; внутри мы должны вызывать либо bufferevent_incref_and_lock_(), либо BEV_LOCK.

  </details>

  **Реализация C:** [bufferevent.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1027)

  Источник: [bufferevent.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1024) · [bufferevent.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f2aca39eb986df91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L11731)

  Создайте новое буферное событие для fd.

  **Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

  **Форма вызова [`bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L11731):**

  ```lm2
  net\event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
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

  Источник: [bufferevent_compat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-36) · [Адаптер LMX: net.lm2:11715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11715) · [bufferevent_compat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:11715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11715)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b5c49ff44eb2cf5e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L14126)

  Создайте новое буферное событие SSL для отправки его данных через другое буферное событие.

  **Результат:** Новое событие буфера в случае успеха или NULL в случае неудачи.

  **Форма вызова [`bufferevent_openssl_filter_new`](../../docs/core_catalog/bindings/net.lm2#L14126):**

  ```lm2
  net\event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
  ```

  Источник: [bufferevent_ssl.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:14110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14110) · [bufferevent_ssl.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:14110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14110)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4b139712bbbdbb8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L16005)

  Контролируйте, как сообщать о некорректных отключениях SSL.

  **Форма вызова [`bufferevent_openssl_get_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L16005):**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если партнер (или сеть, или злоумышленник) закрывает соединение TCP до закрытия канала SSL, а протокол SSL >= v3, это означает отключение "dirty".  Если allow_dirty_shutdown — 0 (по умолчанию), это отображается как BEV_EVENT_ERROR.

  Если вместо allow_dirty_shutdown=1, a о грязном отключении сообщается как BEV_EVENT_EOF.

  (Обратите внимание, что если протокол < SSLv3, вы всегда получите BEV_EVENT_EOF, поскольку SSL 2  и более ранние версии не могут распознать безопасный
  соединение близко от грязного.  Это одна из причин (среди многих) не использовать SSL 2.).

  </details>

  Источник: [bufferevent_ssl.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999) · [bufferevent_ssl.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_39a3f257e34dbd57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L16105)

  Верните базовый object openssl SSL * для события буфера SSL.

  **Форма вызова [`bufferevent_openssl_get_ssl`](../../docs/core_catalog/bindings/net.lm2#L16105):**

  ```lm2
  net\event\libevent\bufferevent_openssl_get_ssl(input_bufev)
  ```

  Источник: [bufferevent_ssl.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16099) · [bufferevent_ssl.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16099)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cb8dd7f1d0e8c25e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L12196)

  **Форма вызова [`bufferevent_openssl_set_allow_dirty_shutdown`](../../docs/core_catalog/bindings/net.lm2#L12196):**

  ```lm2
  net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
  ```

  Источник: [bufferevent_ssl.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:12190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12190)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_706283a598bf318c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13915)

  Создайте новое событие буфера SSL для отправки его данных через SSL * в socket.

  **Результат:** Новое буферное событие в случае успеха или NULL в случае неудачи.

  **Форма вызова [`bufferevent_openssl_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13915):**

  ```lm2
  net\event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
  ```

  Источник: [bufferevent_ssl.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:13900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13900) · [bufferevent_ssl.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:13900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13900)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f7092a1ab731d29a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L15955)

  Учитывая одно буферное событие, возвращенное bufferevent_pair_new(), возвращает другое, если оно все еще существует. В противном случае возвращается NULL.

  **Форма вызова [`bufferevent_pair_get_partner`](../../docs/core_catalog/bindings/net.lm2#L15955):**

  ```lm2
  net\event\libevent\bufferevent_pair_get_partner(input_bev)
  ```

  **Реализация C:** [bufferevent_pair.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-340)

  Источник: [bufferevent.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-744) · [Адаптер LMX: net.lm2:15948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15948) · [bufferevent.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:15948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15948)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6736d7c14271b3c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L14034)

  Выделите пару связанных буферных событий. События буфера ведут себя так же, как два instance bufferevent_sock, подключенные к противоположным концам пары сокетов(), за исключением того, что внутренняя пара сокетов не выделяется.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`bufferevent_pair_new`](../../docs/core_catalog/bindings/net.lm2#L14034):**

  ```lm2
  net\event\libevent\bufferevent_pair_new(input_base input_options input_pair)
  ```

  **Реализация C:** [bufferevent_pair.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-115)

  Источник: [bufferevent.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-730) · [Адаптер LMX: net.lm2:14022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14022) · [bufferevent.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-741) · [Адаптер LMX: net.lm2:14022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14022)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d20dd404394b1e79).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L12209)

  Назначьте приоритет буферному событию.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_priority_set`](../../docs/core_catalog/bindings/net.lm2#L12209):**

  ```lm2
  net\event\libevent\bufferevent_priority_set(input_bufev input_pri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поддерживается только для событий буфера socket.

  XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

  </details>

  **Реализация C:** [bufferevent_sock.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-654)

  Источник: [bufferevent_sock.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-652) · [bufferevent.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:12200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12200)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eeec07cfb0a8e9e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L12302)

  Чтение данных из buffer buffer событий.

  **Результат:** объем прочитанных данных в byte.

  **Форма вызова [`bufferevent_read`](../../docs/core_catalog/bindings/net.lm2#L12302):**

  ```lm2
  net\event\libevent\bufferevent_read(input_bufev input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function bufferevent_read() используется для чтения данных из input buffer.

  </details>

  **Реализация C:** [bufferevent.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-470)

  Источник: [bufferevent.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-403) · [Адаптер LMX: net.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12291) · [bufferevent.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-414) · [Адаптер LMX: net.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12291)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_32316a48b363b8eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L12397)

  Считайте данные из buffer bufferevent в evbuffer. Это позволяет избежать копирования memory.

  **Результат:** 0 в случае успеха или -1 в случае возникновения ошибки.

  **Форма вызова [`bufferevent_read_buffer`](../../docs/core_catalog/bindings/net.lm2#L12397):**

  ```lm2
  net\event\libevent\bufferevent_read_buffer(input_bufev input_buf)
  ```

  **Реализация C:** [bufferevent.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-476)

  Источник: [bufferevent.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:12388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12388) · [bufferevent.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-425) · [Адаптер LMX: net.lm2:12388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12388)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5065598a6f4c2f37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L12537)

  Установите ограничение размера для одной операции чтения.

  **Форма вызова [`bufferevent_set_max_single_read`](../../docs/core_catalog/bindings/net.lm2#L12537):**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_read(input_bev input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите значение 0 для разумного значения по умолчанию.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-855)

  Источник: [bufferevent.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-887) · [Адаптер LMX: net.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12529) · [bufferevent.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12529)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_52506e8a1ad8b7a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L12544)

  Установите ограничение размера для одной операции записи.

  **Форма вызова [`bufferevent_set_max_single_write`](../../docs/core_catalog/bindings/net.lm2#L12544):**

  ```lm2
  net\event\libevent\bufferevent_set_max_single_write(input_bev input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите значение 0 для разумного значения по умолчанию.

  Возвращайте 0 в случае успеха и -1 в случае неудачи.

  </details>

  **Реализация C:** [bufferevent_ratelim.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-869)

  Источник: [bufferevent.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-897) · [Адаптер LMX: net.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12529) · [bufferevent.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-905) · [Адаптер LMX: net.lm2:12529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12529)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_30e01e461c606b03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L12353)

  Установите timeout чтения и записи для буферного события.

  **Форма вызова [`bufferevent_set_timeouts`](../../docs/core_catalog/bindings/net.lm2#L12353):**

  ```lm2
  net\event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  timeout буферного события сработает в первый раз, когда пройдет указанное количество времени с момента успешной операции чтения или записи, во время которой буферное событие пыталось выполнить чтение или запись.

  (Другими словами, если чтение или запись отключены или если операция чтения или записи буферного события была приостановлена из-за отсутствия данных для записи, недостаточной пропускной способности и т. д., timeout не активен. timeout становится активным только тогда, когда мы действительно хотим читать или писать.)

  Вызов bufferevent_enable или установка timeout для буферного события, timeout которого уже ожидает, сбрасывает его timeout.

  По истечении timeout соответствующая операция (EV_READ или EV_WRITE) становится неактивной до тех пор, пока вы не включите ее снова.  callback события буферного события вызывается с помощью BEV_EVENT_TIMEOUT|BEV_EVENT_READING  или BEV_EVENT_TIMEOUT|BEV_EVENT_WRITING..

  </details>

  **Реализация C:** [bufferevent.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-506)

  Источник: [bufferevent.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12344) · [bufferevent.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12344)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d86936f97c63cd68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L12117)

  Изменяет callback для буферного события.

  **Форма вызова [`bufferevent_setcb`](../../docs/core_catalog/bindings/net.lm2#L12117):**

  ```lm2
  net\event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_new()

  </details>

  **Реализация C:** [bufferevent.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-389)

  Источник: [bufferevent.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:12103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12103) · [bufferevent.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-323) · [Адаптер LMX: net.lm2:12103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12103)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e2ca9b661a28719e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L12185)

  Изменяет file descriptor, с которым работает буферное событие. Не поддерживается для всех type буферных событий.

  **Форма вызова [`bufferevent_setfd`](../../docs/core_catalog/bindings/net.lm2#L12185):**

  ```lm2
  net\event\libevent\bufferevent_setfd(input_bufev input_fd)
  ```

  **Реализация C:** [bufferevent.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-865)

  Источник: [bufferevent.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-348) · [Адаптер LMX: net.lm2:12177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12177) · [bufferevent.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:12177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12177)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5075b5a423cec1ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L12222)

  Установите timeout чтения и записи для буферизованного события.

  **Форма вызова [`bufferevent_settimeout`](../../docs/core_catalog/bindings/net.lm2#L12222):**

  ```lm2
  net\event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устарело; используйте bufferevent_set_timeouts

  </details>

  **Реализация C:** [bufferevent.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-533)

  Источник: [bufferevent.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-531) · [bufferevent_compat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_compat.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:12214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12214)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_257869a5b452b88e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L12339)

  Запустите попытку подключения() с буферным событием на основе socket.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`bufferevent_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L12339):**

  ```lm2
  net\event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При успешном подключении будет вызван eventcb с установленным BEV_EVENT_CONNECTED.

  Если для буферного события еще не установлен socket, мы выделяем здесь новый socket и делаем его неблокирующим, прежде чем начать.

  Если адрес не указан, мы предполагаем, что socket уже подключается, и настраиваем событие буфера так, чтобы после завершения соединения было получено событие BEV_EVENT_CONNECTED.

  </details>

  **Реализация C:** [bufferevent_sock.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-384)

  Источник: [bufferevent.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-192) · [Адаптер LMX: net.lm2:12328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12328) · [bufferevent.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-212) · [Адаптер LMX: net.lm2:12328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12328)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8e11c81fc875ce47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L12427)

  Разрешите имя хоста 'hostname' и подключитесь к нему, как в случае с bufferevent_socket_connect().

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  Распознаваемые format имен хостов:

  www.example.com	(hostname)
  1.2.3.4		(ipv4address)
  ::1		(ipv6address)
  [::1]		([ipv6address])

  Примечание по производительности: если вы не укажете evdns_base, эта function может заблокироваться, пока она ожидает ответа DNS.	 Вероятно, это не то, чего вы хотите.

  **Форма вызова [`bufferevent_socket_connect_hostname`](../../docs/core_catalog/bindings/net.lm2#L12427):**

  ```lm2
  net\event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [bufferevent_sock.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-501)

  Источник: [bufferevent.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:12410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12410) · [bufferevent.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-242) · [Адаптер LMX: net.lm2:12410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12410)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_af1c99d06144c004).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13875)

  Создайте новое событие буфера socket поверх существующего socket.

  **Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

  **Форма вызова [`bufferevent_socket_new`](../../docs/core_catalog/bindings/net.lm2#L13875):**

  ```lm2
  net\event\libevent\bufferevent_socket_new(input_base input_fd input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_free()

  </details>

  **Реализация C:** [bufferevent_sock.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-348)

  Источник: [bufferevent.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-176) · [Адаптер LMX: net.lm2:13862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13862) · [bufferevent.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-190) · [Адаптер LMX: net.lm2:13862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13862)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_51690e70e7eca968).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L16024)

  Сообщает буферному событию начать повторное согласование SSL.

  **Форма вызова [`bufferevent_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L16024):**

  ```lm2
  net\event\libevent\bufferevent_ssl_renegotiate(input_bev)
  ```

  Источник: [bufferevent_ssl.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999) · [bufferevent_ssl.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent_ssl.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:15999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15999)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4c97194268e08c2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L12479)

  Запускает callback данных буферного события.

  **Форма вызова [`bufferevent_trigger`](../../docs/core_catalog/bindings/net.lm2#L12479):**

  ```lm2
  net\event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function будет учитывать водяные знаки, если параметры не содержат BEV_TRIG_IGNORE_WATERMARKS. Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

  </details>

  **Реализация C:** [bufferevent.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-277)

  Источник: [bufferevent.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-637) · [Адаптер LMX: net.lm2:12470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12470) · [bufferevent.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-649) · [Адаптер LMX: net.lm2:12470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12470)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_142aef84ecf6949d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L12492)

  Запускает callback события bufferevent.

  **Форма вызова [`bufferevent_trigger_event`](../../docs/core_catalog/bindings/net.lm2#L12492):**

  ```lm2
  net\event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

  </details>

  **Реализация C:** [bufferevent.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-301)

  Источник: [bufferevent.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-652) · [Адаптер LMX: net.lm2:12483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12483) · [bufferevent.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:12483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12483)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_492b387935babc8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L16144)

  Снимите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

  **Форма вызова [`bufferevent_unlock`](../../docs/core_catalog/bindings/net.lm2#L16144):**

  ```lm2
  net\event\libevent\bufferevent_unlock(input_bufev)
  ```

  **Реализация C:** [bufferevent.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1033)

  Источник: [bufferevent.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-561) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120) · [bufferevent.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-566) · [Адаптер LMX: net.lm2:16120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16120)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_47ed4d90ae9b532c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L12154)

  Запись данных в buffer buffer событий.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_write`](../../docs/core_catalog/bindings/net.lm2#L12154):**

  ```lm2
  net\event\libevent\bufferevent_write(input_bufev input_data input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function bufferevent_write() можно использовать для записи данных в file descriptor.  Данные добавляются в output buffer и автоматически записываются в descriptor, когда он становится доступным для записи.

  см.: bufferevent_write_buffer()

  </details>

  **Реализация C:** [bufferevent.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-452)

  Источник: [bufferevent.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:12143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12143) · [bufferevent.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-386) · [Адаптер LMX: net.lm2:12143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12143)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_764036394060779f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L12405)

  Запись данных из evbuffer в buffer bufferevent. В результате evbuffer опустошается.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`bufferevent_write_buffer`](../../docs/core_catalog/bindings/net.lm2#L12405):**

  ```lm2
  net\event\libevent\bufferevent_write_buffer(input_bufev input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: bufferevent_write()

  </details>

  **Реализация C:** [bufferevent.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-461)

  Источник: [bufferevent.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:12388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12388) · [bufferevent.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbufferevent.h&lang=ru#line-400) · [Адаптер LMX: net.lm2:12388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12388)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_34adc39941e45758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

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

- [`net\event\evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L12633)

  Добавить данные в конец evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_add`](../../docs/core_catalog/bindings/net.lm2#L12633):**

  ```lm2
  net\event\libevent\evbuffer_add(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет данные в buffer событий

  </details>

  **Реализация C:** [buffer.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1735)

  Источник: [buffer.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1732) · [buffer.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:12622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12622)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b0e425fd988ccb6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L16262)

  Переместите все данные из одного евбуфера в другой евбуфер.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_buffer`](../../docs/core_catalog/bindings/net.lm2#L16262):**

  ```lm2
  net\event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это деструктивное дополнение.  Данные из одного buffer перемещаются в другой buffer.  Однако ненужных копий memory не происходит.

  см.: evbuffer_remove_buffer()

  </details>

  **Реализация C:** [buffer.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-966)

  Источник: [buffer.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-441) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254) · [buffer.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7802a076827cbab9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L16270)

  Скопируйте данные из одного евбуфера в другой евбуфер.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_buffer_reference`](../../docs/core_catalog/bindings/net.lm2#L16270):**

  ```lm2
  net\event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это неразрушающее дополнение.  Данные из одного buffer копируются в другой buffer.  Однако ненужных копий memory не происходит.

  Обратите внимание, что buffer, уже содержащие ссылки на buffer, не могут быть добавлены к другим buffer.

  </details>

  **Реализация C:** [buffer.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1012)

  Источник: [buffer.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-456) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254) · [buffer.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d9b4a1cbd5ad969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L12959)

  Добавьте новый callback в evbuffer.

  **Результат:** handle callback в случае успеха или NULL в случае неудачи.

  **Форма вызова [`evbuffer_add_cb`](../../docs/core_catalog/bindings/net.lm2#L12959):**

  ```lm2
  net\event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы evbuffer_add_cb() добавляют новые callback.  Чтобы удалить этот callback, позвоните evbuffer_remove_cb или evbuffer_remove_cb_entry.

  </details>

  **Реализация C:** [buffer.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3339)

  Источник: [buffer.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12947) · [buffer.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-907) · [Адаптер LMX: net.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12947)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1d1e1a9cfb4eee91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L13079)

  Скопируйте данные из файла в evbuffer для записи в socket.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_file`](../../docs/core_catalog/bindings/net.lm2#L13079):**

  ```lm2
  net\event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Если файл отправки доступен и установлен flag EVBUFFER_FLAG_DRAINS_TO_FD, он использует эти function.  В противном случае он пытается использовать mmap (или CreateFileMapping в Windows).

  function владеет полученным file descriptor и закроет его после завершения передачи данных.

  Результаты использования evbuffer_remove() или evbuffer_pullup() для evbuffers, данные которых были добавлены с помощью этой function, не определены.

  Для более детального управления используйте evbuffer_add_file_segment.

  </details>

  **Реализация C:** [buffer.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3301)

  Источник: [buffer.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:13066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13066) · [buffer.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-527) · [Адаптер LMX: net.lm2:13066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13066)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_624540f1d381286f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L13267)

  Вставьте часть или весь evbuffer_file_segment в конец evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_add_file_segment`](../../docs/core_catalog/bindings/net.lm2#L13267):**

  ```lm2
  net\event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что parameter offset и длины этой function имеют значение, отличное от значений, предоставленных evbuffer_file_segment_new: при создании сегмента offset — это offset _внутри file_, а длина — это длина _segment_, тогда как при добавлении сегмента в evbuffer offset равно _внутри segment_, а длина — длина _part сегмента, который вы хотите использовать.

  Другими словами, если у вас есть KiB-файл 10 и вы создаете для него evbuffer_file_segment со offset 20 и длиной 1000, он будет ссылаться на byte 20..1019  включительно.  Если вы затем передадите этот сегмент в evbuffer_add_file_segment и укажете offset 20 и длину 50, вы добавите byte 40..99  включительно.

  </details>

  **Реализация C:** [buffer.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3199)

  Источник: [buffer.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:13255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13255) · [buffer.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-646) · [Адаптер LMX: net.lm2:13255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13255)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f66bed401731c3e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L13298)

  Добавить данные из 1 или более iovec в evbuffer.

  **Результат:** количество byte, успешно записанных в output buffer.

  **Форма вызова [`evbuffer_add_iovec`](../../docs/core_catalog/bindings/net.lm2#L13298):**

  ```lm2
  net\event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет количество byte, необходимых для structure iovec, и гарантирует, что все данные поместятся в одну цепочку. Может использоваться вместо функции, которая постоянно вызывает evbuffer_add() перед использованием для повышения производительности.

  </details>

  **Реализация C:** [buffer.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-635)

  Источник: [buffer.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1057) · [Адаптер LMX: net.lm2:13287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13287) · [buffer.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1071) · [Адаптер LMX: net.lm2:13287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13287)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4847650a7e057a14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_printf`](../../docs/core_catalog/bindings/help/network_extra_libevent.md#method-capi_c35aa7a491da2b58)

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

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L12669)

  Ссылка на memory в евбуфер без копирования.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_add_reference`](../../docs/core_catalog/bindings/net.lm2#L12669):**

  ```lm2
  net\event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memory должна оставаться действительной до тех пор, пока все добавленные данные не будут прочитаны.  Эта function сохраняет только ссылку на memory, фактически не создавая накладных расходов на копирование.

  </details>

  **Реализация C:** [buffer.c:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2926)

  Источник: [buffer.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-482) · [Адаптер LMX: net.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12653) · [buffer.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-498) · [Адаптер LMX: net.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_705c425142cd951b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L12601)

  Добавьте string в формате va_list в конец evbuffer.

  **Результат:** Количество добавленных byte в случае успеха или -1 в случае возникновения ошибки.

  **Форма вызова [`evbuffer_add_vprintf`](../../docs/core_catalog/bindings/net.lm2#L12601):**

  ```lm2
  net\event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
  ```

  **Реализация C:** [buffer.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2849)

  Источник: [buffer.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-668) · [Адаптер LMX: net.lm2:12590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12590) · [buffer.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-677) · [Адаптер LMX: net.lm2:12590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12590)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b99905c032e28617).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L13241)

  Измените flag, установленные для callback в buffer, удалив некоторые

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_cb_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L13241):**

  ```lm2
  net\event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
  ```

  **Реализация C:** [buffer.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3394)

  Источник: [buffer.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-948) · [Адаптер LMX: net.lm2:13230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13230) · [buffer.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-956) · [Адаптер LMX: net.lm2:13230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13230)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b8017abb69869fec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13250)

  Измените flag, установленные для callback в buffer, добавив дополнительные.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_cb_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13250):**

  ```lm2
  net\event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
  ```

  **Реализация C:** [buffer.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3382)

  Источник: [buffer.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-937) · [Адаптер LMX: net.lm2:13230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13230) · [buffer.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-945) · [Адаптер LMX: net.lm2:13230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13230)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0f0d9298e468b4eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12909)

  Измените flag, установленные для evbuffer, удалив некоторые из них.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_clear_flags`](../../docs/core_catalog/bindings/net.lm2#L12909):**

  ```lm2
  net\event\libevent\evbuffer_clear_flags(input_buf input_flags)
  ```

  **Реализация C:** [buffer.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-387)

  Источник: [buffer.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-217) · [Адаптер LMX: net.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12900) · [buffer.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12900)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8c934c0bbb0246b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L13283)

  Зафиксирует ранее зарезервированное пространство.

  **Результат:** 0 в случае успеха, -1 в случае ошибки.

  **Форма вызова [`evbuffer_commit_space`](../../docs/core_catalog/bindings/net.lm2#L13283):**

  ```lm2
  net\event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фиксирует часть пространства, ранее зарезервированного с помощью evbuffer_reserve_space().  После этого он становится доступен для чтения.

  Эта function может вернуть ошибку, если pointer в экстентах не совпадает с pointer, возвращаемым из evbuffer_reserve_space, или если данные были добавлены в buffer после того, как место было зарезервировано.

  Если вы хотите зафиксировать меньше данных, чем у вас есть зарезервированное пространство, измените pointer iov_len соответствующего экстента на меньшее значение.  Обратите внимание, что вы могли бы получить больше места, чем запрашивали, если бы оно было доступно!

  см.: evbuffer_reserve_space()

  </details>

  **Реализация C:** [buffer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-724)

  Источник: [buffer.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:13272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13272) · [buffer.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:13272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13272)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1237d10fcae842ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L13124)

  Считайте данные из evbuffer и оставьте buffer без изменений.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_copyout`](../../docs/core_catalog/bindings/net.lm2#L13124):**

  ```lm2
  net\event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  </details>

  **Реализация C:** [buffer.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1189)

  Источник: [buffer.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-353) · [Адаптер LMX: net.lm2:13113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13113) · [buffer.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-365) · [Адаптер LMX: net.lm2:13113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13113)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_028e2337c95b04e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L13142)

  Считайте данные из середины евбуфера и оставьте buffer без изменений.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_copyout_from`](../../docs/core_catalog/bindings/net.lm2#L13142):**

  ```lm2
  net\event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  </details>

  **Реализация C:** [buffer.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1195)

  Источник: [buffer.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-367) · [Адаптер LMX: net.lm2:13129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13129) · [buffer.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:13129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13129)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2f8e510e096b3774).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13365)

  Принудительно запускать все callback в evbuffer не сразу после изменения evbuffer, а изнутри event loop.

  **Форма вызова [`evbuffer_defer_callbacks`](../../docs/core_catalog/bindings/net.lm2#L13365):**

  ```lm2
  net\event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать для сериализации всех callback в один thread выполнения.

  </details>

  **Реализация C:** [buffer.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-411)

  Источник: [buffer.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1047) · [Адаптер LMX: net.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13356) · [buffer.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1055) · [Адаптер LMX: net.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13356)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d63eb49f4194c8ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L13392)

  Удалить указанное количество byte данных из начала evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_drain`](../../docs/core_catalog/bindings/net.lm2#L13392):**

  ```lm2
  net\event\libevent\evbuffer_drain(input_buf input_len)
  ```

  **Реализация C:** [buffer.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1106)

  Источник: [buffer.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-684) · [Адаптер LMX: net.lm2:13383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13383) · [buffer.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-692) · [Адаптер LMX: net.lm2:13383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13383)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4b059911dfbbe405).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L13093)

  Включите блокировку evbuffer, чтобы его можно было безопасно использовать несколькими thread одновременно.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_enable_locking`](../../docs/core_catalog/bindings/net.lm2#L13093):**

  ```lm2
  net\event\libevent\evbuffer_enable_locking(input_buf input_lock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если lock включена, lock будет удерживаться при вызове callback.  Если вы не будете осторожны, это может привести к тупику.  Планируйте соответственно!

  </details>

  **Реализация C:** [buffer.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-424)

  Источник: [buffer.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:13084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13084) · [buffer.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:13084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13084)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c44610cd7f8a0f1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L13379)

  Расширяет доступное пространство в evbuffer.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_expand`](../../docs/core_catalog/bindings/net.lm2#L13379):**

  ```lm2
  net\event\libevent\evbuffer_expand(input_buf input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширяет доступное пространство в evbuffer как минимум до datlen, так что добавление дополнительных byte datlen не потребует каких-либо новых выделений.

  </details>

  **Реализация C:** [buffer.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2166)

  Источник: [buffer.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-251) · [Адаптер LMX: net.lm2:13370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13370) · [buffer.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-262) · [Адаптер LMX: net.lm2:13370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13370)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0389714bb2b23d99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L13038)

  Добавьте callback очистки и argument для callback в evbuffer_file_segment.

  **Форма вызова [`evbuffer_file_segment_add_cleanup_cb`](../../docs/core_catalog/bindings/net.lm2#L13038):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback очистки будет вызван, когда больше не будет ссылок на evbuffer_file_segment.

  </details>

  **Реализация C:** [buffer.c:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3151)

  Источник: [buffer.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-612) · [Адаптер LMX: net.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13028) · [buffer.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13028)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ae09cfaa3780e092).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L16281)

  Бесплатно evbuffer_file_segment

  **Форма вызова [`evbuffer_file_segment_free`](../../docs/core_catalog/bindings/net.lm2#L16281):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_free(input_seg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно безопасно вызывать, даже если сегмент был добавлен в один или несколько evbuffers.  evbuffer_file_segment не будет освобожден до тех пор, пока на него больше не останется ссылок.

  </details>

  **Реализация C:** [buffer.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3160)

  Источник: [buffer.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16275) · [buffer.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-610) · [Адаптер LMX: net.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16275)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6ded1e3a9fff4faf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L11848)

  Создайте и верните новый evbuffer_file_segment для чтения данных из файла и отправки их через evbuffer.

  **Результат:** новый evbuffer_file_segment или NULL в случае сбоя.

  **Форма вызова [`evbuffer_file_segment_new`](../../docs/core_catalog/bindings/net.lm2#L11848):**

  ```lm2
  net\event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Там, где это возможно, он использует файл отправки или соединение.

  file descriptor не должен закрываться, пока какой-либо evbuffer использует этот сегмент.

  Результаты использования evbuffer_remove() или evbuffer_pullup() или любой другой function, которая считывает byte из evbuffer в любом evbuffer, содержащем вновь возвращенный сегмент, не определены, если вы не передадите flag EVBUF_FS_DISABLE_SENDFILE этой function.

  TODO(niels): мы можем добавить автоматическое преобразование в mmap, если используются evbuffer_remove() или evbuffer_pullup().

  </details>

  **Реализация C:** [buffer.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2969)

  Источник: [buffer.c:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2965) · [buffer.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:11835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11835)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7cbec1fceb92412f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L12617)

  Найдите string в evbuffer.

  **Результат:** pointer на начало string поиска или NULL, если поиск не удался.

  **Форма вызова [`evbuffer_find`](../../docs/core_catalog/bindings/net.lm2#L12617):**

  ```lm2
  net\event\libevent\evbuffer_find(input_buffer input_what input_len)
  ```

  **Реализация C:** [buffer.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2583)

  Источник: [buffer_compat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12606) · [buffer_compat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12606)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_643d7c7ed8f34ea6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L16206)

  Освободите память для evbuffer.

  **Форма вызова [`evbuffer_free`](../../docs/core_catalog/bindings/net.lm2#L16206):**

  ```lm2
  net\event\libevent\evbuffer_free(input_buf)
  ```

  **Реализация C:** [buffer.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-588)

  Источник: [buffer.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-153) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201) · [buffer.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_11158103da0a59d2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L13053)

  Предотвратите успешные вызовы, которые изменяют evbuffer. buffer может быть заморожен спереди, сзади или одновременно спереди и сзади.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_freeze`](../../docs/core_catalog/bindings/net.lm2#L13053):**

  ```lm2
  net\event\libevent\evbuffer_freeze(input_buf input_at_front)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если передняя часть buffer заморожена, операции, которые сливают данные из передней части buffer или добавляют данные в buffer, завершатся неудачно, пока он не будет разморожен.   Если задний buffer заморожен, операции по добавлению данных из buffer завершатся неудачно, пока он не будет разморожен.

  </details>

  **Реализация C:** [buffer.c:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3406)

  Источник: [buffer.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1019) · [Адаптер LMX: net.lm2:13043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13043) · [buffer.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1034) · [Адаптер LMX: net.lm2:13043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13043)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e943363c3a6fc5d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L15694)

  Возвращает количество смежных доступных byte в первой цепочке buffer.

  **Результат:** 0, если данные недоступны, в противном случае количество доступных byte в первой цепочке buffer.

  **Форма вызова [`evbuffer_get_contiguous_space`](../../docs/core_catalog/bindings/net.lm2#L15694):**

  ```lm2
  net\event\libevent\evbuffer_get_contiguous_space(input_buf)
  ```

  <a id="worked-capi_b4d4af7d8f99346d"></a>
  **Пример на LMX · `evbuffer_get_contiguous_space`**

  Сверим ответ `evbuffer_get_contiguous_space` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := net\event\libevent\evbuffer_get_contiguous_space(buf)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно при обработке данных, которые могут быть разделены на несколько цепочек или все они могут находиться в первой цепочке.  Таким образом, можно избежать вызовов evbuffer_pullup(), которые вызывают перераспределение и копирование данных.

  </details>

  **Реализация C:** [buffer.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-621)

  Источник: [buffer.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-236) · [Адаптер LMX: net.lm2:15687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15687) · [buffer.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-249) · [Адаптер LMX: net.lm2:15687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15687)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b4d4af7d8f99346d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L15701)

  Возвращает общее количество byte, хранящихся в evbuffer

  **Результат:** количество byte, хранящихся в evbuffer

  **Форма вызова [`evbuffer_get_length`](../../docs/core_catalog/bindings/net.lm2#L15701):**

  ```lm2
  net\event\libevent\evbuffer_get_length(input_buf)
  ```

  **Реализация C:** [buffer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-607)

  Источник: [buffer.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-227) · [Адаптер LMX: net.lm2:15687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15687) · [buffer.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-234) · [Адаптер LMX: net.lm2:15687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15687)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_72cf4e02aeee7df6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L16212)

  Получите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

  **Форма вызова [`evbuffer_lock`](../../docs/core_catalog/bindings/net.lm2#L16212):**

  ```lm2
  net\event\libevent\evbuffer_lock(input_buf)
  ```

  **Реализация C:** [buffer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-595)

  Источник: [buffer.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-176) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201) · [buffer.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-181) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ab5f7f8fca590f64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L15533)

  Выделите память для нового evbuffer.

  **Результат:** pointer на вновь выделенную структуру evbuffer или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_new`](../../docs/core_catalog/bindings/net.lm2#L15533):**

  ```lm2
  net\event\libevent\evbuffer_new()
  ```

  **Реализация C:** [buffer.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-362)

  Источник: [buffer.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:15526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15526) · [buffer.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:15526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15526)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a3988625fe2c8b6e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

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
          @net\event\libevent\struct_evbuffer: buffer := net\event\libevent\evbuffer_new()
          Standard\assert(buffer != 0)
          Standard\assert(net\event\libevent\evbuffer_add(buffer "alpha\r" 6) = 0)
          size_t: length := 0
          Standard\assert(net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT()) = 0)
          Standard\assert(net\event\libevent\evbuffer_add(buffer "\nbeta\r\n" 7) = 0)
          @char: line := net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT())
          Standard\assert(line != 0 && length = 5 && Standard\strcmp(line "alpha") = 0)
          Standard\free(line)
          line := net\event\libevent\evbuffer_readln(buffer @length EventNative\EVBUFFER_EOL_CRLF_STRICT())
          Standard\assert(line != 0 && length = 4 && Standard\strcmp(line "beta") = 0)
          Standard\free(line)
          Standard\assert(net\event\libevent\evbuffer_get_length(buffer) = 0)
          net\event\libevent\evbuffer_free(buffer)
          Standard\puts("buffered lines = alpha, beta; remaining = 0")
          return: 0
  ```

  До получения LF готовой строки нет. Затем извлекаются «alpha» и «beta», а буфер становится пустым.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_event_split_lines.lm3&lang=ru&ref=main#line-1)

- [`net\event\evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L12729)

  function для просмотра данных внутри evbuffer без их удаления или копирования.

  **Результат:** Необходимое количество экстентов.  Это может быть меньше, чем n_vec, если нам не нужны все данные evbuffer_iovecs, или больше, чем n_vec, если нам нужно больше, чтобы вернуть все запрошенные данные.

  **Форма вызова [`evbuffer_peek`](../../docs/core_catalog/bindings/net.lm2#L12729):**

  ```lm2
  net\event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer на данные возвращаются путем заполнения array 'vec_out' pointer на один или несколько экстентов данных внутри buffer.

  Общий объем данных в экстентах, которые вы получаете обратно, может быть больше, чем вы запрашивали (если в последнем экстенте данных больше, чем вы запросили) или меньше (если вы не предоставили достаточное количество evbuffer_iovecs или если в buffer не так много данных, как вы просили).

  </details>

  **Реализация C:** [buffer.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2790)

  Источник: [buffer.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-825) · [Адаптер LMX: net.lm2:12709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12709) · [buffer.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-854) · [Адаптер LMX: net.lm2:12709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12709)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5660f15d3f8efe3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L12648)

  Добавляет данные в начало evbuffer

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_prepend`](../../docs/core_catalog/bindings/net.lm2#L12648):**

  ```lm2
  net\event\libevent\evbuffer_prepend(input_buf input_data input_size)
  ```

  **Реализация C:** [buffer.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1832)

  Источник: [buffer.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-996) · [Адаптер LMX: net.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12637) · [buffer.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1006) · [Адаптер LMX: net.lm2:12637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12637)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_648ced87792f0757).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L16241)

  Добавляет все данные из src evbuffer в начало dst evbuffer.

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_prepend_buffer`](../../docs/core_catalog/bindings/net.lm2#L16241):**

  ```lm2
  net\event\libevent\evbuffer_prepend_buffer(input_dst input_src)
  ```

  **Реализация C:** [buffer.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1060)

  Источник: [buffer.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1008) · [Адаптер LMX: net.lm2:16233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16233) · [buffer.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1017) · [Адаптер LMX: net.lm2:16233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16233)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_34e127f50a504c0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L13335)

  Устанавливает pointer поиска в buffer в положение.

  **Результат:** 0 в случае успеха или -1 в противном случае.

  **Форма вызова [`evbuffer_ptr_set`](../../docs/core_catalog/bindings/net.lm2#L13335):**

  ```lm2
  net\event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Есть два способа использовать эту function: вы можете вызвать evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET), чтобы переместить 'pos' на позицию 'N' byte после начала buffer, или evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD), чтобы переместить 'pos' вперед на 'N' byte.

  Если evbuffer_ptr не инициализирован, эту function можно вызвать только с помощью EVBUFFER_PTR_SET.

  evbuffer_ptr может представлять любую позицию от начала buffer до позиции сразу после конца buffer.

  </details>

  **Реализация C:** [buffer.c:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2628)

  Источник: [buffer.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-780) · [Адаптер LMX: net.lm2:13322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13322) · [buffer.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-803) · [Адаптер LMX: net.lm2:13322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13322)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5c1392d6294477ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L12684)

  Делает данные в начале evbuffer непрерывными.

  **Результат:** pointer на непрерывный array memory или NULL, если размер параметра запрашивает больше данных, чем присутствует в buffer.

  **Форма вызова [`evbuffer_pullup`](../../docs/core_catalog/bindings/net.lm2#L12684):**

  ```lm2
  net\event\libevent\evbuffer_pullup(input_buf input_size)
  ```

  **Реализация C:** [buffer.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1355)

  Источник: [buffer.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12674) · [buffer.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-994) · [Адаптер LMX: net.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12674)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0a56f3c7e1d0dd23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L13023)

  Прочитайте file descriptor и сохраните результат в evbuffer.

  **Результат:** количество прочитанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_read`](../../docs/core_catalog/bindings/net.lm2#L13023):**

  ```lm2
  net\event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO(niels): должна ли эта function возвращать ev_ssize_t и сколько принимать ev_ssize_t?

  см.: evbuffer_write()

  </details>

  **Реализация C:** [buffer.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2289)

  Источник: [buffer.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2286) · [buffer.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-724) · [Адаптер LMX: net.lm2:13011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13011)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_949c8ef7e4a95156).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L16229)

  Устаревший псевдоним для evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

  **Результат:** pointer на одну строку или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_readline`](../../docs/core_catalog/bindings/net.lm2#L16229):**

  ```lm2
  net\event\libevent\evbuffer_readline(input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает строку, оканчивающуюся либо '\r\n', '\n\r', либо '\r', либо '\n'.
  Возвращенный buffer должен быть освобожден вызываемым объектом.

  устарела: эта function признана устаревшей, поскольку ее поведение некорректно практически для любого протокола, а также потому, что она полностью включена в состав evbuffer_readln().

  </details>

  **Реализация C:** [buffer.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1473)

  Источник: [buffer.c:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1468) · [buffer_compat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-39) · [Адаптер LMX: net.lm2:16222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16222)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_86c5f9075ffbefcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L13211)

  Прочитайте одну строку из evbuffer.

  **Результат:** pointer на одну строку или NULL, если произошла ошибка

  **Форма вызова [`evbuffer_readln`](../../docs/core_catalog/bindings/net.lm2#L13211):**

  ```lm2
  net\event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает строку, оканчивающуюся EOL, как определено argument evbuffer_eol_style.  Возвращает вновь выделенную строку, завершающуюся нулем; вызывающая сторона должна освободить возвращаемое значение.  EOL не включен в возвращаемую строку.

  </details>

  **Реализация C:** [buffer.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1692)

  Источник: [buffer.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-423) · [Адаптер LMX: net.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13199) · [buffer.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-438) · [Адаптер LMX: net.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13199)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ba96eb7180da3634).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L13109)

  Считайте данные из evbuffer и очистите прочитанные byte.

  **Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

  **Форма вызова [`evbuffer_remove`](../../docs/core_catalog/bindings/net.lm2#L13109):**

  ```lm2
  net\event\libevent\evbuffer_remove(input_buf input_data input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

  Считывает данные из buffer событий и сливает прочитанные byte.

  </details>

  **Реализация C:** [buffer.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1175)

  Источник: [buffer.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1173) · [buffer.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13098)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c4b2d2df298741c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L13351)

  Считайте данные из евбуфера в другой евбуфер, сливая byte из исходного buffer. Эта function позволяет избежать операций копирования, насколько это возможно.

  **Результат:** количество прочитанных byte

  **Форма вызова [`evbuffer_remove_buffer`](../../docs/core_catalog/bindings/net.lm2#L13351):**

  ```lm2
  net\event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошено больше byte, чем доступно в src, buffer src полностью опорожняется.

  XXXX должен вернуть ev_ssize_t.

  </details>

  **Реализация C:** [buffer.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1265)

  Источник: [buffer.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1263) · [buffer.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:13340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13340)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_814884cfe44fb79e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L12943)

  Удалите callback из evbuffer, учитывая function и argument, использованные для его добавления.

  **Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

  **Форма вызова [`evbuffer_remove_cb`](../../docs/core_catalog/bindings/net.lm2#L12943):**

  ```lm2
  net\event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
  ```

  **Реализация C:** [buffer.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3365)

  Источник: [buffer.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-921) · [Адаптер LMX: net.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12932) · [buffer.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-928) · [Адаптер LMX: net.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12932)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d842805fe012271c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L13225)

  Удалить callback из евбуфера, учитывая handle, возвращенный из evbuffer_add_cb.

  **Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

  **Форма вызова [`evbuffer_remove_cb_entry`](../../docs/core_catalog/bindings/net.lm2#L13225):**

  ```lm2
  net\event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов этой function делает handle недействительным.

  </details>

  **Реализация C:** [buffer.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3354)

  Источник: [buffer.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-909) · [Адаптер LMX: net.lm2:13216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13216) · [buffer.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-918) · [Адаптер LMX: net.lm2:13216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13216)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9e885280a6afc133).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L12704)

  Резервирует место в последней цепочке или цепочках евбуфера.

  **Результат:** количество предоставленных экстентов или -1 в случае ошибки.

  **Форма вызова [`evbuffer_reserve_space`](../../docs/core_catalog/bindings/net.lm2#L12704):**

  ```lm2
  net\event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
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

  Источник: [buffer.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-264) · [Адаптер LMX: net.lm2:12689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12689) · [buffer.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-299) · [Адаптер LMX: net.lm2:12689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12689)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6dc354419e0f524e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L12585)

  Найдите string в evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search`](../../docs/core_catalog/bindings/net.lm2#L12585):**

  ```lm2
  net\event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
  ```

  **Реализация C:** [buffer.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2720)

  Источник: [buffer.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-737) · [Адаптер LMX: net.lm2:12571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12571) · [buffer.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:12571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12571)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c0a03c7647626e96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L13317)

  Найдите строку конца строки в evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения EOL в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search_eol`](../../docs/core_catalog/bindings/net.lm2#L13317):**

  ```lm2
  net\event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
  ```

  **Реализация C:** [buffer.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1602)

  Источник: [buffer.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-806) · [Адаптер LMX: net.lm2:13303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13303) · [buffer.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-821) · [Адаптер LMX: net.lm2:13303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13303)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d1d5fe817e5b8610).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L12566)

  Поиск string внутри части evbuffer.

  **Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

  **Форма вызова [`evbuffer_search_range`](../../docs/core_catalog/bindings/net.lm2#L12566):**

  ```lm2
  net\event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
  ```

  **Реализация C:** [buffer.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2726)

  Источник: [buffer.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-751) · [Адаптер LMX: net.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12549) · [buffer.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-766) · [Адаптер LMX: net.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eed07744eba6205b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12917)

  Измените flag, установленные для evbuffer, добавив дополнительные.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_set_flags`](../../docs/core_catalog/bindings/net.lm2#L12917):**

  ```lm2
  net\event\libevent\evbuffer_set_flags(input_buf input_flags)
  ```

  **Реализация C:** [buffer.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-378)

  Источник: [buffer.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-208) · [Адаптер LMX: net.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12900) · [buffer.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:12900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12900)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e02238133067da18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L12976)

  Замените все callback в evbuffer одним новым callback или удалите их.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evbuffer_setcb`](../../docs/core_catalog/bindings/net.lm2#L12976):**

  ```lm2
  net\event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы evbuffer_setcb() заменяют callback, установленные предыдущими вызовами.  Установка callback на NULL удаляет любой ранее установленный callback.

  устарела: эта function устарела, поскольку она очищает все предыдущие callback, установленные в evbuffer, что может привести к путанице в поведении, если несколько частей кода хотят добавить свои собственные callback в buffer.  Вместо этого используйте evbuffer_add(), evbuffer_del(),  и evbuffer_setflags() для управления собственными callback evbuffer, не мешая callback, установленным другими.

  </details>

  **Реализация C:** [buffer.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3317)

  Источник: [buffer_compat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:12964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12964) · [buffer_compat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer_compat.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:12964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12964)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c3661f1613d8897d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L13061)

  Повторно включите вызовы, которые изменяют evbuffer.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evbuffer_unfreeze`](../../docs/core_catalog/bindings/net.lm2#L13061):**

  ```lm2
  net\event\libevent\evbuffer_unfreeze(input_buf input_at_front)
  ```

  **Реализация C:** [buffer.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3418)

  Источник: [buffer.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1035) · [Адаптер LMX: net.lm2:13043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13043) · [buffer.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-1044) · [Адаптер LMX: net.lm2:13043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13043)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c21ce1dd972764a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L16218)

  Снимите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

  **Форма вызова [`evbuffer_unlock`](../../docs/core_catalog/bindings/net.lm2#L16218):**

  ```lm2
  net\event\libevent\evbuffer_unlock(input_buf)
  ```

  **Реализация C:** [buffer.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-601)

  Источник: [buffer.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-183) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201) · [buffer.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-188) · [Адаптер LMX: net.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_63bb26fa61d84ce3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L12990)

  Запишите содержимое evbuffer в file descriptor.

  **Результат:** количество записанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_write`](../../docs/core_catalog/bindings/net.lm2#L12990):**

  ```lm2
  net\event\libevent\evbuffer_write(input_buffer input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Евбуфер будет опустошен после успешной записи byte.

  см.: evbuffer_read()

  </details>

  **Реализация C:** [buffer.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2577)

  Источник: [buffer.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-695) · [Адаптер LMX: net.lm2:12981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12981) · [buffer.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:12981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12981)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_592aa37cf267c117).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L13006)

  Запишите часть содержимого evbuffer в file descriptor.

  **Результат:** количество записанных byte или -1, если произошла ошибка

  **Форма вызова [`evbuffer_write_atmost`](../../docs/core_catalog/bindings/net.lm2#L13006):**

  ```lm2
  net\event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Евбуфер будет опустошен после успешной записи byte.

  см.: evbuffer_read()

  </details>

  **Реализация C:** [buffer.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2529)

  Источник: [buffer.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-708) · [Адаптер LMX: net.lm2:12995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12995) · [buffer.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fbuffer.h&lang=ru#line-721) · [Адаптер LMX: net.lm2:12995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12995)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5fc51324cb92d00d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L12869)

  **Форма вызова [`evtag_marshal_buffer`](../../docs/core_catalog/bindings/net.lm2#L12869):**

  ```lm2
  net\event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
  ```

  **Реализация C:** [event_tagging.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-271)

  Источник: [tag.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Ftag.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:12861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-12861)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_405e2b7e9a581187).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

<a id="example-capi_72cf4e02aeee7df6"></a>
#### Пример на LMX · `evbuffer_get_length`

В пустую очередь Libevent поместим три байта `abc` через `evbuffer_add`. Прочитаем размер очереди до извлечения данных.

```lm2
BytesQueued:
    const: @net\event\libevent\struct_evbuffer: queue
    return: size_t
    run:
        return: net\event\libevent\evbuffer_get_length(queue)
```

В очереди 3 байта. Запрос длины оставляет их доступными для последующего чтения.

[`evbuffer_get_length`](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_72cf4e02aeee7df6) · [Исходные данные](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2#L68)

**Практические примеры**

- [Читать строки, разделитель которых пришёл частями](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#scenario-more_systems_event_split_lines)
