# Разрешение имён

Разрешение имён — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

Асинхронный resolver связывают с базой событий, задают серверы DNS и отправляют запрос. Результат приходит в callback; отмена запроса и освобождение resolver завершают соответствующие ресурсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9942) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-dns"></a>
## Разрешение имён

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `event_base`, `bev`, `initialize_nameservers`, `fail_requests` | Base — resolver libevent, event_base обслуживает его события. Initialize_nameservers выбирает загрузку системных серверов; fail_requests — уведомление незавершённых запросов при освобождении. Bev выбирает соединение для запроса DNS-ошибки. |
| `idx`, `sa`, `len`, `address`, `ip_as_string` | Add читает адрес DNS-сервера; get_nameserver_addr записывает адрес сервера idx в sa ёмкостью len байтов. Address — двоичный IPv4, ip_as_string — текстовый адрес. |
| `hosts_fname`, `filename`, `flags`, `domain`, `ndots`, `option`, `val` | Hosts_fname/filename выбирает hosts/resolv.conf. Domain дополняет список поиска; ndots задаёт порог точек для поиска. Option/val задаёт настройку; flags выбирает читаемые разделы конфигурации. |
| `fn`, `port`, `ai`, `err` | Fn задаёт callback журнала, генерации байтов или ID запроса — по setter. Port/ai — освобождаемый DNS server port либо addrinfo; err преобразуется в сообщение. |

- [`net\event\bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/net.lm2#L15710)

  Возвращает error code последней неудачной попытки поиска DNS, предпринятой bufferevent_socket_connect_hostname().

  **Результат:** error code DNS.

  **Форма вызова [`bufferevent_socket_get_dns_error`](../../docs/core_catalog/bindings/net.lm2#L15710):**

  ```lm2
  net\event\libevent\bufferevent_socket_get_dns_error(input_bev)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evutil_gai_strerror()

  </details>

  **Реализация C:** [bufferevent_sock.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-535)

  Источник: [bufferevent.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L245) · [bufferevent.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_efd64d25a278d60a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/net.lm2#L16062)

  Удалите все записи хостов, которые были загружены в event_base через evdns_base_load_hosts или через event_base_resolv_conf_parse.

  **Форма вызова [`evdns_base_clear_host_addresses`](../../docs/core_catalog/bindings/net.lm2#L16062):**

  ```lm2
  net\event\libevent\evdns_base_clear_host_addresses(input_base)
  ```

  **Реализация C:** [evdns.c:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4173)

  Источник: [dns.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L276) · [dns.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_006dd407b75d3f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L16038)

  Удалите все настроенные серверы имен и приостановите все ожидающие разрешения.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L16038):**

  ```lm2
  net\event\libevent\evdns_base_clear_nameservers_and_suspend(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Resolves не обязательно будет повторяться до тех пор, пока не будет вызван evdns_base_resume().

  экспортированная function

  см.: evdns_base_resume()

  </details>

  **Реализация C:** [evdns.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2416)

  Источник: [evdns.c:2414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2414) · [dns.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d945bf513b071b85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16027)

  Получите информацию о сервере имен с помощью Windows API.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16027):**

  ```lm2
  net\event\libevent\evdns_base_config_windows_nameservers(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Попытайтесь настроить набор серверов имен на основе настроек платформы на хосте win32.  Предпочтительно пытается использовать GetNetworkParams; если это не помогает, ищет в реестре.

  см.: evdns_resolv_conf_parse()

  </details>

  **Реализация C:** [evdns.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3928)

  Источник: [dns.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L515) · [dns.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e1fe4c94a7706979).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16045)

  Получите количество настроенных серверов имен.

  **Результат:** количество настроенных серверов имен

  **Форма вызова [`evdns_base_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L16045):**

  ```lm2
  net\event\libevent\evdns_base_count_nameservers(input_base)
  ```

  <a id="worked-capi_34eb19bbe7fc2b7f"></a>
  **Пример на LMX · `evdns_base_count_nameservers`**

  Сравним результат `evdns_base_count_nameservers` с порогом 16, включая саму границу.

  ```lm2
  int: measured net\event\libevent\evdns_base_count_nameservers(base)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает количество настроенных серверов имен (не обязательно количество работающих серверов имен).  Это полезно для double-проверки успешности наших вызовов различных function конфигурации сервера имен.

  экспортированная function

  см.: evdns_base_nameserver_add()

  </details>

  **Реализация C:** [evdns.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2390)

  Источник: [evdns.c:2388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2388) · [dns.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_34eb19bbe7fc2b7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_free`](../../docs/core_catalog/bindings/net.lm2#L13251)

  Завершите работу асинхронного преобразователя DNS и завершите все активные запросы.

  **Форма вызова [`evdns_base_free`](../../docs/core_catalog/bindings/net.lm2#L13251):**

  ```lm2
  net\event\libevent\evdns_base_free(input_base input_fail_requests)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если опция 'fail_requests' включена, все активные запросы будут возвращать пустой результат с flag ошибки, установленным на DNS_ERR_SHUTDOWN. В противном случае запросы будут автоматически отброшены.

  см.: evdns_base_new()

  </details>

  **Реализация C:** [evdns.c:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4166)

  Источник: [dns.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L261) · [dns.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5c3183154252f58f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/net.lm2#L13287)

  Получите адрес настроенного сервера имен 'idx'th.

  **Результат:** количество byte, записанных в sa в случае успеха.  В случае ошибки возвращает -1, если idx больше количества настроенных серверов имен, или значение больше 'len', если len недостаточно велико.

  **Форма вызова [`evdns_base_get_nameserver_addr`](../../docs/core_catalog/bindings/net.lm2#L13287):**

  ```lm2
  net\event\libevent\evdns_base_get_nameserver_addr(input_base input_idx input_sa input_len)
  ```

  **Реализация C:** [evdns.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2691)

  Источник: [dns.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L731) · [dns.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5cc04eb8f8ad92bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_load_hosts`](../../docs/core_catalog/bindings/net.lm2#L13145)

  Загрузите файл в стиле /etc/hosts из 'hosts_fname' в 'base'.

  **Форма вызова [`evdns_base_load_hosts`](../../docs/core_catalog/bindings/net.lm2#L13145):**

  ```lm2
  net\event\libevent\evdns_base_load_hosts(input_base input_hosts_fname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если hosts_fname — это NULL, добавьте минимум записей для localhost и ничего больше.

  Обратите внимание, что только evdns_getaddrinfo использует записи /etc/hosts.

  Эта function не заменяет ранее загруженные записи хостов; для этого сначала позвоните по evdns_base_clear_host_addresses.

  Возвращает 0 в случае успеха и отрицательный результат в случае неудачи.

  </details>

  **Реализация C:** [evdns.c:4289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4289)

  Источник: [dns.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L498) · [dns.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4fade54cf054025b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L13370)

  Добавьте сервер имен.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L13370):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_add(input_base input_address)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Адрес должен быть адресом IPv4 в сетевом byte order.
  type адреса выбирается таким, чтобы он соответствовал экспортированной function in_addr.s_addr.

  .

  см.: evdns_base_nameserver_ip_add()

  </details>

  **Реализация C:** [evdns.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2605)

  Источник: [evdns.c:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2603) · [dns.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cf5d9cd26e0346cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L13158)

  Добавьте сервер имен по строковому адресу.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L13158):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_ip_add(input_base input_ip_as_string)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function анализирует адрес IPv4 или IPv6 из string и добавляет его в качестве сервера имен.  Он поддерживает следующие format:
  - [IPv6Address]:port
  - [IPv6Address]
  - IPv6Address
  - IPv4Address:port
  - IPv4Address

  Если порт не указан, по умолчанию используется 53.

  экспортированная function

  см.: evdns_base_nameserver_add()

  </details>

  **Реализация C:** [evdns.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2650)

  Источник: [evdns.c:2648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2648) · [dns.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3824488bd37c7c83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/net.lm2#L13344)

  Добавьте сервер имен с помощью sockaddr.

  **Форма вызова [`evdns_base_nameserver_sockaddr_add`](../../docs/core_catalog/bindings/net.lm2#L13344):**

  ```lm2
  net\event\libevent\evdns_base_nameserver_sockaddr_add(input_base input_sa input_len input_flags)
  ```

  **Реализация C:** [evdns.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2679)

  Источник: [dns.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L372) · [dns.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7f24a65f8ff2e9d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_new`](../../docs/core_catalog/bindings/net.lm2#L13727)

  Инициализируйте асинхронную библиотеку DNS.

  **Результат:** object evdns_base в случае успеха или NULL в случае возникновения ошибки.

  **Форма вызова [`evdns_base_new`](../../docs/core_catalog/bindings/net.lm2#L13727):**

  ```lm2
  net\event\libevent\evdns_base_new(input_event_base input_initialize_nameservers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function инициализирует поддержку неблокирующего разрешения имен путем вызова evdns_resolv_conf_parse() в UNIX и evdns_config_windows_nameservers() в Windows.

  см.: evdns_base_free()

  </details>

  **Реализация C:** [evdns.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3966)

  Источник: [dns.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L244) · [dns.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1bcfab65d6580d34).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L13268)

  Разберите файл resolv.conf.

  **Результат:** 0 в случае успеха или различные положительные error code в случае возникновения ошибки (см. выше).

  **Форма вызова [`evdns_base_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L13268):**

  ```lm2
  net\event\libevent\evdns_base_resolv_conf_parse(input_base input_flags input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter 'flags' определяет, какая информация анализируется из файла resolv.conf. format этого файла см. на странице руководства resolv.conf.

  Следующие директивы не анализируются из файла: sortlist, Rotate, no-check-names, inet6, debug.

  Если эта function обнаруживает ошибку, возможные return value: 1 = не удалось открыть файл, 2 = не удалось выполнить статистику файла, 3 = файл слишком большой, 4 = недостаточно memory, 5 = короткое чтение из файла, 6 = в списке нет серверов имен. файл

  5 короткое чтение из файла

  см.: resolv.conf(3), evdns_config_windows_nameservers()

  </details>

  **Реализация C:** [evdns.c:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3632)

  Источник: [evdns.c:3630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3630) · [dns.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9ab972531dc51df6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resume`](../../docs/core_catalog/bindings/net.lm2#L16052)

  Возобновите нормальную работу и продолжайте выполнение всех приостановленных запросов на разрешение.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_resume`](../../docs/core_catalog/bindings/net.lm2#L16052):**

  ```lm2
  net\event\libevent\evdns_base_resume(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Повторная попытка остается в подвешенном состоянии после предыдущего вызова evdns_base_clear_nameservers_and_suspend().

  экспортированная function

  см.: evdns_base_clear_nameservers_and_suspend()

  </details>

  **Реализация C:** [evdns.c:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2489)

  Источник: [evdns.c:2487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2487) · [dns.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2b924d11610d13b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_add`](../../docs/core_catalog/bindings/net.lm2#L13133)

  Добавить домен в список поисковых доменов

  **Форма вызова [`evdns_base_search_add`](../../docs/core_catalog/bindings/net.lm2#L13133):**

  ```lm2
  net\event\libevent\evdns_base_search_add(input_base input_domain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3175)

  Источник: [evdns.c:3173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3173) · [dns.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_46bd7f292c672611).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_clear`](../../docs/core_catalog/bindings/net.lm2#L16068)

  Очистите список поисковых доменов.

  **Форма вызова [`evdns_base_search_clear`](../../docs/core_catalog/bindings/net.lm2#L16068):**

  ```lm2
  net\event\libevent\evdns_base_search_clear(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3123)

  Источник: [evdns.c:3121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3121) · [dns.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f0510649d1dafadd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L13238)

  Установите parameter 'ndots' для поиска.

  **Форма вызова [`evdns_base_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L13238):**

  ```lm2
  net\event\libevent\evdns_base_search_ndots_set(input_base input_ndots)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает количество точек, при обнаружении которых в имени первый запрос будет без какого-либо домена поиска.

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3187)

  Источник: [evdns.c:3185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3185) · [dns.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f9cdd4c5d977a792).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_set_option`](../../docs/core_catalog/bindings/net.lm2#L13174)

  Установите значение параметра конфигурации.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_base_set_option`](../../docs/core_catalog/bindings/net.lm2#L13174):**

  ```lm2
  net\event\libevent\evdns_base_set_option(input_base input_option input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Доступные на данный момент параметры конфигурации:

  ndots, timeout, макс-timeout, макс-inflight, попытки, случай рандомизации, привязка, timeout начального зонда, getaddrinfo-allow-skew, so-rcvbuf, so-sndbuf.

  В версиях до Libevent 2.0.3-alpha имя опции должно было заканчиваться двоеточием.

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3461)

  Источник: [evdns.c:3459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3459) · [dns.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a4c06117174516a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L15155)

  Удалите все настроенные серверы имен и приостановите все ожидающие разрешения.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_clear_nameservers_and_suspend`](../../docs/core_catalog/bindings/net.lm2#L15155):**

  ```lm2
  net\event\libevent\evdns_clear_nameservers_and_suspend()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Resolves не обязательно будет повторяться до тех пор, пока не будет вызван evdns_resume().

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_clear_nameservers_and_suspend().

  см.: evdns_resume()

  </details>

  **Реализация C:** [evdns.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2481)

  Источник: [dns_compat.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L137) · [dns_compat.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3380e5269ae40c3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_close_server_port`](../../docs/core_catalog/bindings/net.lm2#L16089)

  Закройте порт сервера DNS и освободите связанные structure.

  **Форма вызова [`evdns_close_server_port`](../../docs/core_catalog/bindings/net.lm2#L16089):**

  ```lm2
  net\event\libevent\evdns_close_server_port(input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1764)

  Источник: [evdns.c:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1762) · [dns.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_039eb0cadd5352fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15160)

  **Форма вызова [`evdns_config_windows_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15160):**

  ```lm2
  net\event\libevent\evdns_config_windows_nameservers()
  ```

  **Реализация C:** [evdns.c:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3954)

  Источник: [dns_compat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ee87eee98a881e67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15167)

  Получите количество настроенных серверов имен.

  **Результат:** количество настроенных серверов имен

  **Форма вызова [`evdns_count_nameservers`](../../docs/core_catalog/bindings/net.lm2#L15167):**

  ```lm2
  net\event\libevent\evdns_count_nameservers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает количество настроенных серверов имен (не обязательно количество работающих серверов имен).  Это полезно для double-проверки успешности наших вызовов различных function конфигурации сервера имен.

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_count_nameservers().

  см.: evdns_nameserver_add()

  </details>

  **Реализация C:** [evdns.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2409)

  Источник: [dns_compat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L119) · [dns_compat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_de13133b74486fb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_err_to_string`](../../docs/core_catalog/bindings/net.lm2#L11131)

  Преобразуйте error code DNS в string.

  **Результат:** string, содержащая объяснение error code

  **Форма вызова [`evdns_err_to_string`](../../docs/core_catalog/bindings/net.lm2#L11131):**

  ```lm2
  net\event\libevent\evdns_err_to_string(input_err)
  ```

  **Реализация C:** [evdns.c:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4067)

  Источник: [dns.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L285) · [dns.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8cfa2f49ac4f6674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_get_global_base`](../../docs/core_catalog/bindings/net.lm2#L15238)

  Верните глобальный evdns_base, созданный event_init() и используемый другими устаревшими function.

  **Форма вызова [`evdns_get_global_base`](../../docs/core_catalog/bindings/net.lm2#L15238):**

  ```lm2
  net\event\libevent\evdns_get_global_base()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку использование глобального evdns_base подвержено ошибкам.

  </details>

  **Реализация C:** [evdns.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-383)

  Источник: [dns_compat.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L74) · [dns_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c28b906639162a8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_init`](../../docs/core_catalog/bindings/net.lm2#L15174)

  Инициализируйте асинхронную библиотеку DNS.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_init`](../../docs/core_catalog/bindings/net.lm2#L15174):**

  ```lm2
  net\event\libevent\evdns_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function инициализирует поддержку неблокирующего разрешения имен путем вызова evdns_resolv_conf_parse() в UNIX и evdns_config_windows_nameservers() в Windows.

  устарела: эта function устарела, поскольку она всегда использует текущую базу событий и ее легко сбить с толку многократными вызовами event_init(), поэтому она небезопасна для многопоточного использования.  Кроме того, он выделяет глобальную structure, которую может использовать только один thread. Замена — evdns_base_new().

  см.: evdns_shutdown()

  </details>

  **Реализация C:** [evdns.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4055)

  Источник: [dns_compat.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L54) · [dns_compat.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ed1be4a534686786).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L16972)

  Добавьте сервер имен.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_nameserver_add`](../../docs/core_catalog/bindings/net.lm2#L16972):**

  ```lm2
  net\event\libevent\evdns_nameserver_add(input_address)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Адрес должен быть адресом IPv4 в сетевом byte order.
  type адреса выбран такой, чтобы он соответствовал in_addr.s_addr..

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_nameserver_add().

  см.: evdns_nameserver_ip_add()

  </details>

  **Реализация C:** [evdns.c:2620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2620)

  Источник: [dns_compat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L102) · [dns_compat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0a8e0a2dc3c013b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L10012)

  Добавьте сервер имен.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_nameserver_ip_add`](../../docs/core_catalog/bindings/net.lm2#L10012):**

  ```lm2
  net\event\libevent\evdns_nameserver_ip_add(input_ip_as_string)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это оборачивает function evdns_nameserver_add(), анализируя string как адрес IP и добавляя ее в качестве сервера имен.

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_nameserver_ip_add().

  см.: evdns_nameserver_add()

  </details>

  **Реализация C:** [evdns.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2672)

  Источник: [dns_compat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L168) · [dns_compat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_85c60de4273b12f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L11475)

  Разберите файл resolv.conf.

  **Результат:** 0 в случае успеха или различные положительные error code в случае возникновения ошибки (см. выше).

  **Форма вызова [`evdns_resolv_conf_parse`](../../docs/core_catalog/bindings/net.lm2#L11475):**

  ```lm2
  net\event\libevent\evdns_resolv_conf_parse(input_flags input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter 'flags' определяет, какая информация анализируется из файла resolv.conf. format этого файла см. на странице руководства resolv.conf.

  Следующие директивы не анализируются из файла: sortlist, Rotate, no-check-names, inet6, debug.

  Если эта function обнаруживает ошибку, возможные return value: 1 = не удалось открыть файл, 2 = не удалось выполнить статистику файла, 3 = файл слишком большой, 4 = недостаточно memory, 5 = короткое чтение из файла, 6 = в списке нет серверов имен. файл

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolv_conf_parse().

  см.: resolv.conf(3), evdns_config_windows_nameservers()

  </details>

  **Реализация C:** [evdns.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3728)

  Источник: [dns_compat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L270) · [dns_compat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b64b653ea7facd00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resume`](../../docs/core_catalog/bindings/net.lm2#L15181)

  Возобновите нормальную работу и продолжайте выполнение всех приостановленных запросов на разрешение.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_resume`](../../docs/core_catalog/bindings/net.lm2#L15181):**

  ```lm2
  net\event\libevent\evdns_resume()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Повторная попытка остается в подвешенном состоянии после предыдущего вызова evdns_clear_nameservers_and_suspend().

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resume().

  см.: evdns_clear_nameservers_and_suspend()

  </details>

  **Реализация C:** [evdns.c:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2499)

  Источник: [dns_compat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L152) · [dns_compat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_981755167c6bbbd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_add`](../../docs/core_catalog/bindings/net.lm2#L9990)

  Добавить домен в список поисковых доменов

  **Форма вызова [`evdns_search_add`](../../docs/core_catalog/bindings/net.lm2#L9990):**

  ```lm2
  net\event\libevent\evdns_search_add(input_domain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_add().

  </details>

  **Реализация C:** [evdns.c:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3181)

  Источник: [dns_compat.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L308) · [dns_compat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eb6a83188878671b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_clear`](../../docs/core_catalog/bindings/net.lm2#L15309)

  Очистите список поисковых доменов.

  **Форма вызова [`evdns_search_clear`](../../docs/core_catalog/bindings/net.lm2#L15309):**

  ```lm2
  net\event\libevent\evdns_search_clear()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_clear().

  </details>

  **Реализация C:** [evdns.c:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3131)

  Источник: [dns_compat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L298) · [dns_compat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_afe93db6ce0b69e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L10071)

  Установите parameter 'ndots' для поиска.

  **Форма вызова [`evdns_search_ndots_set`](../../docs/core_catalog/bindings/net.lm2#L10071):**

  ```lm2
  net\event\libevent\evdns_search_ndots_set(input_ndots)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает количество точек, при обнаружении которых в имени первый запрос будет без какого-либо домена поиска.

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_ndots_set().

  </details>

  **Реализация C:** [evdns.c:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3195)

  Источник: [dns_compat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L320) · [dns_compat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f2e3f52ddc9703a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_log_fn`](../../docs/core_catalog/bindings/net.lm2#L10504)

  Установите callback для обработки сообщений журнала DNS. Если этот callback не установлен, сообщения журнала evdns обрабатываются с помощью обычной системы журналирования Libevent.

  **Форма вызова [`evdns_set_log_fn`](../../docs/core_catalog/bindings/net.lm2#L10504):**

  ```lm2
  net\event\libevent\evdns_set_log_fn(input_fn)
  ```

  **Реализация C:** [evdns.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-439)

  Источник: [dns.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L567) · [dns.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_14a2f8295f36de73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_option`](../../docs/core_catalog/bindings/net.lm2#L11172)

  Установите значение параметра конфигурации.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_set_option`](../../docs/core_catalog/bindings/net.lm2#L11172):**

  ```lm2
  net\event\libevent\evdns_set_option(input_option input_val input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Доступные на данный момент параметры конфигурации:

  ndots, timeout, максимальное timeout, максимальное время в полете и попытки

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_set_option().

  </details>

  **Реализация C:** [evdns.c:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3576)

  Источник: [dns_compat.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L251) · [dns_compat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7bc999be1e9ea6bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/net.lm2#L10546)

  Установите callback, используемый для генерации случайных byte. По умолчанию мы используем ту же function, что и evdns_set_transaction_id_fn, для генерации byte по два за раз. Если здесь указана function, она также используется для генерации transaction IDs.

  **Форма вызова [`evdns_set_random_bytes_fn`](../../docs/core_catalog/bindings/net.lm2#L10546):**

  ```lm2
  net\event\libevent\evdns_set_random_bytes_fn(input_fn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function не действует в Libevent 2.0.4-alpha и более поздних версиях, поскольку Libevent теперь предоставляет собственный безопасный RNG.

  </details>

  **Реализация C:** [evdns.c:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1327)

  Источник: [dns.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L590) · [dns.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e681641ccf39b6aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/net.lm2#L10568)

  Установите callback, который будет вызываться для генерации transaction IDs. По умолчанию мы выбираем transaction IDs на основе текущего времени, что плохо для безопасности.

  **Форма вызова [`evdns_set_transaction_id_fn`](../../docs/core_catalog/bindings/net.lm2#L10568):**

  ```lm2
  net\event\libevent\evdns_set_transaction_id_fn(input_fn)
  ```

  **Реализация C:** [evdns.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1322)

  Источник: [dns.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L577) · [dns.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_95dccda8052e2146).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11156)

  Завершите работу асинхронного преобразователя DNS и завершите все активные запросы.

  **Форма вызова [`evdns_shutdown`](../../docs/core_catalog/bindings/net.lm2#L11156):**

  ```lm2
  net\event\libevent\evdns_shutdown(input_fail_requests)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если опция 'fail_requests' включена, все активные запросы будут возвращать пустой результат с flag ошибки, установленным на DNS_ERR_SHUTDOWN. В противном случае запросы будут автоматически отброшены.

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_shutdown().

  см.: evdns_init()

  </details>

  **Реализация C:** [evdns.c:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4185)

  Источник: [dns_compat.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L84) · [dns_compat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b761cb3f5bd608a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L16590)

  Освободите storage, выделенное evutil_getaddrinfo или evdns_getaddrinfo.

  **Форма вызова [`evutil_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L16590):**

  ```lm2
  net\event\libevent\evutil_freeaddrinfo(input_ai)
  ```

  **Реализация C:** [evutil.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1577)

  Источник: [util.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L811) · [util.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L813)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ce9665dc2743099c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Записи и ответы DNS

Разбор читает поля конкретного типа записи, а серверные операции формируют ответ.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `socket`, `flags`, `callback`, `user_data`, `req` | Socket — сокет DNS-сервера; base обслуживает его события, callback получает запрос с user_data. Req — обрабатываемый запрос, flags задаёт режим сервера либо флаги ответа. |
| `name`, `n`, `addrs`, `cname`, `in`, `inaddr_name`, `hostname`, `ttl` | Name задаёт имя записи. A/AAAA читает n адресов addrs; CNAME — cname. PTR связывает in/inaddr_name с hostname. Ttl измеряется в секундах. |
| `section`, `type`, `dns_class`, `datalen`, `is_name`, `data` | Add_reply выбирает секцию, type и class записи; data содержит datalen байтов либо DNS-имя при is_name. |
| `sa`, `addr_len`, `err` | Get_requesting_addr записывает адрес отправителя в sa ёмкостью addr_len байтов. Respond отправляет ответ с DNS-кодом err. |

- [`net\event\evdns_add_server_port`](../../docs/core_catalog/bindings/net.lm2#L11442)

  Как evdns_server_new_with_base.

  **Форма вызова [`evdns_add_server_port`](../../docs/core_catalog/bindings/net.lm2#L11442):**

  ```lm2
  net\event\libevent\evdns_add_server_port(input_socket input_flags input_callback input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающему объекту указать, какой even_base он использует.  Рекомендуемая function — evdns_add_server_port_with_base().

  </details>

  **Реализация C:** [evdns.c:1757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1757)

  Источник: [dns_compat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L335) · [dns_compat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8fa483fc2c17b195).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/net.lm2#L13605)

  Создайте новый порт сервера DNS.

  **Результат:** structure evdns_server_port для этого порта сервера или NULL, если произошла ошибка.

  **Форма вызова [`evdns_add_server_port_with_base`](../../docs/core_catalog/bindings/net.lm2#L13605):**

  ```lm2
  net\event\libevent\evdns_add_server_port_with_base(input_base input_socket input_flags input_callback input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1726)

  Источник: [evdns.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1724) · [dns.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_799f57d505f061f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/net.lm2#L13406)

  экспортированная function

  **Форма вызова [`evdns_server_request_add_a_reply`](../../docs/core_catalog/bindings/net.lm2#L13406):**

  ```lm2
  net\event\libevent\evdns_server_request_add_a_reply(input_req input_name input_n input_addrs input_ttl)
  ```

  **Реализация C:** [evdns.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1851)

  Источник: [evdns.c:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1849) · [dns.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_381cc6042d1846c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/net.lm2#L13416)

  экспортированная function

  **Форма вызова [`evdns_server_request_add_aaaa_reply`](../../docs/core_catalog/bindings/net.lm2#L13416):**

  ```lm2
  net\event\libevent\evdns_server_request_add_aaaa_reply(input_req input_name input_n input_addrs input_ttl)
  ```

  **Реализация C:** [evdns.c:1860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1860)

  Источник: [evdns.c:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1858) · [dns.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2e5760c67a7bafc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/net.lm2#L13387)

  экспортированная function

  **Форма вызова [`evdns_server_request_add_cname_reply`](../../docs/core_catalog/bindings/net.lm2#L13387):**

  ```lm2
  net\event\libevent\evdns_server_request_add_cname_reply(input_req input_name input_cname input_ttl)
  ```

  **Реализация C:** [evdns.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1893)

  Источник: [evdns.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1891) · [dns.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b81c8bbe519985c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/net.lm2#L13486)

  экспортированная function

  **Форма вызова [`evdns_server_request_add_ptr_reply`](../../docs/core_catalog/bindings/net.lm2#L13486):**

  ```lm2
  net\event\libevent\evdns_server_request_add_ptr_reply(input_req input_in input_inaddr_name input_hostname input_ttl)
  ```

  **Реализация C:** [evdns.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1869)

  Источник: [evdns.c:1867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1867) · [dns.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L675)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_66b6066da8cddcab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_add_reply`](../../docs/core_catalog/bindings/net.lm2#L13467)

  function для добавления ответа к обрабатываемому ответу DNS.

  **Форма вызова [`evdns_server_request_add_reply`](../../docs/core_catalog/bindings/net.lm2#L13467):**

  ```lm2
  net\event\libevent\evdns_server_request_add_reply(input_req input_section input_name input_type input_dns_class input_ttl input_datalen input_is_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1778)

  Источник: [evdns.c:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1776) · [dns.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_43ea2308600523bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_drop`](../../docs/core_catalog/bindings/net.lm2#L16100)

  Освободите запрос DNS без отправки ответа.

  **Форма вызова [`evdns_server_request_drop`](../../docs/core_catalog/bindings/net.lm2#L16100):**

  ```lm2
  net\event\libevent\evdns_server_request_drop(input_req)
  ```

  <a id="worked-capi_ac091d22e584d78b"></a>
  **Пример на LMX · `evdns_server_request_drop`**

  Сверим ответ `evdns_server_request_drop` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed net\event\libevent\evdns_server_request_drop(req)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2156)

  Источник: [evdns.c:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2154) · [dns.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ac091d22e584d78b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/net.lm2#L13501)

  Получите адрес, с которого был сделан запрос DNS.

  **Форма вызова [`evdns_server_request_get_requesting_addr`](../../docs/core_catalog/bindings/net.lm2#L13501):**

  ```lm2
  net\event\libevent\evdns_server_request_get_requesting_addr(input_req input_sa input_addr_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2165)

  Источник: [evdns.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2163) · [dns.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0cbbb6b3e89a932b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_respond`](../../docs/core_catalog/bindings/net.lm2#L13429)

  Отправьте ответ на запрос DNS и освободите structure запроса.

  **Форма вызова [`evdns_server_request_respond`](../../docs/core_catalog/bindings/net.lm2#L13429):**

  ```lm2
  net\event\libevent\evdns_server_request_respond(input_req input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2008)

  Источник: [evdns.c:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2006) · [dns.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a1a786dcc153bc7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_server_request_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13440)

  Устанавливает некоторые flag в ответе, который мы создаем. Позволяет устанавливать flag AA или RD.

  **Форма вызова [`evdns_server_request_set_flags`](../../docs/core_catalog/bindings/net.lm2#L13440):**

  ```lm2
  net\event\libevent\evdns_server_request_set_flags(input_req input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  </details>

  **Реализация C:** [evdns.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1902)

  Источник: [evdns.c:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1900) · [dns.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_10e2d0e9ad3ea970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Запросы и отмена

Запрос хранит тип записи и callback; отмена завершает ожидание соответствующего результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `dns_base`, `name`, `in`, `nodename`, `servname`, `hints_in`, `flags` | Base/dns_base выбирает resolver. Name/nodename и servname задают имя/службу, in — адрес обратного поиска. Hints_in ограничивает семейство и тип адресов; flags задаёт режим разрешения. |
| `callback`, `ptr`, `cb`, `arg`, `res`, `req` | Асинхронный callback/cb получает результат и ptr/arg. Evutil_getaddrinfo возвращает список через res. Req — handle запроса для отмены. |

- [`net\event\evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L13215)

  Найдите record A для заданного имени.

  **Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

  **Форма вызова [`evdns_base_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L13215):**

  ```lm2
  net\event\libevent\evdns_base_resolve_ipv4(input_base input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  см.: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **Реализация C:** [evdns.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2918)

  Источник: [evdns.c:2916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2916) · [dns.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_02cc02a7111188e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13226)

  Найдите record AAAA по заданному имени.

  **Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

  **Форма вызова [`evdns_base_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13226):**

  ```lm2
  net\event\libevent\evdns_base_resolve_ipv6(input_base input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  см.: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **Реализация C:** [evdns.c:2955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2955)

  Источник: [evdns.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2953) · [dns.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_fbac7dc5f8b88385).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L13327)

  Найдите record PTR для заданного адреса IP.

  **Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

  **Форма вызова [`evdns_base_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L13327):**

  ```lm2
  net\event\libevent\evdns_base_resolve_reverse(input_base input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **Реализация C:** [evdns.c:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2990)

  Источник: [dns.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L413) · [dns.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8eddfd2058a04b44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13307)

  Найдите record PTR для данного адреса IPv6.

  **Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

  **Форма вызова [`evdns_base_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L13307):**

  ```lm2
  net\event\libevent\evdns_base_resolve_reverse_ipv6(input_base input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

  </details>

  **Реализация C:** [evdns.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3024)

  Источник: [dns.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L428) · [dns.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_225bcf2b3c13c06d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L13356)

  Отменяет ожидающий запрос разрешения DNS.

  **Форма вызова [`evdns_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L13356):**

  ```lm2
  net\event\libevent\evdns_cancel_request(input_base input_req)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function

  см.: evdns_base_resolve_ipv4(), evdns_base_resolve_ipv6, evdns_base_resolve_reverse

  </details>

  **Реализация C:** [evdns.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2882)

  Источник: [evdns.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2880) · [dns.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_54500d07803e88fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L13195)

  Сделайте неблокирующий запрос getaddrinfo, используя dns_base в 'dns_base'.

  **Форма вызова [`evdns_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L13195):**

  ```lm2
  net\event\libevent\evdns_getaddrinfo(input_dns_base input_nodename input_servname input_hints_in input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если мы можем ответить на запрос немедленно (с ошибкой или нет!), то мы немедленно вызываем cb и возвращаем NULL.  В противном случае мы возвращаем evdns_getaddrinfo_request и вызываем cb позже.

  Когда вызывается callback, мы передаем в качестве его первого argument error code, который вернет getaddrinfo (или 0, если ошибки нет).  В качестве второго argument мы передаем найденные нами structure evutil_addrinfo (или NULL в случае ошибки).  Мы передаем 'arg' в качестве третьего argument.

  Ограничения:

  - flag AI_V4MAPPED и AI_ALL в настоящее время не реализованы.
  - Для ai_socktype мы обрабатываем только SOCKTYPE_STREAM, SOCKTYPE_UDP,  и 0.
  - Для ai_protocol мы обрабатываем только IPPROTO_TCP, IPPROTO_UDP,  и 0.

  </details>

  **Реализация C:** [evdns.c:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4704)

  Источник: [dns.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L701) · [dns.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cce549c09fbf80d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/net.lm2#L16079)

  Отмените незавершенное задание evdns_getaddrinfo. Его нельзя вызывать после вызова callback getaddrinfo. Решения будут отменены, а callback будет вызван с ошибкой EVUTIL_EAI_CANCEL.

  **Форма вызова [`evdns_getaddrinfo_cancel`](../../docs/core_catalog/bindings/net.lm2#L16079):**

  ```lm2
  net\event\libevent\evdns_getaddrinfo_cancel(input_req)
  ```

  <a id="worked-capi_3b87e7b31e4110b3"></a>
  **Пример на LMX · `evdns_getaddrinfo_cancel`**

  Посчитаем вызовы `evdns_getaddrinfo_cancel` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\event\libevent\evdns_getaddrinfo_cancel(req)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [evdns.c:4836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4836)

  Источник: [dns.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L725) · [dns.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3b87e7b31e4110b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L11267)

  Найдите record A для заданного имени.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_resolve_ipv4`](../../docs/core_catalog/bindings/net.lm2#L11267):**

  ```lm2
  net\event\libevent\evdns_resolve_ipv4(input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_ipv4().

  см.: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

  </details>

  **Реализация C:** [evdns.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2945)

  Источник: [dns_compat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L184) · [dns_compat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_040544eb9f3899d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11277)

  Найдите record AAAA по заданному имени.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_resolve_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11277):**

  ```lm2
  net\event\libevent\evdns_resolve_ipv6(input_name input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

  </details>

  **Реализация C:** [evdns.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2983)

  Источник: [dns_compat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L201) · [dns_compat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e0a3d05a8394a85c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L11780)

  Найдите record PTR для заданного адреса IP.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_resolve_reverse`](../../docs/core_catalog/bindings/net.lm2#L11780):**

  ```lm2
  net\event\libevent\evdns_resolve_reverse(input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_reverse().

  см.: evdns_resolve_reverse_ipv6()

  </details>

  **Реализация C:** [evdns.c:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3018)

  Источник: [dns_compat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L217) · [dns_compat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_01dc36860f7d1a5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11762)

  Найдите record PTR для данного адреса IPv6.

  **Результат:** 0 в случае успеха или -1 в случае ошибки.

  **Форма вызова [`evdns_resolve_reverse_ipv6`](../../docs/core_catalog/bindings/net.lm2#L11762):**

  ```lm2
  net\event\libevent\evdns_resolve_reverse_ipv6(input_in input_flags input_callback input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_reverse_ipv6().

  см.: evdns_resolve_reverse_ipv6()

  </details>

  **Реализация C:** [evdns.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3058)

  Источник: [dns_compat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L234) · [dns_compat.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9fb0ad58aaf8746d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evutil_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L11189)

  Эта function клонирует getaddrinfo для систем, в которых его нет. Полную информацию см. в разделе RFC 3493,  6.1.

  **Форма вызова [`evutil_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L11189):**

  ```lm2
  net\event\libevent\evutil_getaddrinfo(input_nodename input_servname input_hints_in input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ограничения:
  - Когда в системе нет getaddrinfo, мы возвращаемся к gethostbyname_r или gethostbyname со всеми вытекающими отсюда проблемами.
  - flag AI_V4MAPPED и AI_ALL в настоящее время не реализованы.

  Неблокирующий вариант см. в evdns_getaddrinfo.

  </details>

  **Реализация C:** [evutil.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1386)

  Источник: [util.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L796) · [util.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3dea7e5af079b4e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
