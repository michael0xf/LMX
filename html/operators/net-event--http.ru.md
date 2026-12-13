# HTTP-серверы и запросы

HTTP-серверы и запросы — библиотека Libevent.

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\event`.

HTTP-сервер связывает адрес прослушивания с обработчиками путей. Клиент создаёт соединение и запрос; заголовки и тело заполняются отдельно. URI-операции разбирают адрес запроса на его составные части.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Libevent | [Справка](../../docs/core_catalog/bindings/network_extra_libevent.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9948) | Переносимая обработка событий и буферный ввод-вывод. evbuffer владеет очередью байтов независимо от сокета. |

<a id="purpose-http"></a>
## HTTP-серверы и запросы

### Приём запросов сервером

Привяжите сервер к адресу и назначьте обработчики; ответ содержит код, заголовки и тело.

| Аргументы | Назначение и применение |
| --- | --- |
| `http`, `base`, `fd`, `listener`, `bound_socket`, `bound`, `address`, `port` | Http — сервер, base — его цикл. Accept/bind получает готовый fd/listener либо локальные address/port. Bound_socket/bound выбирает зарегистрированный listener. |
| `alias`, `pattern`, `vhost`, `uri`, `path`, `headers` | Alias/pattern выбирает имя host; vhost обслуживает совпавшее имя. Path/uri выбирает маршрут. Parse_query записывает разобранные пары в headers. |
| `req`, `error`, `code`, `reason`, `databuf` | Req — запрос, на который отвечают. Error/code и reason задаёт HTTP status. Databuf передаёт тело/часть ответа; отправка извлекает данные из буфера. |
| `cb`, `arg`, `cb_arg`, `function`, `argument` | Set_cb/gencb устанавливает обработчик запросов; bevcb создаёт bufferevent. Chunk callback сообщает отправку части ответа. Foreach вызывает function с argument для listeners. |
| `methods`, `content_type`, `flags`, `max_body_size`, `timeout_in_secs`, `tv` | Methods — маска разрешённых HTTP-методов, content_type — MIME type по умолчанию. Max_body_size ограничивает байты тела, flags — режим сервера. Timeout задаётся секундами либо timeval. |

- [`net\event\evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14305)

  Заставляет сервер HTTP принимать соединения через указанный socket.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14305):**

  ```lm2
  net\event\libevent\evhttp_accept_socket(input_http input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это может быть полезно для создания socket и последующего разветвления нескольких instance http-сервера или когда socket был передан через передачу file descriptor в ситуациях, когда http-серверы не имеют разрешений на привязку к порту с низким номером.

  Может вызываться несколько раз, чтобы http-сервер прослушивал несколько разных socket.

  см.: evhttp_bind_socket()

  </details>

  **Реализация C:** [http.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3750)

  Источник: [http.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14296) · [http.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14296)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5c55989ab83d6f48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14318)

  Подобен evhttp_accept_socket(), но возвращает handle для ссылки на socket.

  **Результат:** handle socket в случае успеха, NULL в случае неудачи.

  **Форма вызова [`evhttp_accept_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14318):**

  ```lm2
  net\event\libevent\evhttp_accept_socket_with_handle(input_http input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенный pointer недействителен после освобождения `http`.

  см.: evhttp_accept_socket(), evhttp_del_accept_socket()

  </details>

  **Реализация C:** [http.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3771)

  Источник: [http.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:14309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14309) · [http.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:14309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14309)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5bb74b73b35094a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14141)

  Добавьте псевдоним сервера к object http. object http может быть виртуальным хостом или основным сервером.

  **Форма вызова [`evhttp_add_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14141):**

  ```lm2
  net\event\libevent\evhttp_add_server_alias(input_http input_alias)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_add_remove_alias()

  </details>

  **Реализация C:** [http.c:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3972)

  Источник: [http.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14133) · [http.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-347) · [Адаптер LMX: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14133)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2bd6e4f6532a56b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14227)

  Добавляет виртуальный хост на http-сервер.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_add_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L14227):**

  ```lm2
  net\event\libevent\evhttp_add_virtual_host(input_http input_pattern input_vhost)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Виртуальный хост — это недавно инициализированный object evhttp, для которого установлены callback запросов через evhttp_set_cb() или evhttp_set_gencb().  Большинство из них не имеют связанных с ним листинговых socket.

  Если виртуальный хост не был удален к моменту вызова evhttp_free() на основном http-сервере, он также будет автоматически освобожден.

  Возможно иметь иерархическую структуру виртуальных хостов.  Например: виртуальный хост с шаблоном *.example.com может иметь другие виртуальные хосты с шаблонами foo.example.com и bar.example.com, связанными с ним.

  см.: evhttp_remove_virtual_host()

  </details>

  **Реализация C:** [http.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3940)

  Источник: [http.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14215) · [http.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14215)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bde3e99fb7c38eaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14384)

  Самый низкоуровневый method evhttp_bind/accept: принимает evconnlistener и возвращает evhttp_bound_socket. Слушатель будет освобожден, когда будет освобожден связанный socket.

  **Форма вызова [`evhttp_bind_listener`](../../docs/core_catalog/bindings/net.lm2#L14384):**

  ```lm2
  net\event\libevent\evhttp_bind_listener(input_http input_listener)
  ```

  **Реализация C:** [http.c:3794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3794)

  Источник: [http.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14375) · [http.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-155) · [Адаптер LMX: net.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14375)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eabf091a57387b23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14176)

  Привязывает сервер HTTP к указанному адресу и порту.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_bind_socket`](../../docs/core_catalog/bindings/net.lm2#L14176):**

  ```lm2
  net\event\libevent\evhttp_bind_socket(input_http input_address input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Может вызываться несколько раз для привязки одного и того же http-сервера к нескольким различным портам.

  см.: evhttp_accept_socket()

  </details>

  **Реализация C:** [http.c:3711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3711)

  Источник: [http.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14165) · [http.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:14165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14165)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ca643d15856b170c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14191)

  Подобен evhttp_bind_socket(), но возвращает handle для ссылки на socket.

  **Результат:** handle socket в случае успеха, NULL в случае неудачи.

  **Форма вызова [`evhttp_bind_socket_with_handle`](../../docs/core_catalog/bindings/net.lm2#L14191):**

  ```lm2
  net\event\libevent\evhttp_bind_socket_with_handle(input_http input_address input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенный pointer недействителен после освобождения `http`.

  см.: evhttp_bind_socket(), evhttp_del_accept_socket()

  </details>

  **Реализация C:** [http.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3721)

  Источник: [http.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14180) · [http.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:14180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14180)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a2a01e26d3708aa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16192)

  Получите необработанный file descriptor, на который ссылается evhttp_bound_socket.

  **Результат:** file descriptor, используемый привязанным socket

  **Форма вызова [`evhttp_bound_socket_get_fd`](../../docs/core_catalog/bindings/net.lm2#L16192):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_fd(input_bound_socket)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

  </details>

  **Реализация C:** [http.c:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3810)

  Источник: [http.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-197) · [Адаптер LMX: net.lm2:16185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16185) · [http.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-205) · [Адаптер LMX: net.lm2:16185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16185)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d025311c594369c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16202)

  Верните прослушиватель, используемый для реализации связанного socket.

  **Форма вызова [`evhttp_bound_socket_get_listener`](../../docs/core_catalog/bindings/net.lm2#L16202):**

  ```lm2
  net\event\libevent\evhttp_bound_socket_get_listener(input_bound)
  ```

  **Реализация C:** [http.c:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3816)

  Источник: [http.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:16196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16196) · [http.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:16196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16196)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c2a93e7f95d112a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14396)

  Заставляет сервер HTTP перестать принимать соединения на указанном socket.

  **Форма вызова [`evhttp_del_accept_socket`](../../docs/core_catalog/bindings/net.lm2#L14396):**

  ```lm2
  net\event\libevent\evhttp_del_accept_socket(input_http input_bound_socket)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это может быть полезно, когда socket был отправлен посредством передачи file descriptor и больше не нужен текущему процессу.

  Если вы создали этот связанный socket с помощью evhttp_bind_socket_with_handle или evhttp_accept_socket_with_handle, эта function закроет предоставленный вами fd.
  Если вы создали этот связанный socket с помощью evhttp_bind_listener, эта function освобождает предоставленный вами прослушиватель.

  bound_socket является недопустимым pointer после возврата этого вызова.

  см.: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

  </details>

  **Реализация C:** [http.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3822)

  Источник: [http.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14389) · [http.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:14389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14389)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_30afa1f6ae05543a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14129)

  Удаляет callback для указанного URI.

  **Форма вызова [`evhttp_del_cb`](../../docs/core_catalog/bindings/net.lm2#L14129):**

  ```lm2
  net\event\libevent\evhttp_del_cb(input_arg1 input_arg2)
  ```

  **Реализация C:** [http.c:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4106)

  Источник: [http.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-264) · [Адаптер LMX: net.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14121) · [http.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-266) · [Адаптер LMX: net.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14121)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1f3cd0042ad3460d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14370)

  Применяет function, указанную в первом argument, ко всем evhttp_bound_sockets, связанным с "http". Пользователь не должен пытаться освободить или удалить какие-либо соединения, socket или прослушиватели в callback "function".

  **Форма вызова [`evhttp_foreach_bound_socket`](../../docs/core_catalog/bindings/net.lm2#L14370):**

  ```lm2
  net\event\libevent\evhttp_foreach_bound_socket(input_http input_function input_argument)
  ```

  **Реализация C:** [http.c:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3760)

  Источник: [http.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:14360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14360) · [http.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-175) · [Адаптер LMX: net.lm2:14360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14360)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c26ff7340a8e52d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16156)

  Освободите ранее созданный сервер HTTP.

  **Форма вызова [`evhttp_free`](../../docs/core_catalog/bindings/net.lm2#L16156):**

  ```lm2
  net\event\libevent\evhttp_free(input_http)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Работает только в том случае, если в данный момент не обслуживаются никакие запросы.

  см.: evhttp_start()

  </details>

  **Реализация C:** [http.c:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3893)

  Источник: [http.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-207) · [Адаптер LMX: net.lm2:16151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16151) · [http.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:16151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16151)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a1c4b0d22b097ff1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16113)

  Создайте новый сервер HTTP.

  **Результат:** pointer на вновь инициализированную structure сервера evhttp или NULL в случае ошибки

  **Форма вызова [`evhttp_new`](../../docs/core_catalog/bindings/net.lm2#L16113):**

  ```lm2
  net\event\libevent\evhttp_new(input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_free()

  </details>

  **Реализация C:** [http.c:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3860)

  Источник: [http.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16106) · [http.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-86) · [Адаптер LMX: net.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16106)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_572f1648d8ca40a0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11140)

  Вспомогательная function для анализа argument в запросе.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_parse_query`](../../docs/core_catalog/bindings/net.lm2#L11140):**

  ```lm2
  net\event\libevent\evhttp_parse_query(input_uri input_headers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разбор типа URI

  http://foo.com/?q=test&s=some+thing

  приведет к появлению двух записей в queue значений ключей.

  Первая запись: ключ="q", значение="test" Вторая запись: ключ="s", значение="some thing"

  устарела: эта function устарела начиная с Libevent 2.0.9.  . Вместо нее используйте evhttp_uri_parse и evhttp_parse_query_str.

  </details>

  **Реализация C:** [http.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3486)

  Источник: [http.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-967) · [Адаптер LMX: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11131) · [http.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-987) · [Адаптер LMX: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11131)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2f15a2a0fee8a0fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11148)

  Вспомогательная function для анализа argument из части запроса HTTP URI.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_parse_query_str`](../../docs/core_catalog/bindings/net.lm2#L11148):**

  ```lm2
  net\event\libevent\evhttp_parse_query_str(input_uri input_headers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ string запроса, например

  q=тест&s=что-то+вещь

  приведет к появлению двух записей в queue значений ключей.

  Первая запись: ключ="q", значение="test" Вторая запись: ключ="s", значение="some thing"

  </details>

  **Реализация C:** [http.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3491)

  Источник: [http.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-989) · [Адаптер LMX: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11131) · [http.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:11131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11131)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f00fc103fd28b9a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14148)

  Удалите псевдоним сервера из object http.

  **Форма вызова [`evhttp_remove_server_alias`](../../docs/core_catalog/bindings/net.lm2#L14148):**

  ```lm2
  net\event\libevent\evhttp_remove_server_alias(input_http input_alias)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_add_server_alias()

  </details>

  **Реализация C:** [http.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3992)

  Источник: [http.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14133) · [http.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-357) · [Адаптер LMX: net.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14133)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f873a67c69bb23c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16169)

  Удаляет виртуальный хост с http-сервера.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_remove_virtual_host`](../../docs/core_catalog/bindings/net.lm2#L16169):**

  ```lm2
  net\event\libevent\evhttp_remove_virtual_host(input_http input_vhost)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_add_virtual_host()

  </details>

  **Реализация C:** [http.c:3958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3958)

  Источник: [http.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16160) · [http.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16160)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d307ed394366d75a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14478)

  Отправьте клиенту сообщение об ошибке HTML.

  **Форма вызова [`evhttp_send_error`](../../docs/core_catalog/bindings/net.lm2#L14478):**

  ```lm2
  net\event\libevent\evhttp_send_error(input_req input_error input_reason)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает страницу с ошибкой.

  </details>

  **Реализация C:** [http.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2967)

  Источник: [http.c:2962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2962) · [http.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-392) · [Адаптер LMX: net.lm2:14468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14468)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f7ca4e19496bb2a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14494)

  Отправьте клиенту ответ HTML.

  **Форма вызова [`evhttp_send_reply`](../../docs/core_catalog/bindings/net.lm2#L14494):**

  ```lm2
  net\event\libevent\evhttp_send_reply(input_req input_code input_reason input_databuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Тело ответа состоит из данных в databuf.  После вызова evhttp_send_reply() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3024)

  Источник: [http.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-404) · [Адаптер LMX: net.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14483) · [http.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14483)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ce9357ef813eeca1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14506)

  Отправьте еще один фрагмент данных как часть текущего фрагментированного ответа.

  **Форма вызова [`evhttp_send_reply_chunk`](../../docs/core_catalog/bindings/net.lm2#L14506):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk(input_req input_databuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Часть ответа состоит из данных в databuf.  После вызова evhttp_send_reply_chunk() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3087)

  Источник: [http.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-441) · [Адаптер LMX: net.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14499) · [http.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14499)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6b835b94b91ad8ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14522)

  Отправьте еще один фрагмент данных как часть текущего фрагментированного ответа.

  **Форма вызова [`evhttp_send_reply_chunk_with_cb`](../../docs/core_catalog/bindings/net.lm2#L14522):**

  ```lm2
  net\event\libevent\evhttp_send_reply_chunk_with_cb(input_arg1 input_arg2 input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Часть ответа состоит из данных в databuf.  После вызова evhttp_send_reply_chunk() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3060)

  Источник: [http.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-456) · [Адаптер LMX: net.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14511) · [http.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14511)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d9e629ddcc3bd2c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16352)

  Завершите фрагментированный ответ, освободив запрос при необходимости.

  **Форма вызова [`evhttp_send_reply_end`](../../docs/core_catalog/bindings/net.lm2#L16352):**

  ```lm2
  net\event\libevent\evhttp_send_reply_end(input_req)
  ```

  **Реализация C:** [http.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3092)

  Источник: [http.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329) · [http.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-479) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cc453a7502d3306f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14464)

  Инициировать ответ с использованием фрагментов Transfer-Encoding.

  **Форма вызова [`evhttp_send_reply_start`](../../docs/core_catalog/bindings/net.lm2#L14464):**

  ```lm2
  net\event\libevent\evhttp_send_reply_start(input_req input_code input_reason)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вызывающей стороне передавать ответ обратно клиенту и полезно, когда не все данные ответа доступны сразу или при отправке очень больших ответов.

  Вызывающему необходимо передать фрагменты данных с помощью evhttp_send_reply_chunk() и завершить ответ, вызвав evhttp_send_reply_end().

  </details>

  **Реализация C:** [http.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3033)

  Источник: [http.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-423) · [Адаптер LMX: net.lm2:14455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14455) · [http.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-438) · [Адаптер LMX: net.lm2:14455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14455)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0b514b3eebfc27a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14262)

  Устанавливает, какие method HTTP поддерживаются в запросах, принимаемых этим сервером и передаваемых в callback пользователя.

  **Форма вызова [`evhttp_set_allowed_methods`](../../docs/core_catalog/bindings/net.lm2#L14262):**

  ```lm2
  net\event\libevent\evhttp_set_allowed_methods(input_http input_methods)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если они не поддерживаются, они сгенерируют ответ "405 Method not allowed".

  По умолчанию сюда входят следующие method: GET, POST, HEAD, PUT, DELETE.

  </details>

  **Реализация C:** [http.c:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4070)

  Источник: [http.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-237) · [Адаптер LMX: net.lm2:14255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14255) · [http.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-249) · [Адаптер LMX: net.lm2:14255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14255)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e82a6e52f1b029bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14277)

  Установите callback, используемый для создания новых событий буфера для подключений к данному object evhttp.

  **Форма вызова [`evhttp_set_bevcb`](../../docs/core_catalog/bindings/net.lm2#L14277):**

  ```lm2
  net\event\libevent\evhttp_set_bevcb(input_http input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать это, чтобы переопределить type события буфера по умолчанию — например, чтобы этот object evhttp использовал события буфера SSL, а не незашифрованные.

  Новые буферные события должны быть выделены без установленного для них fd.

  </details>

  **Реализация C:** [http.c:4133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4133)

  Источник: [http.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14267) · [http.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14267)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a859ef4368d5f671).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14210)

  Установить callback для указанного URI

  **Результат:** 0 в случае успеха, -1, если callback уже существовал, -2 в случае сбоя.

  **Форма вызова [`evhttp_set_cb`](../../docs/core_catalog/bindings/net.lm2#L14210):**

  ```lm2
  net\event\libevent\evhttp_set_cb(input_http input_path input_cb input_cb_arg)
  ```

  **Реализация C:** [http.c:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4076)

  Источник: [http.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-251) · [Адаптер LMX: net.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14196) · [http.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-261) · [Адаптер LMX: net.lm2:14196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14196)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_97eb7b36643214ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14160)

  Установите значение, которое будет использоваться для заголовка Content-Type, если он не указан. Если string type контента — NULL, заголовок Content-Type не будет добавлен автоматически.

  **Форма вызова [`evhttp_set_default_content_type`](../../docs/core_catalog/bindings/net.lm2#L14160):**

  ```lm2
  net\event\libevent\evhttp_set_default_content_type(input_http input_content_type)
  ```

  **Реализация C:** [http.c:4064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4064)

  Источник: [http.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14152) · [http.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-234) · [Адаптер LMX: net.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14152)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2d1f2062c011cdc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14332)

  Установите flag подключения для сервера HTTP.

  **Результат:** 0 в случае успеха, в противном случае не ноль (например, если flag не поддерживается).

  **Форма вызова [`evhttp_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14332):**

  ```lm2
  net\event\libevent\evhttp_set_flags(input_http input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: EVHTTP_SERVER_*

  </details>

  **Реализация C:** [http.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4031)

  Источник: [http.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14323) · [http.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-388) · [Адаптер LMX: net.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14323)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_5bee38a79ea80d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14291)

  Установите callback для всех запросов, которые не перехватываются конкретными callback.

  **Форма вызова [`evhttp_set_gencb`](../../docs/core_catalog/bindings/net.lm2#L14291):**

  ```lm2
  net\event\libevent\evhttp_set_gencb(input_http input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывает указанный callback для всех запросов, которые не соответствуют ни одному из ранее указанных путей запроса.  Это обобщение для запросов, специально не настроенных с помощью evhttp_set_cb().

  </details>

  **Реализация C:** [http.c:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4125)

  Источник: [http.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-268) · [Адаптер LMX: net.lm2:14282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14282) · [http.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-280) · [Адаптер LMX: net.lm2:14282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14282)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e09ff1a1d859d314).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14239)

  Документ XXX.

  **Форма вызова [`evhttp_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L14239):**

  ```lm2
  net\event\libevent\evhttp_set_max_body_size(input_http input_max_body_size)
  ```

  <a id="worked-capi_e0a60e7e1a88893c"></a>
  **Пример на LMX · `evhttp_set_max_body_size`**

  Вызовем `evhttp_set_max_body_size` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\event\libevent\evhttp_set_max_body_size(http max_body_size)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [http.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4055)

  Источник: [http.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-221) · [Адаптер LMX: net.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14232) · [http.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-223) · [Адаптер LMX: net.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14232)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e0a60e7e1a88893c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14343)

  Установите timeout для запроса HTTP.

  **Форма вызова [`evhttp_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14343):**

  ```lm2
  net\event\libevent\evhttp_set_timeout(input_http input_timeout_in_secs)
  ```

  **Реализация C:** [http.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4009)

  Источник: [http.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14336) · [http.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:14336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14336)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_65418e68c6f93782).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14355)

  Установите timeout для запроса HTTP.

  **Форма вызова [`evhttp_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14355):**

  ```lm2
  net\event\libevent\evhttp_set_timeout_tv(input_http input_tv)
  ```

  **Реализация C:** [http.c:4022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4022)

  Источник: [http.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-368) · [Адаптер LMX: net.lm2:14348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14348) · [http.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-375) · [Адаптер LMX: net.lm2:14348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14348)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_41f9e215b852c997).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11054)

  Запустите сервер HTTP по указанному адресу и порту.

  **Результат:** pointer на вновь инициализированную structure сервера evhttp или NULL в случае ошибки

  **Форма вызова [`evhttp_start`](../../docs/core_catalog/bindings/net.lm2#L11054):**

  ```lm2
  net\event\libevent\evhttp_start(input_address input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запустите веб-сервер по указанному адресу и порту.

  устарело: невозможно указать базу событий.

  </details>

  **Реализация C:** [http.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3877)

  Источник: [http.c:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3872) · [http_compat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=ru#line-52) · [Адаптер LMX: net.lm2:11045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a77bb545a0e13832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `headers`, `key`, `value`, `http`, `evcon`, `req`, `cb`, `max_headers_size`, `new_max_headers_size` | Headers хранит пары key/value; add читает значение, find возвращает его. Http/evcon выбирает объект с лимитом заголовков в байтах. Req выбирает запрос; cb вызывается после разбора заголовков. |
| `uri`, `source_uri`, `str`, `html`, `flags`, `fragment`, `host`, `path`, `port`, `query`, `scheme`, `userinfo` | Parse читает source_uri и создаёт URI object; setters записывают соответствующие части. Encode/decode читает текст uri/str, htmlescape — html. Flags управляет обработкой URI. |
| `buf`, `limit`, `decode_plus`, `size_out`, `size`, `space_to_plus` | Join записывает URI в buf ёмкостью limit байтов. Decode_plus разрешает преобразование «+» в пробел; size_out получает длину результата. Encode читает size байтов и при space_to_plus кодирует пробел как «+». |

- [`net\event\evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14673)

  Добавляет заголовок в список существующих заголовков.

  **Результат:** 0 в случае успеха, -1 в противном случае.

  **Форма вызова [`evhttp_add_header`](../../docs/core_catalog/bindings/net.lm2#L14673):**

  ```lm2
  net\event\libevent\evhttp_add_header(input_headers input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_find_header(), evhttp_clear_headers()

  </details>

  **Реализация C:** [http.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2002)

  Источник: [http.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-877) · [Адаптер LMX: net.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14662) · [http.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-887) · [Адаптер LMX: net.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14662)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a9bcb9001b826de8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16372)

  Удаляет все заголовки из списка заголовков.

  **Форма вызова [`evhttp_clear_headers`](../../docs/core_catalog/bindings/net.lm2#L16372):**

  ```lm2
  net\event\libevent\evhttp_clear_headers(input_headers)
  ```

  **Реализация C:** [http.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1947)

  Источник: [http.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-889) · [Адаптер LMX: net.lm2:16367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16367) · [http.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:16367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16367)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c8d397bf731d9387).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L13975)

  **Форма вызова [`evhttp_connection_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L13975):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_headers_size(input_evcon input_new_max_headers_size)
  ```

  **Реализация C:** [http.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-643)

  Источник: [http.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-705) · [Адаптер LMX: net.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13969)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ba1410d6e7124574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10067)

  Вспомогательная function для декодирования string, закодированной URI. В отличие от evhttp_uridecode, он декодирует все символы плюса, которые появляются как _after_ первым символом вопросительного знака, но не декодирует знаки плюса, которые встречаются перед ним. Это не лучший способ декодировать URI полностью или частично.

  **Результат:** вновь выделенный незакодированный URI или NULL в случае сбоя

  **Форма вызова [`evhttp_decode_uri`](../../docs/core_catalog/bindings/net.lm2#L10067):**

  ```lm2
  net\event\libevent\evhttp_decode_uri(input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенная string должна быть освобождена вызывающей стороной

  устарел

  устарела: эта function устарела; вместо этого вы, вероятно, захотите использовать evhttp_uridecode.

  </details>

  **Реализация C:** [http.c:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3371)

  Источник: [http.c:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3369) · [http.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-931) · [Адаптер LMX: net.lm2:10058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10058)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_aca1b0c41c18e394).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10054)

  Вспомогательная function для кодирования string для включения в URI. Все символы заменяются их шестнадцатеричными эквивалентами (%22), за исключением символов, явно не зарезервированных RFC3986, то есть буквенно-цифровых символов ASCII, дефиса, точки, подчеркивания и тильды.

  **Результат:** вновь выделенная string в кодировке URI или NULL в случае сбоя

  **Форма вызова [`evhttp_encode_uri`](../../docs/core_catalog/bindings/net.lm2#L10054):**

  ```lm2
  net\event\libevent\evhttp_encode_uri(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенная string должна быть освобождена вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3326)

  Источник: [http.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-900) · [Адаптер LMX: net.lm2:10045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10045) · [http.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-912) · [Адаптер LMX: net.lm2:10045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10045)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7c8a493b0c15e0d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11562)

  Находит значение, принадлежащее заголовку.

  **Результат:** pointer на значение заголовка или NULL, если заголовок не найден.

  **Форма вызова [`evhttp_find_header`](../../docs/core_catalog/bindings/net.lm2#L11562):**

  ```lm2
  net\event\libevent\evhttp_find_header(input_headers input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_add_header(), evhttp_remove_header()

  </details>

  **Реализация C:** [http.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1908)

  Источник: [http.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-853) · [Адаптер LMX: net.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11553) · [http.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-863) · [Адаптер LMX: net.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11553)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_e69be39f4123204a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10007)

  Экранируйте символы HTML в string.

  **Результат:** экранированная string HTML или NULL в случае ошибки

  **Форма вызова [`evhttp_htmlescape`](../../docs/core_catalog/bindings/net.lm2#L10007):**

  ```lm2
  net\event\libevent\evhttp_htmlescape(input_html)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заменяет <, >, ", ' and & with <, >, ", ' и & соответственно.

  Возвращаемая string должна быть освобождена вызывающей стороной.

  Заменяет <, >, ", ' and & with <, >, ", ' и & соответственно.

  Возвращаемая string должна быть освобождена вызывающей стороной.

  </details>

  **Реализация C:** [http.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-270)

  Источник: [http.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-262) · [http.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1009) · [Адаптер LMX: net.lm2:10000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10000)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4ab9d71eac35d880).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14657)

  Удаляет заголовок из списка существующих заголовков.

  **Результат:** 0, если заголовок был удален, -1 в противном случае.

  **Форма вызова [`evhttp_remove_header`](../../docs/core_catalog/bindings/net.lm2#L14657):**

  ```lm2
  net\event\libevent\evhttp_remove_header(input_headers input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 0, если заголовок был успешно удален.
  Возвращает -1, если заголовок не найден.

  см.: evhttp_find_header(), evhttp_add_header()

  </details>

  **Реализация C:** [http.c:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1967)

  Источник: [http.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1961) · [http.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-866) · [Адаптер LMX: net.lm2:14648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14648)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_fb1a937be8260ae5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15396)

  Возвращает запрос URI (проанализированный)

  **Форма вызова [`evhttp_request_get_evhttp_uri`](../../docs/core_catalog/bindings/net.lm2#L15396):**

  ```lm2
  net\event\libevent\evhttp_request_get_evhttp_uri(input_req)
  ```

  **Реализация C:** [http.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4293)

  Источник: [http.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-820) · [Адаптер LMX: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15390) · [http.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-822) · [Адаптер LMX: net.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15390)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c29a56ba008f85b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16319)

  Возвращает входные заголовки

  **Форма вызова [`evhttp_request_get_input_headers`](../../docs/core_catalog/bindings/net.lm2#L16319):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_headers(input_req)
  ```

  **Реализация C:** [http.c:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4356)

  Источник: [http.c:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4355) · [http.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-832) · [Адаптер LMX: net.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16313)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_70426f64163af811).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16325)

  Возвращает выходные заголовки

  **Форма вызова [`evhttp_request_get_output_headers`](../../docs/core_catalog/bindings/net.lm2#L16325):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_headers(input_req)
  ```

  **Реализация C:** [http.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4362)

  Источник: [http.c:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4361) · [http.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-835) · [Адаптер LMX: net.lm2:16313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16313)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ea263fd03fca2bf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15367)

  Возвращает запрос URI.

  **Форма вызова [`evhttp_request_get_uri`](../../docs/core_catalog/bindings/net.lm2#L15367):**

  ```lm2
  net\event\libevent\evhttp_request_get_uri(input_req)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позволяет проверить запрос URI

  </details>

  **Реализация C:** [http.c:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4286)

  Источник: [http.c:4281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4281) · [http.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-817) · [Адаптер LMX: net.lm2:15356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15356)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_31fd7fe4a4d98f33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14435)

  Зарегистрируйте callback для дополнительного анализа заголовков запросов.

  **Форма вызова [`evhttp_request_set_header_cb`](../../docs/core_catalog/bindings/net.lm2#L14435):**

  ```lm2
  net\event\libevent\evhttp_request_set_header_cb(input_arg1 input_cb)
  ```

  **Реализация C:** [http.c:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4260)

  Источник: [http.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-559) · [Адаптер LMX: net.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14427) · [http.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-566) · [Адаптер LMX: net.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14427)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_dde82ef222567dd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14250)

  Документ XXX.

  **Форма вызова [`evhttp_set_max_headers_size`](../../docs/core_catalog/bindings/net.lm2#L14250):**

  ```lm2
  net\event\libevent\evhttp_set_max_headers_size(input_http input_max_headers_size)
  ```

  <a id="worked-capi_0bd1651f57b30cb7"></a>
  **Пример на LMX · `evhttp_set_max_headers_size`**

  Вызовем `evhttp_set_max_headers_size` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\event\libevent\evhttp_set_max_headers_size(http max_headers_size)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [http.c:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4046)

  Источник: [http.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-218) · [Адаптер LMX: net.lm2:14243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14243) · [http.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:14243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14243)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0bd1651f57b30cb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16362)

  Освободить всю memory, выделенную для анализируемого URI. Используйте это только для URI, сгенерированных evhttp_uri_parse.

  **Форма вызова [`evhttp_uri_free`](../../docs/core_catalog/bindings/net.lm2#L16362):**

  ```lm2
  net\event\libevent\evhttp_uri_free(input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: evhttp_uri_parse()

  </details>

  **Реализация C:** [http.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5093)

  Источник: [http.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1162) · [Адаптер LMX: net.lm2:16357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16357) · [http.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1170) · [Адаптер LMX: net.lm2:16357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16357)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d5b4aa672cefdbaa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15407)

  Возвращает часть фрагмента evhttp_uri (исключая начальный "#") или NULL, если для него не установлен фрагмент.

  **Форма вызова [`evhttp_uri_get_fragment`](../../docs/core_catalog/bindings/net.lm2#L15407):**

  ```lm2
  net\event\libevent\evhttp_uri_get_fragment(input_uri)
  ```

  **Реализация C:** [http.c:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5206)

  Источник: [http.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1070) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1073) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2945dc244802ed8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15415)

  Верните часть хоста evhttp_uri или NULL, если для него не установлен хост. Хост может быть либо обычным именем хоста (в соответствии с производством RFC 3986 "regname" ), либо адресом IPv4, либо пустой string, либо адресом IPv6 в квадратных скобках, либо адресом 'IP-Future' в квадратных скобках.

  **Форма вызова [`evhttp_uri_get_host`](../../docs/core_catalog/bindings/net.lm2#L15415):**

  ```lm2
  net\event\libevent\evhttp_uri_get_host(input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: наличие хоста NULL означает, что у URI нет раздела полномочий, но наличие хоста с пустой string означает, что у URI есть раздел полномочий без части хоста.  Например, "mailto:user@example.com" имеет хост NULL, а "file:///etc/motd" имеет хост "".

  </details>

  **Реализация C:** [http.c:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5186)

  Источник: [http.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1046) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1059) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6dbd4c370c500b40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15421)

  Возвращает часть пути evhttp_uri или NULL, если для него не установлен путь.

  **Форма вызова [`evhttp_uri_get_path`](../../docs/core_catalog/bindings/net.lm2#L15421):**

  ```lm2
  net\event\libevent\evhttp_uri_get_path(input_uri)
  ```

  **Реализация C:** [http.c:5196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5196)

  Источник: [http.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1063) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1065) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8c22f772b9cd6324).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15450)

  Верните часть порта evhttp_uri или -1, если порт не установлен.

  **Форма вызова [`evhttp_uri_get_port`](../../docs/core_catalog/bindings/net.lm2#L15450):**

  ```lm2
  net\event\libevent\evhttp_uri_get_port(input_uri)
  ```

  **Реализация C:** [http.c:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5191)

  Источник: [http.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1060) · [Адаптер LMX: net.lm2:15444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15444) · [http.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1062) · [Адаптер LMX: net.lm2:15444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15444)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_584bc9543b27f114).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15427)

  Вернуть часть запроса evhttp_uri (исключая ведущий "?") или NULL, если у него нет набора запросов.

  **Форма вызова [`evhttp_uri_get_query`](../../docs/core_catalog/bindings/net.lm2#L15427):**

  ```lm2
  net\event\libevent\evhttp_uri_get_query(input_uri)
  ```

  **Реализация C:** [http.c:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5201)

  Источник: [http.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1066) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1069) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b9de77590c65db88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15434)

  Верните схему evhttp_uri или NULL, если схема не установлена и evhttp_uri содержит Relative-Ref.

  **Форма вызова [`evhttp_uri_get_scheme`](../../docs/core_catalog/bindings/net.lm2#L15434):**

  ```lm2
  net\event\libevent\evhttp_uri_get_scheme(input_uri)
  ```

  **Реализация C:** [http.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5176)

  Источник: [http.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1036) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1039) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_275ad9585942f592).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15440)

  Верните часть информации о пользователе из evhttp_uri или NULL, если для него не установлена информация о пользователе.

  **Форма вызова [`evhttp_uri_get_userinfo`](../../docs/core_catalog/bindings/net.lm2#L15440):**

  ```lm2
  net\event\libevent\evhttp_uri_get_userinfo(input_uri)
  ```

  **Реализация C:** [http.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5181)

  Источник: [http.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1040) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401) · [http.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1045) · [Адаптер LMX: net.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6b7d430b789b8bb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14631)

  Объедините части uri из проанализированных данных, чтобы сформировать ссылку URI.

  **Результат:** объединенный uri в виде string или NULL в случае ошибки

  **Форма вызова [`evhttp_uri_join`](../../docs/core_catalog/bindings/net.lm2#L14631):**

  ```lm2
  net\event\libevent\evhttp_uri_join(input_uri input_buf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что для member evhttp_uri не выполняется экранирование зарезервированных символов, поэтому сгенерированная string может быть недействительной URI, если сами member evhttp_uri не являются допустимыми.

  см.: evhttp_uri_parse()

  </details>

  **Реализация C:** [http.c:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5112)

  Источник: [http.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1172) · [Адаптер LMX: net.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14620) · [http.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1186) · [Адаптер LMX: net.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14620)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_11e6c46eaa259ebc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15122)

  Верните новый пустой evhttp_uri без заданных field.

  **Форма вызова [`evhttp_uri_new`](../../docs/core_catalog/bindings/net.lm2#L15122):**

  ```lm2
  net\event\libevent\evhttp_uri_new()
  ```

  **Реализация C:** [http.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4656)

  Источник: [http.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1023) · [Адаптер LMX: net.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15116) · [http.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1027) · [Адаптер LMX: net.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15116)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c3055195b88196ac).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10028)

  Псевдоним для evhttp_uri_parse_with_flags(source_uri, 0)

  **Форма вызова [`evhttp_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L10028):**

  ```lm2
  net\event\libevent\evhttp_uri_parse(input_source_uri)
  ```

  **Реализация C:** [http.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4929)

  Источник: [http.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1158) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022) · [http.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1160) · [Адаптер LMX: net.lm2:10022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-10022)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_9194d51498631c40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11193)

  Вспомогательная function для анализа ссылки URI, как указано в RFC3986.

  **Результат:** контейнер uri для хранения проанализированных данных или NULL, если есть ошибка

  **Форма вызова [`evhttp_uri_parse_with_flags`](../../docs/core_catalog/bindings/net.lm2#L11193):**

  ```lm2
  net\event\libevent\evhttp_uri_parse_with_flags(input_source_uri input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function соответствует продукции URI-Reference из RFC3986, которая включает в себя оба URI, например

  схема://[[userinfo]@]foo.com[:порт]]/[путь][?запрос][#фрагмент]

  и относительные ссылки, такие как

  [путь][?запрос][#фрагмент]

  Любые части дополнительных элементов, отсутствующие в исходном URI, в результирующем evhttp_uri остаются установленными на NULL.  Если порт не указан, устанавливается значение -1.

  Обратите внимание, что для символов в string, экранированных процентами, декодирование не выполняется; если вы хотите их проанализировать, используйте evhttp_uridecode или evhttp_parse_query_str соответственно.

  Также обратите внимание, что большинство схем URI будут иметь дополнительные ограничения, о которых эта function не знает и которые не может проверить.  Например,
  mailto://www.example.com/cgi-bin/fortune.pl не является приемлемым URL-адресом mailto, http://www.example.com:99999/ не является приемлемым HTTP
  URL,  и ftp:username@example.com не является приемлемым FTP URL.
  . Тем не менее, все эти URL-адреса соответствуют RFC3986, и эта function принимает их все как действительный.

  см.: evhttp_uri_free()

  </details>

  **Реализация C:** [http.c:4935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4935)

  Источник: [http.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1106) · [Адаптер LMX: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184) · [http.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1141) · [Адаптер LMX: net.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11184)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_3e8b8c34c2a5ef50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14643)

  Изменяет flag, установленные для данного URI. Список flag см. в EVHTTP_URI_*.

  **Форма вызова [`evhttp_uri_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14643):**

  ```lm2
  net\event\libevent\evhttp_uri_set_flags(input_uri input_flags)
  ```

  **Реализация C:** [http.c:4665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4665)

  Источник: [http.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1029) · [Адаптер LMX: net.lm2:14636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14636) · [http.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1034) · [Адаптер LMX: net.lm2:14636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14636)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_95e8edce9deafbc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14536)

  Установите фрагмент evhttp_uri или очистите фрагмент, если фрагмент == NULL. Фрагмент не должен содержать начальный "#". Возвращает 0 в случае успеха, -1, если фрагмент имеет неправильный формат.

  **Форма вызова [`evhttp_uri_set_fragment`](../../docs/core_catalog/bindings/net.lm2#L14536):**

  ```lm2
  net\event\libevent\evhttp_uri_set_fragment(input_uri input_fragment)
  ```

  **Реализация C:** [http.c:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5286)

  Источник: [http.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1100) · [Адаптер LMX: net.lm2:14527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14527) · [http.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1104) · [Адаптер LMX: net.lm2:14527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14527)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_c8592880e75d0027).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14549)

  Установите хост evhttp_uri или очистите хост, если хост == NULL. Возвращает 0 в случае успеха, -1, если хост сформирован неправильно.

  **Форма вызова [`evhttp_uri_set_host`](../../docs/core_catalog/bindings/net.lm2#L14549):**

  ```lm2
  net\event\libevent\evhttp_uri_set_host(input_uri input_host)
  ```

  **Реализация C:** [http.c:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5242)

  Источник: [http.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1083) · [Адаптер LMX: net.lm2:14540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14540) · [http.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1086) · [Адаптер LMX: net.lm2:14540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14540)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_32a14deeb59b959d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14562)

  Задайте путь к evhttp_uri или очистите путь, если путь == NULL. Возвращает 0 в случае успеха, -1, если путь сформирован неправильно.

  **Форма вызова [`evhttp_uri_set_path`](../../docs/core_catalog/bindings/net.lm2#L14562):**

  ```lm2
  net\event\libevent\evhttp_uri_set_path(input_uri input_path)
  ```

  **Реализация C:** [http.c:5269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5269)

  Источник: [http.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1091) · [Адаптер LMX: net.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14553) · [http.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1094) · [Адаптер LMX: net.lm2:14553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14553)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_63284acaba0f8d5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14615)

  Установите порт evhttp_uri или очистите порт, если порт == -1. Возвращает 0 в случае успеха, -1, если порт сформирован неправильно.

  **Форма вызова [`evhttp_uri_set_port`](../../docs/core_catalog/bindings/net.lm2#L14615):**

  ```lm2
  net\event\libevent\evhttp_uri_set_port(input_uri input_port)
  ```

  **Реализация C:** [http.c:5258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5258)

  Источник: [http.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1087) · [Адаптер LMX: net.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14606) · [http.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1090) · [Адаптер LMX: net.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14606)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0db2fd4182333b1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14575)

  Установите запрос evhttp_uri или очистите запрос, если query== NULL. Запрос не должен включать начальный "?". Возвращает 0 в случае успеха и -1, если запрос сформирован неправильно.

  **Форма вызова [`evhttp_uri_set_query`](../../docs/core_catalog/bindings/net.lm2#L14575):**

  ```lm2
  net\event\libevent\evhttp_uri_set_query(input_uri input_query)
  ```

  **Реализация C:** [http.c:5278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5278)

  Источник: [http.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1095) · [Адаптер LMX: net.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14566) · [http.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1099) · [Адаптер LMX: net.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14566)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_fe2099d9698240ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14588)

  Установите схему evhttp_uri или очистите схему, если схема == NULL. Возвращает 0 в случае успеха, -1, если схема сформирована неправильно.

  **Форма вызова [`evhttp_uri_set_scheme`](../../docs/core_catalog/bindings/net.lm2#L14588):**

  ```lm2
  net\event\libevent\evhttp_uri_set_scheme(input_uri input_scheme)
  ```

  **Реализация C:** [http.c:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5225)

  Источник: [http.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1075) · [Адаптер LMX: net.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14579) · [http.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1078) · [Адаптер LMX: net.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14579)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_913eed7aff7d782a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14601)

  Установите информацию о пользователе evhttp_uri или очистите информацию о пользователе, если userinfo == NULL. Возвращает 0 в случае успеха, -1, если информация о пользователе имеет неправильный формат.

  **Форма вызова [`evhttp_uri_set_userinfo`](../../docs/core_catalog/bindings/net.lm2#L14601):**

  ```lm2
  net\event\libevent\evhttp_uri_set_userinfo(input_uri input_userinfo)
  ```

  **Реализация C:** [http.c:5234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5234)

  Источник: [http.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1079) · [Адаптер LMX: net.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14592) · [http.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-1082) · [Адаптер LMX: net.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14592)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_55ef37ee5d4da2b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11111)

  Вспомогательная function для декодирования экранированной string URI или parameter HTTP.

  **Результат:** вновь выделенный незакодированный URI или NULL в случае сбоя

  **Форма вызова [`evhttp_uridecode`](../../docs/core_catalog/bindings/net.lm2#L11111):**

  ```lm2
  net\event\libevent\evhttp_uridecode(input_uri input_decode_plus input_size_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если 'decode_plus' — это 1, то мы декодируем string как значение parameter HTTP и преобразуем все символы плюс ('+') в пробелы.  Если 'decode_plus' — это 0, мы оставляем все символы плюс без изменений.

  Возвращенная string должна быть освобождена вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3388)

  Источник: [http.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-948) · [Адаптер LMX: net.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11100) · [http.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-964) · [Адаптер LMX: net.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11100)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_d3fad805c50bd30e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11040)

  Как evhttp_encode_uri, но если 'size' неотрицательен, обрабатывайте string как длину 'size' в byte. Это позволяет кодировать string, которые могут содержать byte со значением 0.

  **Результат:** вновь выделяемая string в кодировке URI или NULL в случае сбоя.

  **Форма вызова [`evhttp_uriencode`](../../docs/core_catalog/bindings/net.lm2#L11040):**

  ```lm2
  net\event\libevent\evhttp_uriencode(input_str input_size input_space_to_plus)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенная string должна быть освобождена вызывающей стороной.

  Вспомогательные function для кодирования/декодирования string для включения в URI.
  Возвращенная string должна быть освобождена вызывающей стороной.

  </details>

  **Реализация C:** [http.c:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3276)

  Источник: [http.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3271) · [http.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-914) · [Адаптер LMX: net.lm2:11028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11028)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_552fcee1a0970684).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

### Объекты соединения и запроса

Запрос хранит параметры HTTP-сообщения и связан с соединением; callback обрабатывает его исход.

| Аргументы | Назначение и применение |
| --- | --- |
| `evcon`, `base`, `dnsbase`, `bev`, `address`, `port`, `family`, `flags` | Evcon — соединение, base/dnsbase — цикл и resolver, bev — транспорт. Create читает удалённые address/port; set_local_* задаёт локальные, get_peer возвращает удалённые. Family/flags выбирает режим соединения. |
| `req`, `type`, `uri`, `cb`, `arg`, `cbarg`, `cb_arg` | Req — запрос, type/uri задаёт HTTP-метод и путь. Cb с arg/cbarg/cb_arg обрабатывает завершение запроса, chunk, ошибку или закрытие соединения — по setter. |
| `tv`, `timeout_in_secs`, `retry_max`, `new_max_body_size` | Timeout задаётся timeval либо целыми секундами. Initial_retry_tv задаёт исходную задержку повтора, retry_max — предел повторов. New_max_body_size ограничивает тело в байтах. |

- [`net\event\evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16334)

  Отменяет ожидающий запрос HTTP.

  **Форма вызова [`evhttp_cancel_request`](../../docs/core_catalog/bindings/net.lm2#L16334):**

  ```lm2
  net\event\libevent\evhttp_cancel_request(input_req)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отменяет текущий запрос HTTP.  callback, связанный с этим запросом, не выполняется, и object запроса освобождается.  Если запрос в настоящее время обрабатывается, например. это продолжается, соответствующий object evhttp_connection будет сброшен.

  Запрос не может быть отменен, если его callback уже выполнен. Запрос может быть отменен повторно из его фрагментированного callback.

  </details>

  **Реализация C:** [http.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2870)

  Источник: [http.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-796) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329) · [http.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_dd8499459c0f7981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13708)

  Создайте и верните object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается разрешить адрес и установить соединение, когда ему предоставляется object HTTP-запроса.

  **Результат:** object evhttp_connection, который можно использовать для выполнения запросов, или NULL в случае ошибки

  **Форма вызова [`evhttp_connection_base_bufferevent_new`](../../docs/core_catalog/bindings/net.lm2#L13708):**

  ```lm2
  net\event\libevent\evhttp_connection_base_bufferevent_new(input_base input_dnsbase input_bev input_address input_port)
  ```

  **Реализация C:** [http.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2545)

  Источник: [http.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:13689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13689) · [http.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:13689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13689)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_93388c2d02ca7f83).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13684)

  Создайте и верните object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается разрешить адрес и установить соединение, когда ему предоставляется object HTTP-запроса.

  **Результат:** object evhttp_connection, который можно использовать для выполнения запросов, или NULL в случае ошибки

  **Форма вызова [`evhttp_connection_base_new`](../../docs/core_catalog/bindings/net.lm2#L13684):**

  ```lm2
  net\event\libevent\evhttp_connection_base_new(input_base input_dnsbase input_address input_port)
  ```

  **Реализация C:** [http.c:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2621)

  Источник: [http.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-631) · [Адаптер LMX: net.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13669) · [http.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-645) · [Адаптер LMX: net.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13669)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b1371f0f91385957).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16244)

  Освобождает http-соединение

  **Форма вызова [`evhttp_connection_free`](../../docs/core_catalog/bindings/net.lm2#L16244):**

  ```lm2
  net\event\libevent\evhttp_connection_free(input_evcon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Очистка object подключения

  </details>

  **Реализация C:** [http.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1230)

  Источник: [http.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1225) · [http.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-712) · [Адаптер LMX: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16239)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_dfc597a067da642c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16250)

  Отключает данный object соединения

  **Форма вызова [`evhttp_connection_free_on_completion`](../../docs/core_catalog/bindings/net.lm2#L16250):**

  ```lm2
  net\event\libevent\evhttp_connection_free_on_completion(input_evcon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Может использоваться, чтобы указать libevent освободить object соединения после завершения или сбоя последнего запроса.

  </details>

  **Реализация C:** [http.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1288)

  Источник: [http.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-716) · [Адаптер LMX: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16239) · [http.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-722) · [Адаптер LMX: net.lm2:16239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16239)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6e39fed00f6fbf29).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16215)

  Получите удаленный адрес, связанный с этим соединением. извлечено из getpeername() OR с сервера имен.

  **Результат:** NULL, если getpeername() возвращает неудачный результат или соединение не установлено, в противном случае возвращается pointer на структуру sockaddr_storage.

  **Форма вызова [`evhttp_connection_get_addr`](../../docs/core_catalog/bindings/net.lm2#L16215):**

  ```lm2
  net\event\libevent\evhttp_connection_get_addr(input_evcon)
  ```

  **Реализация C:** [http.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2724)

  Источник: [http.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-768) · [Адаптер LMX: net.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16207) · [http.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16207)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_bea85a12ccce48b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16260)

  Возвращает базовый event_base для этого соединения.

  **Форма вызова [`evhttp_connection_get_base`](../../docs/core_catalog/bindings/net.lm2#L16260):**

  ```lm2
  net\event\libevent\evhttp_connection_get_base(input_req)
  ```

  **Реализация C:** [http.c:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4247)

  Источник: [http.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254) · [http.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:16254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16254)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b82018826c2951d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16225)

  Верните событие буфера, которое использует evhttp_connection.

  **Форма вызова [`evhttp_connection_get_bufferevent`](../../docs/core_catalog/bindings/net.lm2#L16225):**

  ```lm2
  net\event\libevent\evhttp_connection_get_bufferevent(input_evcon)
  ```

  **Реализация C:** [http.c:2609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2609)

  Источник: [http.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-527) · [Адаптер LMX: net.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16219) · [http.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-531) · [Адаптер LMX: net.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16219)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_7ee680783acce6ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14085)

  Получите удаленный адрес и порт, связанные с этим соединением.

  **Форма вызова [`evhttp_connection_get_peer`](../../docs/core_catalog/bindings/net.lm2#L14085):**

  ```lm2
  net\event\libevent\evhttp_connection_get_peer(input_evcon input_address input_port)
  ```

  **Реализация C:** [http.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2716)

  Источник: [http.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-763) · [Адаптер LMX: net.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14076) · [http.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:14076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14076)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_8aad19b3b26eaf43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16235)

  Верните сервер HTTP, связанный с этим подключением, или NULL.

  **Форма вызова [`evhttp_connection_get_server`](../../docs/core_catalog/bindings/net.lm2#L16235):**

  ```lm2
  net\event\libevent\evhttp_connection_get_server(input_evcon)
  ```

  **Реализация C:** [http.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2615)

  Источник: [http.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-533) · [Адаптер LMX: net.lm2:16229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16229) · [http.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:16229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16229)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_002082a19f16e198).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11067)

  object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается установить соединение, когда ему предоставляется object HTTP-запроса.

  **Форма вызова [`evhttp_connection_new`](../../docs/core_catalog/bindings/net.lm2#L11067):**

  ```lm2
  net\event\libevent\evhttp_connection_new(input_address input_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает соединение TCP с указанным портом и по завершении выполняет callback.  Неудача или успех обозначается переданным object соединения.

  Хотя этот интерфейс принимает имя хоста, он предназначен для приема только числовых имен хостов, чтобы неблокирующее разрешение DNS могло происходить в другом месте.

  устарело: невозможно указать базу событий.

  </details>

  **Реализация C:** [http.c:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2539)

  Источник: [http.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2528) · [http_compat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:11058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11058)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_a226a6613f60cb53).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14098)

  Связывает базу событий с соединением — может вызываться только для только что созданного object соединения, который еще не использовался.

  **Форма вызова [`evhttp_connection_set_base`](../../docs/core_catalog/bindings/net.lm2#L14098):**

  ```lm2
  net\event\libevent\evhttp_connection_set_base(input_evcon input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: XXXX Почему?

  </details>

  **Реализация C:** [http.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2650)

  Источник: [http_compat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:14090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14090) · [http_compat.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp_compat.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:14090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14090)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_454bed15c66250e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14001)

  Установите callback для закрытия соединения.

  **Форма вызова [`evhttp_connection_set_closecb`](../../docs/core_catalog/bindings/net.lm2#L14001):**

  ```lm2
  net\event\libevent\evhttp_connection_set_closecb(input_evcon input_arg2 input_arg3)
  ```

  **Реализация C:** [http.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2708)

  Источник: [http.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-758) · [Адаптер LMX: net.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13992) · [http.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-760) · [Адаптер LMX: net.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13992)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_efeeccb38c2a0cf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14013)

  Установите подсказку семейства для запросов DNS.

  **Форма вызова [`evhttp_connection_set_family`](../../docs/core_catalog/bindings/net.lm2#L14013):**

  ```lm2
  net\event\libevent\evhttp_connection_set_family(input_evcon input_family)
  ```

  **Реализация C:** [http.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2627)

  Источник: [http.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-649) · [Адаптер LMX: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14006) · [http.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-653) · [Адаптер LMX: net.lm2:14006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14006)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_895c80bc392058f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14026)

  Установите flag подключения.

  **Результат:** 0 в случае успеха, в противном случае не ноль (например, если flag не поддерживается).

  **Форма вызова [`evhttp_connection_set_flags`](../../docs/core_catalog/bindings/net.lm2#L14026):**

  ```lm2
  net\event\libevent\evhttp_connection_set_flags(input_evcon input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: EVHTTP_CON_*

  </details>

  **Реализация C:** [http.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2633)

  Источник: [http.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-666) · [Адаптер LMX: net.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14017) · [http.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-674) · [Адаптер LMX: net.lm2:14017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14017)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_b82ff23275d63f4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14063)

  Устанавливает задержку перед повторной попыткой запросов по этому соединению. Это используется только в том случае, если evhttp_connection_set_retries используется для того, чтобы количество повторов было не меньше одной. Каждая повторная попытка после первой длится в два раза дольше, чем предыдущая.

  **Форма вызова [`evhttp_connection_set_initial_retry_tv`](../../docs/core_catalog/bindings/net.lm2#L14063):**

  ```lm2
  net\event\libevent\evhttp_connection_set_initial_retry_tv(input_evcon input_tv)
  ```

  **Реализация C:** [http.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2689)

  Источник: [http.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-745) · [Адаптер LMX: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14053) · [http.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-750) · [Адаптер LMX: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14053)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_357fefcb26579f06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L13954)

  устанавливает IP-адрес, с которого осуществляются http-соединения

  **Форма вызова [`evhttp_connection_set_local_address`](../../docs/core_catalog/bindings/net.lm2#L13954):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_address(input_evcon input_address)
  ```

  **Реализация C:** [http.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1293)

  Источник: [http.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-724) · [Адаптер LMX: net.lm2:13947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13947) · [http.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-726) · [Адаптер LMX: net.lm2:13947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13947)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_35271eff872f1dc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L13987)

  устанавливает локальный порт, с которого выполняются http-соединения

  **Форма вызова [`evhttp_connection_set_local_port`](../../docs/core_catalog/bindings/net.lm2#L13987):**

  ```lm2
  net\event\libevent\evhttp_connection_set_local_port(input_evcon input_port)
  ```

  **Реализация C:** [http.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1304)

  Источник: [http.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-729) · [Адаптер LMX: net.lm2:13980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13980) · [http.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:13980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13980)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0399a7df95b2ea8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L13965)

  **Форма вызова [`evhttp_connection_set_max_body_size`](../../docs/core_catalog/bindings/net.lm2#L13965):**

  ```lm2
  net\event\libevent\evhttp_connection_set_max_body_size(input_evcon input_new_max_body_size)
  ```

  **Реализация C:** [http.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-652)

  Источник: [http.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-709) · [Адаптер LMX: net.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-13959)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_1d8a18a8801fe72a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14037)

  Устанавливает лимит повторов для этого соединения — -1 повторяется бесконечно.

  **Форма вызова [`evhttp_connection_set_retries`](../../docs/core_catalog/bindings/net.lm2#L14037):**

  ```lm2
  net\event\libevent\evhttp_connection_set_retries(input_evcon input_retry_max)
  ```

  **Реализация C:** [http.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2701)

  Источник: [http.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-753) · [Адаптер LMX: net.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14030) · [http.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-755) · [Адаптер LMX: net.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14030)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0800f58d49cee447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14048)

  Устанавливает timeout в секундах для событий, связанных с этим соединением

  **Форма вызова [`evhttp_connection_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L14048):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout(input_evcon input_timeout_in_secs)
  ```

  **Реализация C:** [http.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2660)

  Источник: [http.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-734) · [Адаптер LMX: net.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14041) · [http.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-736) · [Адаптер LMX: net.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14041)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f92bcee24dbc9359).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14071)

  Устанавливает timeout для событий, связанных с этим соединением. Принимает структуру timeval.

  **Форма вызова [`evhttp_connection_set_timeout_tv`](../../docs/core_catalog/bindings/net.lm2#L14071):**

  ```lm2
  net\event\libevent\evhttp_connection_set_timeout_tv(input_evcon input_tv)
  ```

  **Реализация C:** [http.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2674)

  Источник: [http.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-739) · [Адаптер LMX: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14053) · [http.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-742) · [Адаптер LMX: net.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14053)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_dcb9ed19dc55d4f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14116)

  Сделайте запрос HTTP через указанное соединение.

  **Результат:** 0 в случае успеха, -1 в случае неудачи.

  **Форма вызова [`evhttp_make_request`](../../docs/core_catalog/bindings/net.lm2#L14116):**

  ```lm2
  net\event\libevent\evhttp_make_request(input_evcon input_req input_type input_uri)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Соединение получает право собственности на запрос.  В случае сбоя object запроса больше не действителен, поскольку он был освобожден.

  Запускает запрос HTTP к предоставленному object evhttp_connection.
  Если object подключения еще не подключен к веб-серверу, это запустит соединение.

  см.: evhttp_cancel_request()

  </details>

  **Реализация C:** [http.c:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2814)

  Источник: [http.c:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2807) · [http.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-778) · [Адаптер LMX: net.lm2:14103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14103)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_6955299b877232a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16340)

  Освобождает object запроса и удаляет связанные события.

  **Форма вызова [`evhttp_request_free`](../../docs/core_catalog/bindings/net.lm2#L16340):**

  ```lm2
  net\event\libevent\evhttp_request_free(input_req)
  ```

  **Реализация C:** [http.c:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4195)

  Источник: [http.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-627) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329) · [http.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-629) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_01da5910a3d4e38f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15377)

  Возвращает команду запроса

  **Форма вызова [`evhttp_request_get_command`](../../docs/core_catalog/bindings/net.lm2#L15377):**

  ```lm2
  net\event\libevent\evhttp_request_get_command(input_req)
  ```

  **Реализация C:** [http.c:4339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4339)

  Источник: [http.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-823) · [Адаптер LMX: net.lm2:15371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15371) · [http.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-825) · [Адаптер LMX: net.lm2:15371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15371)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_43b8199b89b4be7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16309)

  Возвращает object соединения, связанный с запросом, или NULL.

  **Форма вызова [`evhttp_request_get_connection`](../../docs/core_catalog/bindings/net.lm2#L16309):**

  ```lm2
  net\event\libevent\evhttp_request_get_connection(input_req)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователю необходимо либо явно освободить запрос, либо вызвать evhttp_send_reply_end().

  </details>

  **Реализация C:** [http.c:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4241)

  Источник: [http.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-689) · [Адаптер LMX: net.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16303) · [http.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-696) · [Адаптер LMX: net.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_01e221f9c5152015).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16273)

  Возвращает хост, связанный с запросом. Если клиент отправляет абсолютный URI, предпочтительна часть хоста. В противном случае во входных заголовках выполняется поиск заголовка Host:. NULL возвращается, если не указан абсолютный заголовок URI или Host:.

  **Форма вызова [`evhttp_request_get_host`](../../docs/core_catalog/bindings/net.lm2#L16273):**

  ```lm2
  net\event\libevent\evhttp_request_get_host(input_req)
  ```

  **Реализация C:** [http.c:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4301)

  Источник: [http.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-844) · [Адаптер LMX: net.lm2:16265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16265) · [http.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-849) · [Адаптер LMX: net.lm2:16265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16265)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_cfb17dc50d213332).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16293)

  Возвращает input buffer

  **Форма вызова [`evhttp_request_get_input_buffer`](../../docs/core_catalog/bindings/net.lm2#L16293):**

  ```lm2
  net\event\libevent\evhttp_request_get_input_buffer(input_req)
  ```

  **Реализация C:** [http.c:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4368)

  Источник: [http.c:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4367) · [http.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-838) · [Адаптер LMX: net.lm2:16287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16287)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4016acbccf745e1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16299)

  Возвращает output buffer

  **Форма вызова [`evhttp_request_get_output_buffer`](../../docs/core_catalog/bindings/net.lm2#L16299):**

  ```lm2
  net\event\libevent\evhttp_request_get_output_buffer(input_req)
  ```

  **Реализация C:** [http.c:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4374)

  Источник: [http.c:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4373) · [http.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-841) · [Адаптер LMX: net.lm2:16287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16287)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_4e94d138804d657e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15386)

  **Форма вызова [`evhttp_request_get_response_code`](../../docs/core_catalog/bindings/net.lm2#L15386):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code(input_req)
  ```

  **Реализация C:** [http.c:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4344)

  Источник: [http.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15381)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_f5b1db26f13cd9cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15361)

  **Форма вызова [`evhttp_request_get_response_code_line`](../../docs/core_catalog/bindings/net.lm2#L15361):**

  ```lm2
  net\event\libevent\evhttp_request_get_response_code_line(input_req)
  ```

  **Реализация C:** [http.c:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4350)

  Источник: [http.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-830) · [Адаптер LMX: net.lm2:15356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-15356)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_152274f7869665cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16283)

  Возвращает 1, если запрос принадлежит пользователю.

  **Форма вызова [`evhttp_request_is_owned`](../../docs/core_catalog/bindings/net.lm2#L16283):**

  ```lm2
  net\event\libevent\evhttp_request_is_owned(input_req)
  ```

  <a id="worked-capi_eb45204751b91773"></a>
  **Пример на LMX · `evhttp_request_is_owned`**

  Сохраним ответ `evhttp_request_is_owned` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := net\event\libevent\evhttp_request_is_owned(req)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [http.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4235)

  Источник: [http.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-685) · [Адаптер LMX: net.lm2:16277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16277) · [http.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-687) · [Адаптер LMX: net.lm2:16277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16277)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eb45204751b91773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11221)

  Создает новый object запроса, который необходимо заполнить parameter запроса. callback выполняется, когда запрос завершен или произошла ошибка.

  **Форма вызова [`evhttp_request_new`](../../docs/core_catalog/bindings/net.lm2#L11221):**

  ```lm2
  net\event\libevent\evhttp_request_new(input_cb input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запросить связанные function

  </details>

  **Реализация C:** [http.c:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4145)

  Источник: [http.c:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4140) · [http.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:11212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-11212)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_eeac49bf6df4d820).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16346)

  Становится владельцем object запроса

  **Форма вызова [`evhttp_request_own`](../../docs/core_catalog/bindings/net.lm2#L16346):**

  ```lm2
  net\event\libevent\evhttp_request_own(input_req)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Может использоваться в callback запроса, чтобы сохранять запрос до тех пор, пока evhttp_request_free() не будет явно вызван пользователем.

  </details>

  **Реализация C:** [http.c:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4229)

  Источник: [http.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-677) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329) · [http.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-683) · [Адаптер LMX: net.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-16329)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_2c53daff04bab4c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14410)

  Включить доставку фрагментов запрашивающей стороне.

  **Форма вызова [`evhttp_request_set_chunked_cb`](../../docs/core_catalog/bindings/net.lm2#L14410):**

  ```lm2
  net\event\libevent\evhttp_request_set_chunked_cb(input_arg1 input_cb)
  ```

  **Реализация C:** [http.c:4253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4253)

  Источник: [http.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14401) · [http.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-556) · [Адаптер LMX: net.lm2:14401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14401)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_0664615b530cd24e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14422)

  Установите callback для ошибок

  **Форма вызова [`evhttp_request_set_error_cb`](../../docs/core_catalog/bindings/net.lm2#L14422):**

  ```lm2
  net\event\libevent\evhttp_request_set_error_cb(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type ошибок см. в evhttp_request_error.

  В случае ошибки будут вызваны как callback при ошибке, так и обычный callback, callback при ошибке вызывается перед обычным callback.

  </details>

  **Реализация C:** [http.c:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4267)

  Источник: [http.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:14415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14415) · [http.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-608) · [Адаптер LMX: net.lm2:14415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14415)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_ec08f0282f0c5a54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

- [`net\event\evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14450)

  Установите callback, который будет вызываться по завершении запроса function evhttp_send_*.

  **Форма вызова [`evhttp_request_set_on_complete_cb`](../../docs/core_catalog/bindings/net.lm2#L14450):**

  ```lm2
  net\event\libevent\evhttp_request_set_on_complete_cb(input_req input_cb input_cb_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback будет вызвана по завершении запроса после записи выходных данных и до уничтожения object evhttp_request. Это может быть полезно для отслеживания ресурсов, связанных с запросом (например, показателей времени).

  </details>

  **Реализация C:** [http.c:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4274)

  Источник: [http.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-611) · [Адаптер LMX: net.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14440) · [http.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Finclude%2Fevent2%2Fhttp.h&lang=ru#line-624) · [Адаптер LMX: net.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-14440)

  [Полная справка](../../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#method-capi_01f61cd6724b1a3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)

[Все группы операторов](../operators.ru.md) · [Сетевые события](net-event.ru.md)
