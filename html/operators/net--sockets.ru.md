# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L3662) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18701) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L7881) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L8240) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-sockets"></a>
## Сокеты и операции соединения

### Соединение и его состояние

Создание, привязка адреса и connect или listen подготавливают соединение к обмену.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `thesocket`, `socket`, `s`, `stream`, `conn`, `pcb`, `new_sock`, `new_conn` | Сокет/stream/PCB задаёт соединение. APR create/accept записывает новый сокет через new_sock; netconn accept — через new_conn. |
| `sa`, `address`, `addr`, `addrlen`, `host`, `port`, `name`, `namelen`, `ipaddr` | Bind читает локальный адрес, connect — удалённый. Accept возвращает адрес клиента; у lwIP addrlen задаёт ёмкость sockaddr и получает фактическую длину в байтах. В accept_filter name/args задают имя и параметры фильтра. |
| `family`, `domain`, `type`, `protocol`, `t`, `proto`, `backlog`, `how`, `shut_rx`, `shut_tx`, `if_idx`, `devnum` | Family/domain выбирает семейство адресов, type/t — вид сокета, protocol/proto — протокол. Backlog ограничивает очередь accept; how или shut_rx/shut_tx выбирает направление shutdown. If_idx выбирает интерфейс, devnum — последовательное устройство. |
| `event`, `callback`, `udata`, `connection_pool`, `cont`, `args` | Dyad удаляет callback для event с указанным udata; netconn получает callback событий при создании. Connection_pool/cont задаёт APR pool для нового сокета. |
| `application_id`, `client_id`, `creation_timestamp`, `expiration_timestamp`, `handshake_timeout` | Connect token содержит ID приложения/клиента. Timestamps — Unix time в секундах; handshake_timeout — срок ожидания handshake в секундах. |
| `address_list`, `address_count`, `client_to_server_key`, `server_to_client_key`, `shared_secret_key`, `user_data`, `token_ptr_out` | Address_list содержит address_count адресов серверов. Ключи направлений шифруют обмен; shared_secret_key подписывает token. User_data — данные клиента; token_ptr_out должен вмещать CN_CONNECT_TOKEN_SIZE байтов. |

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L794)

  Принять новый запрос на подключение

  **Форма вызова [`apr_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L794):**

  ```lm2
  net\apr\socket_accept(input_new_sock input_sock input_connection_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-162) · [unix/sockets.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-247) · [win32/sockets.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-253)

  Источник: [apr_network_io.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-364) · [Адаптер LMX: net.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-783) · [apr_network_io.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-375) · [Адаптер LMX: net.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_89aaa2a776f6b29d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L547)

  Установите фильтр приема уровня OS. имя и аргументы должны были быть объявлены как const char *, как в APR 2.0.

  **Форма вызова [`apr_socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L547):**

  ```lm2
  net\apr\socket_accept_filter(input_sock input_name input_args)
  ```

  **Реализация C:** [sockopt.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-410)

  Источник: [apr_network_io.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-842) · [Адаптер LMX: net.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-537) · [apr_network_io.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-851) · [Адаптер LMX: net.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c836d88c621b287).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L455)

  Привяжите socket к связанному с ним порту. Возможно, именно здесь мы узнаем, есть ли какой-либо другой процесс, использующий выбранный порт.

  **Форма вызова [`apr_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L455):**

  ```lm2
  net\apr\socket_bind(input_sock input_sa)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-136) · [unix/sockets.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-216) · [win32/sockets.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-213)

  Источник: [apr_network_io.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-446) · [apr_network_io.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-351) · [Адаптер LMX: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edbb6a3b227375ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L857)

  Закройте socket.

  **Форма вызова [`apr_socket_close`](../../docs/core_catalog/bindings/net.lm2#L857):**

  ```lm2
  net\apr\socket_close(input_thesocket)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-130) · [unix/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-211) · [win32/sockets.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-207)

  Источник: [apr_network_io.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-851) · [apr_network_io.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05d69f9e4ef6480b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L462)

  Выполните запрос на подключение к socket на том же или другом компьютере.

  **Форма вызова [`apr_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L462):**

  ```lm2
  net\apr\socket_connect(input_sock input_sa)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-194) · [unix/sockets.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-388) · [win32/sockets.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-376)

  Источник: [apr_network_io.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-379) · [Адаптер LMX: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-446) · [apr_network_io.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-385) · [Адаптер LMX: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_92aeb9216719bc30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L778)

  Создайте socket.

  **Форма вызова [`apr_socket_create`](../../docs/core_catalog/bindings/net.lm2#L778):**

  ```lm2
  net\apr\socket_create(input_new_sock input_family input_type input_protocol input_cont)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-82) · [unix/sockets.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-116) · [win32/sockets.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-93)

  Источник: [apr_network_io.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-764) · [apr_network_io.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-317) · [Адаптер LMX: net.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_080db3e2d5a1a304).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287)

  Прослушивайте связанный socket на наличие соединений.

  **Форма вызова [`apr_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287):**

  ```lm2
  net\apr\socket_listen(input_sock input_backlog)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-153) · [unix/sockets.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-239) · [win32/sockets.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-230)

  Источник: [apr_network_io.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-354) · [Адаптер LMX: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-278) · [apr_network_io.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_daa49d1e37e35939).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L359)

  Выключение чтения, записи или обеих сторон socket. На самом деле это не закрывает descriptor socket, а просто контролирует, какие вызовы все еще действительны в socket.

  **Форма вызова [`apr_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L359):**

  ```lm2
  net\apr\socket_shutdown(input_thesocket input_how)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_shutdown_how_e

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-119) · [unix/sockets.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-205) · [win32/sockets.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-176)

  Источник: [apr_network_io.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-322) · [Адаптер LMX: net.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-348) · [apr_network_io.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-335) · [Адаптер LMX: net.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-348)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a6d37b218a2e3cce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4186)

  Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

  **Форма вызова [`cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4186):**

  ```lm2
  net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рекомендуется настроить веб-сервис специально для того, чтобы игроки могли аутентифицироваться (входить в систему). После аутентификации веб-сервис может вызвать эту function и передать token подключения клиенту. Затем клиент может прочитать общедоступный раздел token подключения и увидеть `address_list` серверов, к которым он пытается подключиться. Затем клиент отправляет token подключения на один из этих серверов, чтобы начать подтверждение соединения. Если рукопожатие завершится успешно, клиент подключится к серверу.

  token подключения защищен примитивом AEAD (https://en.wikipedia.org/wiki/Authenticated_encryption),, что означает, что token не может быть изменен или подделан до тех пор, пока не произойдет утечка `shared_secret_key`. В случае случайной утечки вашего secret key вы всегда можете создать новый и распространить его на свои веб-сервисы и игровые серверы.

  </details>

  **Реализация в заголовке:** [cute_net.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5570) · [Адаптер LMX: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149)

  Источник: [cute_net.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_93ec65605d376fc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8183)

  **Форма вызова [`dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8183):**

  ```lm2
  net\dyad\dyad_close(input_stream)
  ```

  **Реализация C:** [dyad.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-922)

  Источник: [dyad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8b31b3ea8acb4da9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:89 (dyad: dyad_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)

- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7958)

  **Форма вызова [`dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7958):**

  ```lm2
  net\dyad\dyad_connect(input_stream input_host input_port)
  ```

  **Реализация C:** [dyad.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1010)

  Источник: [dyad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:7948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7948)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_630ddf05ab68f9ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:82 (dyad: dyad_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:7948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7948)

- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8050)

  **Фрагмент исходного примера:**

  ```c
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8050):**

  ```lm2
  net\dyad\dyad_listen(input_stream input_port)
  ```

  **Реализация C:** [dyad.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1005)

  Источник: [dyad.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8042) · [echoserv.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_03653648ed0903e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:79 (dyad: dyad_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8042)

- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7975)

  **Форма вызова [`dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7975):**

  ```lm2
  net\dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
  ```

  **Реализация C:** [dyad.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-951)

  Источник: [dyad.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7963)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_790a2019d66ce168).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:80 (dyad: dyad_listenEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7963)

- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8108)

  **Фрагмент исходного примера:**

  ```c

  int main(void) {
    dyad_Stream *s;
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8108):**

  ```lm2
  net\dyad\dyad_newStream()
  ```

  **Реализация C:** [dyad.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-870)

  Источник: [dyad.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8103) · [echoserv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_82f44c29c13d60b5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:78 (dyad: dyad_newStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8103)

- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8027)

  **Форма вызова [`dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8027):**

  ```lm2
  net\dyad\dyad_removeAllListeners(input_stream input_event)
  ```

  **Реализация C:** [dyad.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-908)

  Источник: [dyad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:8020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8020)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_d99ba88aa0fa73fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:87 (dyad: dyad_removeAllListeners)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:8020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8020)

- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8075)

  **Форма вызова [`dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8075):**

  ```lm2
  net\dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
  ```

  **Реализация C:** [dyad.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-895)

  Источник: [dyad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3e7dd30bcd6cc18a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:85 (dyad: dyad_removeListener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)

- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8120)

  **Форма вызова [`dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8120):**

  ```lm2
  net\dyad\dyad_shutdown()
  ```

  **Реализация C:** [dyad.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-812)

  Источник: [dyad.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ee3b2ae7082936e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:70 (dyad: dyad_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8617)

  **Форма вызова [`enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8617):**

  ```lm2
  net\enet\enet_socket_accept(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404) · [win32.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-287)

  Источник: [enet.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-503) · [Адаптер LMX: net.lm2:8610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8610) · [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_2b5a0667c6356a64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:503 (enet: enet_socket_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-503) · [Адаптер LMX: net.lm2:8610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8610)

- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8673)

  **Форма вызова [`enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8673):**

  ```lm2
  net\enet\enet_socket_bind(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248) · [win32.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-143)

  Источник: [enet.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8666) · [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_55b4ee12db086ad9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:500 (enet: enet_socket_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8666)

- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8679)

  **Форма вызова [`enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8679):**

  ```lm2
  net\enet\enet_socket_connect(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385) · [win32.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-268)

  Источник: [enet.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-504) · [Адаптер LMX: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8666) · [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8bd13727cd9bfd27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:504 (enet: enet_socket_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-504) · [Адаптер LMX: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8666)

- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8458)

  **Форма вызова [`enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8458):**

  ```lm2
  net\enet\enet_socket_create(input_arg1)
  ```

  **Реализация C — варианты исходников:** [unix.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-294) · [win32.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-189)

  Источник: [enet.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8453) · [enet.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-499) · [Адаптер LMX: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8453)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_67d12146cf03a855).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:499 (enet: enet_socket_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-499) · [Адаптер LMX: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8453)

- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8605)

  **Форма вызова [`enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8605):**

  ```lm2
  net\enet\enet_socket_listen(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288) · [win32.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-183)

  Источник: [enet.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:8598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8598) · [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_09a81d54f42de622).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:502 (enet: enet_socket_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:8598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8598)

- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8593)

  **Форма вызова [`enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8593):**

  ```lm2
  net\enet\enet_socket_shutdown(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427) · [win32.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-310)

  Источник: [enet.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8586) · [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_e954a58a9a70648a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:510 (enet: enet_socket_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8586)

- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19760)

  **Форма вызова [`lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19760):**

  ```lm2
  net\lwip\lwip_accept(input_s input_addr input_addrlen)
  ```

  Источник: [sockets.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19751)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f74ae4d18f2aadb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19705)

  **Форма вызова [`lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19705):**

  ```lm2
  net\lwip\lwip_bind(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:19696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c2ebec2a8083ac5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19025)

  **Форма вызова [`lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19025):**

  ```lm2
  net\lwip\lwip_close(input_s)
  ```

  Источник: [sockets.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:19020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19020)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2b649d850b1bc8af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19712)

  **Форма вызова [`lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19712):**

  ```lm2
  net\lwip\lwip_connect(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-603) · [Адаптер LMX: net.lm2:19696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19696)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c775303dc2512711).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19036)

  **Форма вызова [`lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19036):**

  ```lm2
  net\lwip\lwip_listen(input_s input_backlog)
  ```

  Источник: [sockets.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:19029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19029)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63393506bf59c0f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19060)

  **Форма вызова [`lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19060):**

  ```lm2
  net\lwip\lwip_shutdown(input_s input_how)
  ```

  Источник: [sockets.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4258e281f542a082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19016)

  **Форма вызова [`lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19016):**

  ```lm2
  net\lwip\lwip_socket(input_domain input_type input_protocol)
  ```

  Источник: [sockets.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-615) · [Адаптер LMX: net.lm2:19007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19007)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_076d648319c28b5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20769)

  **Форма вызова [`netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20769):**

  ```lm2
  net\lwip\netconn_accept(input_conn input_new_conn)
  ```

  Источник: [api.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-331) · [Адаптер LMX: net.lm2:20762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20762) · [api.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:20762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20762)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6bee189543bb6e9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20684)

  **Форма вызова [`netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20684):**

  ```lm2
  net\lwip\netconn_bind(input_conn input_addr input_port)
  ```

  Источник: [api.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-323) · [Адаптер LMX: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675) · [api.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-326) · [Адаптер LMX: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7cf620e70e3c3413).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20878)

  **Форма вызова [`netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20878):**

  ```lm2
  net\lwip\netconn_bind_if(input_conn input_if_idx)
  ```

  Источник: [api.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:20871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20871)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2557aa88f6fe24b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L24215)

  **Форма вызова [`netconn_close`](../../docs/core_catalog/bindings/net.lm2#L24215):**

  ```lm2
  net\lwip\netconn_close(input_conn)
  ```

  Источник: [api.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a97db2c5dcda569d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20691)

  **Форма вызова [`netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20691):**

  ```lm2
  net\lwip\netconn_connect(input_conn input_addr input_port)
  ```

  Источник: [api.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_59adbfc8da68fca5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L24220)

  **Форма вызова [`netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L24220):**

  ```lm2
  net\lwip\netconn_delete(input_conn)
  ```

  Источник: [api.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_caf2e1fc791cd7dd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24225)

  **Форма вызова [`netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24225):**

  ```lm2
  net\lwip\netconn_disconnect(input_conn)
  ```

  Источник: [api.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-329) · [Адаптер LMX: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b6977505c64c211c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20867)

  **Форма вызова [`netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20867):**

  ```lm2
  net\lwip\netconn_listen_with_backlog(input_conn input_backlog)
  ```

  Источник: [api.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:20860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20860)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e56c5cb0804e786a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19467)

  **Форма вызова [`netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19467):**

  ```lm2
  net\lwip\netconn_new_with_proto_and_callback(input_t input_proto input_callback)
  ```

  Источник: [api.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-307) · [Адаптер LMX: net.lm2:19458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19458) · [api.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:19458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19458)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d4040f04438be836).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L24235)

  **Форма вызова [`netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L24235):**

  ```lm2
  net\lwip\netconn_prepare_delete(input_conn)
  ```

  Источник: [api.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4fcdbfbfd42f9ed).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20892)

  **Форма вызова [`netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20892):**

  ```lm2
  net\lwip\netconn_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  Источник: [api.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-351) · [Адаптер LMX: net.lm2:20883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20883)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c40cf28fc55ce46a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22438)

  **Результат:** error code lwIP.
  - ERR_OK. Успешный. Никакой ошибки не произошло.
  - ERR_USE. Указанный адрес IP уже привязан к другому RAW PCB..

  **Форма вызова [`raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22438):**

  ```lm2
  net\lwip\raw_bind(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_disconnect()

  </details>

  **Реализация C:** [raw.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-221)

  Источник: [raw.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-205) · [raw.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:22429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_333f6362f10f1892).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22445)

  **Результат:** error code lwIP

  **Форма вызова [`raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22445):**

  ```lm2
  net\lwip\raw_connect(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_disconnect() и raw_sendto().

  </details>

  **Реализация C:** [raw.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-278)

  Источник: [raw.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-263) · [raw.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:22429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c68516c9b2f83226).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24574)

  **Форма вызова [`raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24574):**

  ```lm2
  net\lwip\raw_disconnect(input_pcb)
  ```

  **Реализация C:** [raw.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-304)

  Источник: [raw.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-297) · [raw.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:24570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24570)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_36434f0a4e13a5ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L25483)

  Следующие function представляют собой интерфейс прикладного уровня для кода RAW.

  **Форма вызова [`raw_new`](../../docs/core_catalog/bindings/net.lm2#L25483):**

  ```lm2
  net\lwip\raw_new(input_proto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_remove()

  </details>

  **Реализация C:** [raw.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-596)

  Источник: [raw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-584) · [raw.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-102) · [Адаптер LMX: net.lm2:25477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25477)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_201e99688949d848).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24580)

  **Форма вызова [`raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24580):**

  ```lm2
  net\lwip\raw_remove(input_pcb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_new()

  </details>

  **Реализация C:** [raw.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-562)

  Источник: [raw.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-552) · [raw.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:24570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24570)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_03ae4eee847a96b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L25445)

  Открывает последовательное устройство для связи.

  **Результат:** handle последовательного устройства в случае успеха, NULL в противном случае

  **Форма вызова [`sio_open`](../../docs/core_catalog/bindings/net.lm2#L25445):**

  ```lm2
  net\lwip\sio_open(input_devnum)
  ```

  <a id="worked-capi_66b15e08bfe085c8"></a>
  **Пример на LMX · `sio_open`**

  Соберём входные данные для `sio_open` в одном описании метода.

  ```lm2
  ReadSioOpen:
      net\lwip\u8_t: devnum
      return: net\lwip\sio_fd_t
      run:
          return: net\lwip\sio_open(devnum)
  ```

  При вызове `run` получим значение типа `sio_fd_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [netif/sio.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-327) · [win32/sio.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-145)

  Источник: [sio.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-55) · [Адаптер LMX: net.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25438) · [sio.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_66b15e08bfe085c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

### Параметры соединения

Параметры задают время ожидания, размеры буферов и режим обслуживания соединения.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn` | Существующее соединение для запроса или изменения состояния. |
| `opt`, `option`, `on`, `value`, `level`, `optname`, `optval`, `optlen`, `cmd`, `argp`, `val`, `varargs` | Set читает значение выбранной option; get записывает его. Optlen у getsockopt задаёт ёмкость и получает длину в байтах. Cmd определяет смысл argp/val/дополнительных аргументов ioctl/fcntl. |
| `atmark`, `protocol`, `type`, `t`, `seconds`, `timeout` | Atmark/protocol/type — выходные свойства APR. Timeout t измеряется в микросекундах, Dyad seconds — в секундах. ENet и lwip_poll используют миллисекунды; lwip_select получает timeval. |
| `fds`, `nfds`, `maxfdp1`, `maxSocket`, `readset`, `writeset`, `exceptset`, `readSet`, `writeSet`, `condition` | Poll обрабатывает nfds элементов fds. Select получает наборы дескрипторов и возвращает готовые; maxfdp1 на единицу больше максимального lwIP-дескриптора. ENet wait получает и обновляет маску condition. |
| `callback`, `udata`, `func`, `data`, `key`, `cleanup`, `event` | Dyad регистрирует callback(event, udata) и обработчик panic func. APR data_set сохраняет data под key с cleanup; data_get возвращает сохранённый указатель через data. |
| `address`, `buffers`, `bufferCount`, `name`, `namelen` | ENet receive заполняет bufferCount участков buffers и адрес отправителя address. Getpeername/getsockname записывает name; namelen передаёт ёмкость и возвращает размер адреса. |

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L577)

  Запросить указанный socket, если он находится на отметке данных OOB/Urgent.

  **Форма вызова [`apr_socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L577):**

  ```lm2
  net\apr\socket_atmark(input_sock input_atmark)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-118) · [unix/sockopt.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-373) · [win32/sockopt.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-276)

  Источник: [apr_network_io.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-742) · [Адаптер LMX: net.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-569) · [apr_network_io.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-748) · [Адаптер LMX: net.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_eeff56ba0531e5a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L685)

  Вернуть данные, связанные с текущим socket

  **Форма вызова [`apr_socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L685):**

  ```lm2
  net\apr\socket_data_get(input_data input_key input_sock)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-217) · [unix/sockets.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-472) · [win32/sockets.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-449)

  Источник: [apr_network_io.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-675) · [apr_network_io.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-535) · [Адаптер LMX: net.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8cd4ab9f246e0d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L391)

  Установите данные, связанные с текущим socket.

  **Форма вызова [`apr_socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L391):**

  ```lm2
  net\apr\socket_data_set(input_sock input_data input_key input_cleanup)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-237) · [unix/sockets.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-489) · [win32/sockets.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-467)

  Источник: [apr_network_io.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-379) · [apr_network_io.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-545) · [Адаптер LMX: net.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fddebd00063e1216).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L328)

  Запрос параметров socket для указанного socket

  **Форма вызова [`apr_socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L328):**

  ```lm2
  net\apr\socket_opt_get(input_sock input_opt input_on)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-107) · [unix/sockopt.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-362) · [win32/sockopt.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-256)

  Источник: [apr_network_io.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-712) · [Адаптер LMX: net.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-313) · [apr_network_io.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_402b34f7a18965fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L308)

  Настройка параметров socket для указанного socket

  **Форма вызова [`apr_socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L308):**

  ```lm2
  net\apr\socket_opt_set(input_sock input_opt input_on)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-40) · [unix/sockopt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-113) · [win32/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-99)

  Источник: [apr_network_io.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-672) · [Адаптер LMX: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-292) · [apr_network_io.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-695) · [Адаптер LMX: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1eaae524a8b2b8ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L606)

  Верните протокол socket.

  **Форма вызова [`apr_socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L606):**

  ```lm2
  net\apr\socket_protocol_get(input_sock input_protocol)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-76) · [unix/sockets.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-110) · [win32/sockets.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-86)

  Источник: [apr_network_io.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-855) · [Адаптер LMX: net.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-598) · [apr_network_io.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e244bd1ee2991a06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L429)

  timeout запроса socket для указанного socket

  **Форма вызова [`apr_socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L429):**

  ```lm2
  net\apr\socket_timeout_get(input_sock input_t)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-99) · [unix/sockopt.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-355) · [win32/sockopt.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-249)

  Источник: [apr_network_io.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-734) · [Адаптер LMX: net.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-421) · [apr_network_io.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-739) · [Адаптер LMX: net.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_054734347793cbed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L343)

  Настройка timeout socket для указанного socket

  **Форма вызова [`apr_socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L343):**

  ```lm2
  net\apr\socket_timeout_set(input_sock input_t)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-32) · [unix/sockopt.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-75) · [win32/sockopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-53)

  Источник: [apr_network_io.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-333) · [apr_network_io.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-709) · [Адаптер LMX: net.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d2af1d4035e3ba20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L618)

  Возвращает type socket.

  **Форма вызова [`apr_socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L618):**

  ```lm2
  net\apr\socket_type_get(input_sock input_type)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-211) · [unix/sockets.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-466) · [win32/sockets.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-443)

  Источник: [apr_network_io.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-804) · [Адаптер LMX: net.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-610) · [apr_network_io.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-809) · [Адаптер LMX: net.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-610)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_198a73cb1e943d44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8066)

  **Фрагмент исходного примера:**

  ```c
  static void onData(dyad_Event *e) {
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }

  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8066):**

  ```lm2
  net\dyad\dyad_addListener(input_stream input_event input_callback input_udata)
  ```

  **Реализация C:** [dyad.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-884)

  Источник: [dyad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055) · [echoserv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_68440d9d1f7e342e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:83 (dyad: dyad_addListener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8055)

- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7923)

  **Форма вызова [`dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7923):**

  ```lm2
  net\dyad\dyad_atPanic(input_func)
  ```

  **Реализация C:** [dyad.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-859)

  Источник: [dyad.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:7918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7918)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ca09e4186464a2bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:76 (dyad: dyad_atPanic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:7918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7918)

- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8189)

  **Фрагмент исходного примера:**

  ```c

      } else {
        dyad_writef(e->stream, "bad request '%s'", path);
      }
      /* Close stream when all data has been sent */
      dyad_end(e->stream);
    }
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
  }

  ```

  Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

  **Форма вызова [`dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8189):**

  ```lm2
  net\dyad\dyad_end(input_stream)
  ```

  **Реализация C:** [dyad.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-941)

  Источник: [dyad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178) · [httpserv.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5162133b7573cf20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:88 (dyad: dyad_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8178)

- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8156)

  **Форма вызова [`dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8156):**

  ```lm2
  net\dyad\dyad_getBytesReceived(input_stream)
  ```

  **Реализация C:** [dyad.c:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1149)

  Источник: [dyad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_080bdce2df9904b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:99 (dyad: dyad_getBytesReceived)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8162)

  **Форма вызова [`dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8162):**

  ```lm2
  net\dyad\dyad_getBytesSent(input_stream)
  ```

  **Реализация C:** [dyad.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1144)

  Источник: [dyad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5d416440fd4f8901).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:98 (dyad: dyad_getBytesSent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8168)

  **Фрагмент исходного примера:**

  ```c
  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
  }

  static void onListen(dyad_Event *e) {
    printf("server listening: http://localhost:%d\n", dyad_getPort(e->stream));
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }


  ```

  Для сервера нужен свободный порт TCP 8000. Примеры путей запроса — `/`, `/date`, `/count` и `/ip`. Лицензия примера — MIT.

  **Форма вызова [`dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8168):**

  ```lm2
  net\dyad\dyad_getPort(input_stream)
  ```

  **Реализация C:** [dyad.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1139)

  Источник: [dyad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150) · [httpserv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f486148b4b283820).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:97 (dyad: dyad_getPort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8146)

  **Форма вызова [`dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8146):**

  ```lm2
  net\dyad\dyad_getSocket(input_stream)
  ```

  **Реализация C:** [dyad.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1154)

  Источник: [dyad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8140)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_bc0802f1d25621ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:100 (dyad: dyad_getSocket)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8140)

- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8174)

  **Форма вызова [`dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8174):**

  ```lm2
  net\dyad\dyad_getState(input_stream)
  ```

  **Реализация C:** [dyad.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1129)

  Источник: [dyad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_eb501fb38ddf8645).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:95 (dyad: dyad_getState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8150)

- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8100)

  **Фрагмент исходного примера:**

  ```c
    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8100):**

  ```lm2
  net\dyad\dyad_getStreamCount()
  ```

  **Реализация C:** [dyad.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-844)

  Источник: [dyad.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:8095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8095) · [echoserv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_c4c65c183a0edbeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:73 (dyad: dyad_getStreamCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:8095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8095)

- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8092)

  **Форма вызова [`dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8092):**

  ```lm2
  net\dyad\dyad_getTime()
  ```

  <a id="worked-capi_afb91618be6565a4"></a>
  **Пример на LMX · `dyad_getTime`**

  Измерим отклонение результата `dyad_getTime` от опорного значения `reference`.

  ```lm2
  double: observed := net\dyad\dyad_getTime()
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [dyad.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-831)

  Источник: [dyad.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8087)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_afb91618be6565a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:72 (dyad: dyad_getTime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8087)

- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8084)

  **Форма вызова [`dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8084):**

  ```lm2
  net\dyad\dyad_getVersion()
  ```

  **Реализация C:** [dyad.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-826)

  Источник: [dyad.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8079)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_881aefd1e87296ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:71 (dyad: dyad_getVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8079)

- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8115)

  **Фрагмент исходного примера:**

  ```c
    printf("server error: %s\n", e->msg);
  }

  int main(void) {
    dyad_Stream *s;
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8115):**

  ```lm2
  net\dyad\dyad_init()
  ```

  **Реализация C:** [dyad.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-798)

  Источник: [dyad.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-68) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111) · [echoserv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f3883e3d797134ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:68 (dyad: dyad_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-68) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

  <a id="scenario-more_systems_dyad_listener_lifetime"></a>
  **Снять обработчик до уничтожения потока Dyad**

  Создадим два ещё не подключённых потока и назначим обработчик уничтожения каждому. У второго потока снимем обработчик до прохода цикла событий.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_dyad.lm2"

  MoreSystemsDyadListenerLifetime:
      return: int
      run:
          int: destroyed := 0
          net\dyad\dyad_init()
          net\dyad\dyad_setUpdateTimeout(0)
          @net\dyad\dyad_Stream: first := net\dyad\dyad_newStream()
          @net\dyad\dyad_Stream: second := net\dyad\dyad_newStream()
          Standard\assert(first != 0 && second != 0 && net\dyad\dyad_getStreamCount() = 2)
          net\dyad\dyad_addListener(first DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_addListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_removeListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_update()
          Standard\assert(net\dyad\dyad_getStreamCount() = 0 && destroyed = 1)
          net\dyad\dyad_shutdown()
          Standard\puts("Dyad: 2 streams released, 1 listener called")
          return: 0
  ```

  Цикл удаляет оба закрытых потока, но счётчик вызывается только один раз. Регистрация обработчика и время жизни потока учитываются независимо.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.lm3&lang=ru&ref=main#line-1)

- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8038)

  **Форма вызова [`dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8038):**

  ```lm2
  net\dyad\dyad_setNoDelay(input_stream input_opt)
  ```

  **Реализация C:** [dyad.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1123)

  Источник: [dyad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:8031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8031)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_38999bb868130675).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:94 (dyad: dyad_setNoDelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:8031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8031)

- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7888)

  **Форма вызова [`dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7888):**

  ```lm2
  net\dyad\dyad_setTickInterval(input_seconds)
  ```

  **Реализация C:** [dyad.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-849)

  Источник: [dyad.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_fc57773ffeb3deb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:74 (dyad: dyad_setTickInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8015)

  **Форма вызова [`dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8015):**

  ```lm2
  net\dyad\dyad_setTimeout(input_stream input_seconds)
  ```

  **Реализация C:** [dyad.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1118)

  Источник: [dyad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8008)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_982ae3c518460d9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:93 (dyad: dyad_setTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8008)

- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7893)

  **Форма вызова [`dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7893):**

  ```lm2
  net\dyad\dyad_setUpdateTimeout(input_seconds)
  ```

  **Реализация C:** [dyad.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-854)

  Источник: [dyad.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5b61c4462fba5bdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:75 (dyad: dyad_setUpdateTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7884)

- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8125)

  **Фрагмент исходного примера:**

  ```c
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8125):**

  ```lm2
  net\dyad\dyad_update()
  ```

  **Реализация C:** [dyad.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-677)

  Источник: [dyad.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111) · [echoserv.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3b09078e8b02fff1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:69 (dyad: dyad_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8111)

- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8467)

  **Форма вызова [`enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8467):**

  ```lm2
  net\enet\enet_socket_destroy(input_arg1)
  ```

  **Реализация C — варианты исходников:** [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433) · [win32.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-316)

  Источник: [enet.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:8463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8463) · [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_459544fb1e50a070).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:511 (enet: enet_socket_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:8463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8463)

- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8581)

  **Форма вызова [`enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8581):**

  ```lm2
  net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362) · [win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-246)

  Источник: [enet.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:8572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8572) · [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8ad77c281a13f935).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:509 (enet: enet_socket_get_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:8572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8572)

- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8645)

  **Форма вызова [`enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8645):**

  ```lm2
  net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480) · [win32.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-360)

  Источник: [enet.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:8633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8633) · [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_bddda9c53cbe1a94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:506 (enet: enet_socket_receive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:8633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8633)

- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8567)

  **Форма вызова [`enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8567):**

  ```lm2
  net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300) · [win32.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-195)

  Источник: [enet.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:8558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8558) · [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_0843378ecce8241f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:508 (enet: enet_socket_set_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:8558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8558)

- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8710)

  **Форма вызова [`enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8710):**

  ```lm2
  net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536) · [win32.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-416)

  Источник: [enet.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8701) · [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_97a47f0b07fdfda4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:507 (enet: enet_socket_wait)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8701)

- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8661)

  **Форма вызова [`enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8661):**

  ```lm2
  net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525) · [win32.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-405)

  Источник: [enet.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8650) · [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9b0259f2a5e010de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:512 (enet: enet_socketset_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8650)

- [`net\fcntl`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e)

  Это помогает анализаторам кода/завершению кода, поскольку у него отсутствуют function COMPAT, как определено

  **Форма вызова `fcntl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [sockets.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-552) · [Описание LMX: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555) · [sockets.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-588) · [Описание LMX: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8008d92d81012e1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L19049)

  **Форма вызова [`lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L19049):**

  ```lm2
  net\lwip\lwip_fcntl(input_s input_cmd input_val)
  ```

  Источник: [sockets.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-626) · [Адаптер LMX: net.lm2:19040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19040)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dff443e26cbe27f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19773)

  **Форма вызова [`lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19773):**

  ```lm2
  net\lwip\lwip_getpeername(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:19764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19764)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2955d42c79e1f5fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19780)

  **Форма вызова [`lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19780):**

  ```lm2
  net\lwip\lwip_getsockname(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:19764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19764)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ab31ae92650b714).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19585)

  **Форма вызова [`lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19585):**

  ```lm2
  net\lwip\lwip_getsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Источник: [sockets.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:19572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19572)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5b0e353bbd618ef9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19599)

  **Форма вызова [`lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19599):**

  ```lm2
  net\lwip\lwip_ioctl(input_s input_cmd input_argp)
  ```

  Источник: [sockets.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-625) · [Адаптер LMX: net.lm2:19590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19590)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bd13573fb483e6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22411)

  **Форма вызова [`lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22411):**

  ```lm2
  net\lwip\lwip_poll(input_fds input_nfds input_timeout)
  ```

  Источник: [sockets.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:22402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78cb9f398c26a8e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19730)

  **Форма вызова [`lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19730):**

  ```lm2
  net\lwip\lwip_select(input_maxfdp1 input_readset input_writeset input_exceptset input_timeout)
  ```

  Источник: [sockets.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-619) · [Адаптер LMX: net.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19717)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a5a65fc1c4b021d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19567)

  **Форма вызова [`lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19567):**

  ```lm2
  net\lwip\lwip_setsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Источник: [sockets.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:19554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19554)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ae3b5af86fc8cb70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L24230)

  **Форма вызова [`netconn_err`](../../docs/core_catalog/bindings/net.lm2#L24230):**

  ```lm2
  net\lwip\netconn_err(input_conn)
  ```

  Источник: [api.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_014e3fec705d434c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_5d416440fd4f8901"></a>
#### Пример на LMX · `dyad_getBytesSent`

Сразу после `dyad_newStream` прочитаем счётчик переданных байтов, ещё до соединения и записи.

```lm2
NewStreamBytes:
    @net\dyad\dyad_Stream: stream
    return: int
    run:
        return: net\dyad\dyad_getBytesSent(stream)
```

Результат равен 0. Это начальное значение удобно сохранить для расчёта объёма последующей передачи.

[`dyad_getBytesSent`](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5d416440fd4f8901) · [Исходные данные](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L61)

**Практические примеры**

- [Снять обработчик до уничтожения потока Dyad](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#scenario-more_systems_dyad_listener_lifetime)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn`, `pcb`, `fd` | Сокет, stream, PCB или последовательный интерфейс, через который передают данные. |
| `buf`, `mem`, `data`, `dataptr`, `size`, `len`, `p`, `c` | Send/write читает байты, recv/read записывает их; size/len — число байтов. У APR send/recv len передаёт запрошенную длину и возвращает фактическую; результат функции — status. Raw p и netconn buf — пакетные объекты; sio_send передаёт один байт c. |
| `vec`, `nvec`, `iov`, `iovcnt`, `vectors`, `vectorcnt`, `buffers`, `bufferCount`, `message` | Vectored I/O получает массив участков и число элементов. Readv заполняет участки, writev/sendv читает их; APR sendv возвращает общий объём в len. Message хранит адрес и участки sendmsg/recvmsg. |
| `from`, `fromlen`, `to`, `tolen`, `addr`, `address`, `port`, `netif`, `where`, `ipaddr`, `dst_ip`, `src_ip` | Sendto читает адрес назначения; recvfrom заполняет from и его длину fromlen. Netif/src_ip явно выбирает интерфейс/адрес отправителя raw-пакета. |
| `file`, `hdtr`, `offset`, `new_buf`, `bytes_written` | Sendfile читает файл с байтового offset, добавляя hdtr, и сообщает переданный объём через len. Netconn recv возвращает netbuf через new_buf; partial write возвращает bytes_written. |
| `flags`, `apiflags`, `fmt`, `args`, `varargs`, `atreadeof` | Flags/apiflags задаёт режим передачи; fmt и аргументы задают форматируемый текст. Atreadeof получает признак конца приёма APR. |
| `recv`, `recv_arg`, `name`, `thread`, `arg`, `stacksize`, `prio` | Raw recv регистрирует callback с recv_arg. Sys_thread_new создаёт thread(arg) с именем name, размером стека stacksize и приоритетом prio. |

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L594)

  Определите, была ли часть приема socket закрыта узлом (таким образом, что последующий вызов apr_socket_read вернет APR_EOF), если buffer приема socket пуст. Эта function не блокирует ожидание ввода-вывода.

  **Результат:** ошибка возвращается, если не удалось определить статус, и в этом случае *atreadeof не изменяется.

  **Форма вызова [`apr_socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L594):**

  ```lm2
  net\apr\socket_atreadeof(input_sock input_atreadeof)
  ```

  **Реализация C:** [socket_util.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsocket_util.c&lang=ru#line-20)

  Источник: [apr_network_io.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-388) · [Адаптер LMX: net.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-581) · [apr_network_io.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-400) · [Адаптер LMX: net.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8690cde3668e6083).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L532)

  Чтение данных из сети.

  **Форма вызова [`apr_socket_recv`](../../docs/core_catalog/bindings/net.lm2#L532):**

  ```lm2
  net\apr\socket_recv(input_sock input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующее чтение.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
  Фактически полученное количество byte хранится в argument 3.

  Возможно получение обоих byte и возврат APR_EOF или другой ошибки.

  APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-94) · [os2/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-68) · [unix/sendrecv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-70) · [win32/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-68)

  Источник: [apr_network_io.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-650) · [Адаптер LMX: net.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-522) · [apr_network_io.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-669) · [Адаптер LMX: net.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d350334eedb35b07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247)

  Чтение данных из socket. В случае успеха адрес узла, от которого были отправлены данные, копируется в parameter `from`, а parameter len обновляется, чтобы указать количество byte, записанных в buf.

  **Форма вызова [`apr_socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247):**

  ```lm2
  net\apr\socket_recvfrom(input_from input_sock input_flags input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [beos/sendrecv.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-170) · [sendrecv_udp.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=ru#line-66) · [unix/sendrecv.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-146) · [win32/sendrecv.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-171)

  Источник: [apr_network_io.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-603) · [Адаптер LMX: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-232) · [apr_network_io.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b4a1b33dbe04722b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L374)

  Отправка данных по сети.

  **Форма вызова [`apr_socket_send`](../../docs/core_catalog/bindings/net.lm2#L374):**

  ```lm2
  net\apr\socket_send(input_sock input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.

  Возможна как отправка byte, так и возврат ошибки.

  APR_EINTR никогда не возвращается.

  osreldate.h необходим только во FreeBSD для обнаружения файла отправки.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-60) · [os2/sendrecv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-24) · [unix/sendrecv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-30) · [win32/sendrecv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-39)

  Источник: [sendrecv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-25) · [apr_network_io.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-549) · [Адаптер LMX: net.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6e0327c06e5dfa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L416)

  Отправка файла из открытого file descriptor в socket вместе с необязательными заголовками и трейлерами. Эта function по умолчанию действует как блокирующая запись. Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK. Количество фактически отправленных byte хранится в parameter len. parameter offset передается по ссылке без причины; его значение никогда не будет изменено function apr_socket_sendfile().

  **Форма вызова [`apr_socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L416):**

  ```lm2
  net\apr\socket_sendfile(input_sock input_file input_hdtr input_offset input_len input_flags)
  ```

  <details>
  <summary>Реализация C — варианты исходников (7)</summary>

  - [unix/sendrecv.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-257)
  - [unix/sendrecv.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-413)
  - [unix/sendrecv.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-531)
  - [unix/sendrecv.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-667)
  - [unix/sendrecv.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-815)
  - [unix/sendrecv.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-977)
  - [win32/sendrecv.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-241)

  </details>

  Источник: [apr_network_io.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-396) · [apr_network_io.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-641) · [Адаптер LMX: net.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6cb21d3b75285246).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L480)

  **Форма вызова [`apr_socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L480):**

  ```lm2
  net\apr\socket_sendto(input_sock input_where input_flags input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [beos/sendrecv.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-135) · [sendrecv_udp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=ru#line-26) · [unix/sendrecv.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-112) · [win32/sendrecv.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-151)

  Источник: [apr_network_io.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-591) · [Адаптер LMX: net.lm2:467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-467) · [apr_network_io.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_56a72a2ba0239006).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L564)

  Отправка нескольких buffer по сети.

  **Форма вызова [`apr_socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L564):**

  ```lm2
  net\apr\socket_sendv(input_sock input_vec input_nvec input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
  Количество фактически отправленных byte хранится в argument 4.

  Возможна как отправка byte, так и возврат ошибки.

  APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-127) · [os2/sendrecv.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-108) · [unix/sendrecv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-194) · [win32/sendrecv.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-97)

  Источник: [apr_network_io.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-552) · [apr_network_io.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfb1277ddd06ef11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7989)

  **Форма вызова [`dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7989):**

  ```lm2
  net\dyad\dyad_vwritef(input_stream input_fmt input_args)
  ```

  **Реализация C:** [dyad.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1048)

  Источник: [dyad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:7980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7980)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8532646cddeca41c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:91 (dyad: dyad_vwritef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:7980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7980)

- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8003)

  **Фрагмент исходного примера:**

  ```c
  #include "dyad.h"

  /* An echo server: Echos any data received by a client back to the client */

  static void onData(dyad_Event *e) {
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Форма вызова [`dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8003):**

  ```lm2
  net\dyad\dyad_write(input_stream input_data input_size)
  ```

  **Реализация C:** [dyad.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1039)

  Источник: [dyad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7994) · [echoserv.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-9)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f98987410de1e9b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:90 (dyad: dyad_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7994)

- [`net\dyad_writef`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52)

  **Форма вызова `dyad_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }

  int main(void) {
  ```

  Сервер занимает порт TCP 8000, пока вы его не остановите. Лицензия примера — MIT.

  **Реализация C:** [dyad.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1110)

  Источник: [dyad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-92) · [Описание LMX: systems_dyad.lmx:71](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=ru#line-71) · [echoserv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_0e33c3e6a20bce52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: dyad.h:92 (dyad: dyad_writef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-92) · [Описание LMX: systems_dyad.lmx:71](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=ru#line-71)

- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8696)

  **Форма вызова [`enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8696):**

  ```lm2
  net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440) · [win32.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-323)

  Источник: [enet.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:8684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8684) · [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_165657401fb916e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:505 (enet: enet_socket_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:8684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8684)

- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19614)

  **Форма вызова [`lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19614):**

  ```lm2
  net\lwip\lwip_read(input_s input_mem input_len)
  ```

  Источник: [sockets.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:19604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19604)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3fce336ac426bf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19668)

  **Форма вызова [`lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19668):**

  ```lm2
  net\lwip\lwip_readv(input_s input_iov input_iovcnt)
  ```

  Источник: [sockets.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:19659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19659)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed9b23111ed86056).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19632)

  **Форма вызова [`lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19632):**

  ```lm2
  net\lwip\lwip_recv(input_s input_mem input_len input_flags)
  ```

  Источник: [sockets.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:19619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19619)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_de7570fa72eff904).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19654)

  **Форма вызова [`lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19654):**

  ```lm2
  net\lwip\lwip_recvfrom(input_s input_mem input_len input_flags input_from input_fromlen)
  ```

  Источник: [sockets.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-608) · [Адаптер LMX: net.lm2:19637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19637)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_60f403675a93888a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19746)

  **Форма вызова [`lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19746):**

  ```lm2
  net\lwip\lwip_recvmsg(input_s input_message input_flags)
  ```

  Источник: [sockets.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-610) · [Адаптер LMX: net.lm2:19735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19735)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cd5858bfadb63fd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19528)

  **Форма вызова [`lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19528):**

  ```lm2
  net\lwip\lwip_send(input_s input_dataptr input_size input_flags)
  ```

  Источник: [sockets.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-611) · [Адаптер LMX: net.lm2:19516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19516)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_504f36a5299bb072).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19691)

  **Форма вызова [`lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19691):**

  ```lm2
  net\lwip\lwip_sendmsg(input_s input_message input_flags)
  ```

  Источник: [sockets.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-612) · [Адаптер LMX: net.lm2:19680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19680)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f502b3f3d3b12b87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19549)

  **Форма вызова [`lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19549):**

  ```lm2
  net\lwip\lwip_sendto(input_s input_dataptr input_size input_flags input_to input_tolen)
  ```

  Источник: [sockets.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-613) · [Адаптер LMX: net.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19533)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_06429e1c8fe0a337).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23672)

  LWIP_NETCONN_SEM_PER_THREAD==1: уничтожить локальный semaphore thread

  **Форма вызова [`lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23672):**

  ```lm2
  net\lwip\lwip_socket_thread_cleanup()
  ```

  Источник: [sockets.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-549) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8ef6492aa7989f4b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23678)

  LWIP_NETCONN_SEM_PER_THREAD==1: Инициализация локального semaphore thread

  **Форма вызова [`lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23678):**

  ```lm2
  net\lwip\lwip_socket_thread_init()
  ```

  Источник: [sockets.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_22a2ca29edd13188).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19511)

  **Форма вызова [`lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19511):**

  ```lm2
  net\lwip\lwip_write(input_s input_dataptr input_size)
  ```

  Источник: [sockets.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19502)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe2da290ed32a205).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19675)

  **Форма вызова [`lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19675):**

  ```lm2
  net\lwip\lwip_writev(input_s input_iov input_iovcnt)
  ```

  Источник: [sockets.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-617) · [Адаптер LMX: net.lm2:19659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19659)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_631f8ea62e29d528).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20736)

  **Форма вызова [`netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20736):**

  ```lm2
  net\lwip\netconn_recv(input_conn input_new_buf)
  ```

  Источник: [api.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:20729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20729)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d8c71afae4c71ef4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20808)

  **Форма вызова [`netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20808):**

  ```lm2
  net\lwip\netconn_send(input_conn input_buf)
  ```

  Источник: [api.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:20801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20801)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_270de1054b4c21a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20824)

  **Форма вызова [`netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20824):**

  ```lm2
  net\lwip\netconn_sendto(input_conn input_buf input_addr input_port)
  ```

  Источник: [api.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-340) · [Адаптер LMX: net.lm2:20813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20813)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7ebeb83699684f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23712)

  **Форма вызова [`netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23712):**

  ```lm2
  net\lwip\netconn_thread_cleanup()
  ```

  Источник: [api.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-422) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_17a2a5153f434b06).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23717)

  **Форма вызова [`netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23717):**

  ```lm2
  net\lwip\netconn_thread_init()
  ```

  Источник: [api.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-421) · [Адаптер LMX: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_153192d86c52bb8e).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20654)

  **Форма вызова [`netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20654):**

  ```lm2
  net\lwip\netconn_write_partly(input_conn input_dataptr input_size input_apiflags input_bytes_written)
  ```

  Источник: [api.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-343) · [Адаптер LMX: net.lm2:20640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20640)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d1460d09a8475405).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20843)

  **Форма вызова [`netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20843):**

  ```lm2
  net\lwip\netconn_write_vectors_partly(input_conn input_vectors input_vectorcnt input_apiflags input_bytes_written)
  ```

  Источник: [api.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:20829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20829)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7677eb51815eb520).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22424)

  **Форма вызова [`raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22424):**

  ```lm2
  net\lwip\raw_recv(input_pcb input_recv input_recv_arg)
  ```

  **Реализация C:** [raw.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-334)

  Источник: [raw.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:22416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22416)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_da251f753a81227c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L22468)

  **Форма вызова [`raw_send`](../../docs/core_catalog/bindings/net.lm2#L22468):**

  ```lm2
  net\lwip\raw_send(input_pcb input_p)
  ```

  **Реализация C:** [raw.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-547)

  Источник: [raw.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-538) · [raw.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:22461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22461)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e1d946b9a6b3e176).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22482)

  **Форма вызова [`raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22482):**

  ```lm2
  net\lwip\raw_sendto(input_pcb input_p input_ipaddr)
  ```

  **Реализация C:** [raw.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-354)

  Источник: [raw.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-342) · [raw.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:22473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22473)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3f93291dbc7b1762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22500)

  **Форма вызова [`raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22500):**

  ```lm2
  net\lwip\raw_sendto_if_src(input_pcb input_p input_dst_ip input_netif input_src_ip)
  ```

  **Реализация C:** [raw.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-421)

  Источник: [raw.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-407) · [raw.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:22487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22487)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f60ea99136ff246).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L23122)

  Чтение с последовательного устройства.

  **Результат:** количество фактически полученных byte — может быть 0, если прервано sio_read_abort

  **Форма вызова [`sio_read`](../../docs/core_catalog/bindings/net.lm2#L23122):**

  ```lm2
  net\lwip\sio_read(input_fd input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока не будут получены данные. Блокировку можно отменить вызовом sio_read_abort().

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-314) · [win32/sio.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-239)

  Источник: [sio.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111) · [sio.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2c783adea4619989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24840)

  Прерывает блокирующий вызов sio_read().

  **Форма вызова [`sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24840):**

  ```lm2
  net\lwip\sio_read_abort(input_fd)
  ```

  **Реализация C — варианты исходников:** [netif/sio.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-320) · [win32/sio.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-298)

  Источник: [sio.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:24835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24835) · [sio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:24835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24835)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2f33fe80f0a9b8be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24831)

  Получает один символ от последовательного устройства.

  **Форма вызова [`sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24831):**

  ```lm2
  net\lwip\sio_recv(input_fd)
  ```

  <a id="worked-capi_979622454bff387d"></a>
  **Пример на LMX · `sio_recv`**

  Соберём входные данные для `sio_recv` в одном описании метода.

  ```lm2
  ReadSioRecv:
      net\lwip\sio_fd_t: fd
      return: net\lwip\u8_t
      run:
          return: net\lwip\sio_recv(fd)
  ```

  При вызове `run` получим значение типа `u8_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет блокироваться до тех пор, пока не будет получен символ.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-265) · [win32/sio.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-218)

  Источник: [sio.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24825) · [sio.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:24825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24825)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_979622454bff387d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L23363)

  Отправляет один символ на последовательное устройство.

  **Форма вызова [`sio_send`](../../docs/core_catalog/bindings/net.lm2#L23363):**

  ```lm2
  net\lwip\sio_send(input_c input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока персонаж не будет отправлен.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-232) · [win32/sio.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-203)

  Источник: [sio.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23356) · [sio.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23356)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eaff8901b85a15f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L23132)

  Пытается прочитать с последовательного устройства. То же, что sio_read, но возвращает немедленно, если данные недоступны, и никогда не блокируется.

  **Результат:** количество фактически полученных byte

  **Форма вызова [`sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L23132):**

  ```lm2
  net\lwip\sio_tryread(input_fd input_data input_len)
  ```

  **Реализация C:** [sio.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-259)

  Источник: [sio.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111) · [sio.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc5fbddaf2b36286).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L23106)

  Записывает на последовательное устройство.

  **Результат:** количество фактически отправленных byte

  **Форма вызова [`sio_write`](../../docs/core_catalog/bindings/net.lm2#L23106):**

  ```lm2
  net\lwip\sio_write(input_fd input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока не будут отправлены все данные.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-308) · [win32/sio.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-281)

  Источник: [sio.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:23095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23095) · [sio.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:23095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23095)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78a1036adf8bb843).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L19226)

  **Форма вызова [`sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L19226):**

  ```lm2
  net\lwip\sys_thread_new(input_name input_thread input_arg input_stacksize input_prio)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-462) · [port/sys_arch.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-191) · [win32/sys_arch.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-448)

  Источник: [sys.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-405) · [Адаптер LMX: net.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19213) · [sys.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-420) · [Адаптер LMX: net.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19213)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6fd6419047b6e631).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
