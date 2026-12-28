# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3640) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7832) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_enet.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8191) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net.socket_accept`](../../docs/core_catalog/bindings/net.lm2#L785)

  Принять новый запрос на подключение

  **Форма вызова [`apr_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L785):**

  ```lm2
  net.apr\socket_accept(input_new_sock input_sock input_connection_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-162) · [unix/sockets.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-247) · [win32/sockets.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-253)

  Источник: [apr_network_io.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-364) · [LMX adapter: net.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-774) · [apr_network_io.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-375) · [LMX adapter: net.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_89aaa2a776f6b29d).

  <a id="reading-method-capi_89aaa2a776f6b29d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L541)

  Установите фильтр приема уровня OS. имя и аргументы должны были быть объявлены как const char *, как в APR 2.0.

  **Форма вызова [`apr_socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L541):**

  ```lm2
  net.apr\socket_accept_filter(input_sock input_name input_args)
  ```

  **Реализация C:** [sockopt.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-410)

  Источник: [apr_network_io.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-842) · [LMX adapter: net.lm2:532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-532) · [apr_network_io.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-851) · [LMX adapter: net.lm2:532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c836d88c621b287).

  <a id="reading-method-capi_5c836d88c621b287"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_bind`](../../docs/core_catalog/bindings/net.lm2#L454)

  Привяжите socket к связанному с ним порту. Возможно, именно здесь мы узнаем, есть ли какой-либо другой процесс, использующий выбранный порт.

  **Форма вызова [`apr_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L454):**

  ```lm2
  net.apr\socket_bind(input_sock input_sa)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-136) · [unix/sockets.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-216) · [win32/sockets.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-213)

  Источник: [apr_network_io.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-344) · [LMX adapter: net.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-445) · [apr_network_io.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-351) · [LMX adapter: net.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edbb6a3b227375ae).

  <a id="reading-method-capi_edbb6a3b227375ae"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_close`](../../docs/core_catalog/bindings/net.lm2#L847)

  Закройте socket.

  **Форма вызова [`apr_socket_close`](../../docs/core_catalog/bindings/net.lm2#L847):**

  ```lm2
  net.apr\socket_close(input_thesocket)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-130) · [unix/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-211) · [win32/sockets.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-207)

  Источник: [apr_network_io.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-338) · [LMX adapter: net.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-841) · [apr_network_io.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-342) · [LMX adapter: net.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05d69f9e4ef6480b).

  <a id="reading-method-capi_05d69f9e4ef6480b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_connect`](../../docs/core_catalog/bindings/net.lm2#L461)

  Выполните запрос на подключение к socket на том же или другом компьютере.

  **Форма вызова [`apr_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L461):**

  ```lm2
  net.apr\socket_connect(input_sock input_sa)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-194) · [unix/sockets.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-388) · [win32/sockets.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-376)

  Источник: [apr_network_io.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-379) · [LMX adapter: net.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-445) · [apr_network_io.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-385) · [LMX adapter: net.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_92aeb9216719bc30).

  <a id="reading-method-capi_92aeb9216719bc30"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_create`](../../docs/core_catalog/bindings/net.lm2#L769)

  Создайте socket.

  **Форма вызова [`apr_socket_create`](../../docs/core_catalog/bindings/net.lm2#L769):**

  ```lm2
  net.apr\socket_create(input_new_sock input_family input_type input_protocol input_cont)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-82) · [unix/sockets.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-116) · [win32/sockets.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-93)

  Источник: [apr_network_io.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-306) · [LMX adapter: net.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-757) · [apr_network_io.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-317) · [LMX adapter: net.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_080db3e2d5a1a304).

  <a id="reading-method-capi_080db3e2d5a1a304"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287)

  Прослушивайте связанный socket на наличие соединений.

  **Форма вызова [`apr_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287):**

  ```lm2
  net.apr\socket_listen(input_sock input_backlog)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-153) · [unix/sockets.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-239) · [win32/sockets.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-230)

  Источник: [apr_network_io.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-354) · [LMX adapter: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-278) · [apr_network_io.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-361) · [LMX adapter: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_daa49d1e37e35939).

  <a id="reading-method-capi_daa49d1e37e35939"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L358)

  Выключение чтения, записи или обеих сторон socket. На самом деле это не закрывает descriptor socket, а просто контролирует, какие вызовы все еще действительны в socket.

  **Форма вызова [`apr_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L358):**

  ```lm2
  net.apr\socket_shutdown(input_thesocket input_how)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_shutdown_how_e

  </details>

  **Реализация C — варианты исходников:** [os2/sockets.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-119) · [unix/sockets.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-205) · [win32/sockets.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-176)

  Источник: [apr_network_io.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-322) · [LMX adapter: net.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-347) · [apr_network_io.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-335) · [LMX adapter: net.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a6d37b218a2e3cce).

  <a id="reading-method-capi_a6d37b218a2e3cce"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4055)

  Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

  **Форма вызова [`cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4055):**

  ```lm2
  net.cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рекомендуется настроить веб-сервис специально для того, чтобы игроки могли аутентифицироваться (входить в систему). После аутентификации веб-сервис может вызвать эту function и передать token подключения клиенту. Затем клиент может прочитать общедоступный раздел token подключения и увидеть `address_list` серверов, к которым он пытается подключиться. Затем клиент отправляет token подключения на один из этих серверов, чтобы начать подтверждение соединения. Если рукопожатие завершится успешно, клиент подключится к серверу.

  token подключения защищен примитивом AEAD (https://en.wikipedia.org/wiki/Authenticated_encryption),, что означает, что token не может быть изменен или подделан до тех пор, пока не произойдет утечка `shared_secret_key`. В случае случайной утечки вашего secret key вы всегда можете создать новый и распространить его на свои веб-сервисы и игровые серверы.

  </details>

  **Реализация в заголовке:** [cute_net.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5570) · [LMX adapter: net.lm2:4020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4020)

  Источник: [cute_net.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-302) · [LMX adapter: net.lm2:4020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4020) · [cute_net.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-318) · [LMX adapter: net.lm2:4020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4020)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_93ec65605d376fc0).

  <a id="reading-method-capi_93ec65605d376fc0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8094)

  **Форма вызова [`dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8094):**

  ```lm2
  net.dyad\dyad_close(input_stream)
  ```

  **Реализация C:** [dyad.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-922)

  Источник: [dyad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-89) · [LMX adapter: net.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8089)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8b31b3ea8acb4da9).

  <a id="reading-method-capi_8b31b3ea8acb4da9"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7870)

  **Форма вызова [`dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7870):**

  ```lm2
  net.dyad\dyad_connect(input_stream input_host input_port)
  ```

  **Реализация C:** [dyad.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1010)

  Источник: [dyad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-82) · [LMX adapter: net.lm2:7860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7860)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_630ddf05ab68f9ec).

  <a id="reading-method-capi_630ddf05ab68f9ec"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L7961)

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

  **Форма вызова [`dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L7961):**

  ```lm2
  net.dyad\dyad_listen(input_stream input_port)
  ```

  **Реализация C:** [dyad.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1005)

  Источник: [dyad.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-79) · [LMX adapter: net.lm2:7953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7953) · [echoserv.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_03653648ed0903e6).

  <a id="reading-method-capi_03653648ed0903e6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7886)

  **Форма вызова [`dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7886):**

  ```lm2
  net.dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
  ```

  **Реализация C:** [dyad.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-951)

  Источник: [dyad.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-80) · [LMX adapter: net.lm2:7875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7875)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_790a2019d66ce168).

  <a id="reading-method-capi_790a2019d66ce168"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8019)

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

  **Форма вызова [`dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8019):**

  ```lm2
  net.dyad\dyad_newStream()
  ```

  **Реализация C:** [dyad.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-870)

  Источник: [dyad.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-78) · [LMX adapter: net.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8014) · [echoserv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_82f44c29c13d60b5).

  <a id="reading-method-capi_82f44c29c13d60b5"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L7938)

  **Форма вызова [`dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L7938):**

  ```lm2
  net.dyad\dyad_removeAllListeners(input_stream input_event)
  ```

  **Реализация C:** [dyad.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-908)

  Источник: [dyad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-87) · [LMX adapter: net.lm2:7931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7931)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_d99ba88aa0fa73fb).

  <a id="reading-method-capi_d99ba88aa0fa73fb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L7986)

  **Форма вызова [`dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L7986):**

  ```lm2
  net.dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
  ```

  **Реализация C:** [dyad.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-895)

  Источник: [dyad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-85) · [LMX adapter: net.lm2:7966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7966)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3e7dd30bcd6cc18a).

  <a id="reading-method-capi_3e7dd30bcd6cc18a"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8031)

  **Форма вызова [`dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8031):**

  ```lm2
  net.dyad\dyad_shutdown()
  ```

  **Реализация C:** [dyad.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-812)

  Источник: [dyad.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-70) · [LMX adapter: net.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8022)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ee3b2ae7082936e1).

  <a id="reading-method-capi_ee3b2ae7082936e1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8538)

  **Форма вызова [`enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8538):**

  ```lm2
  net.enet\enet_socket_accept(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404) · [win32.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-287)

  Источник: [enet.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-503) · [LMX adapter: net.lm2:8531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8531) · [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_2b5a0667c6356a64).

  <a id="reading-method-capi_2b5a0667c6356a64"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8593)

  **Форма вызова [`enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8593):**

  ```lm2
  net.enet\enet_socket_bind(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248) · [win32.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-143)

  Источник: [enet.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-500) · [LMX adapter: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8586) · [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_55b4ee12db086ad9).

  <a id="reading-method-capi_55b4ee12db086ad9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8599)

  **Форма вызова [`enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8599):**

  ```lm2
  net.enet\enet_socket_connect(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385) · [win32.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-268)

  Источник: [enet.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-504) · [LMX adapter: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8586) · [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8bd13727cd9bfd27).

  <a id="reading-method-capi_8bd13727cd9bfd27"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8420)

  **Форма вызова [`enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8420):**

  ```lm2
  net.enet\enet_socket_create(input_arg1)
  ```

  **Реализация C — варианты исходников:** [unix.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-294) · [win32.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-189)

  Источник: [enet.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-496) · [LMX adapter: net.lm2:8415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8415) · [enet.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-499) · [LMX adapter: net.lm2:8415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8415)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_67d12146cf03a855).

  <a id="reading-method-capi_67d12146cf03a855"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8526)

  **Форма вызова [`enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8526):**

  ```lm2
  net.enet\enet_socket_listen(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288) · [win32.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-183)

  Источник: [enet.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-502) · [LMX adapter: net.lm2:8519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8519) · [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_09a81d54f42de622).

  <a id="reading-method-capi_09a81d54f42de622"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8514)

  **Форма вызова [`enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8514):**

  ```lm2
  net.enet\enet_socket_shutdown(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427) · [win32.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-310)

  Источник: [enet.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-510) · [LMX adapter: net.lm2:8507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8507) · [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_e954a58a9a70648a).

  <a id="reading-method-capi_e954a58a9a70648a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19456)

  **Форма вызова [`lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19456):**

  ```lm2
  net.lwip\lwip_accept(input_s input_addr input_addrlen)
  ```

  Источник: [sockets.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-595) · [LMX adapter: net.lm2:19447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19447)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f74ae4d18f2aadb4).

  <a id="reading-method-capi_f74ae4d18f2aadb4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19403)

  **Форма вызова [`lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19403):**

  ```lm2
  net.lwip\lwip_bind(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-596) · [LMX adapter: net.lm2:19394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19394)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c2ebec2a8083ac5).

  <a id="reading-method-capi_1c2ebec2a8083ac5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_close`](../../docs/core_catalog/bindings/net.lm2#L18797)

  **Форма вызова [`lwip_close`](../../docs/core_catalog/bindings/net.lm2#L18797):**

  ```lm2
  net.lwip\lwip_close(input_s)
  ```

  Источник: [sockets.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-602) · [LMX adapter: net.lm2:18792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18792)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2b649d850b1bc8af).

  <a id="reading-method-capi_2b649d850b1bc8af"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19410)

  **Форма вызова [`lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19410):**

  ```lm2
  net.lwip\lwip_connect(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-603) · [LMX adapter: net.lm2:19394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19394)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c775303dc2512711).

  <a id="reading-method-capi_c775303dc2512711"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L18807)

  **Форма вызова [`lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L18807):**

  ```lm2
  net.lwip\lwip_listen(input_s input_backlog)
  ```

  Источник: [sockets.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-604) · [LMX adapter: net.lm2:18801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18801)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63393506bf59c0f3).

  <a id="reading-method-capi_63393506bf59c0f3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L18828)

  **Форма вызова [`lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L18828):**

  ```lm2
  net.lwip\lwip_shutdown(input_s input_how)
  ```

  Источник: [sockets.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-597) · [LMX adapter: net.lm2:18822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18822)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4258e281f542a082).

  <a id="reading-method-capi_4258e281f542a082"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L18788)

  **Форма вызова [`lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L18788):**

  ```lm2
  net.lwip\lwip_socket(input_domain input_type input_protocol)
  ```

  Источник: [sockets.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-615) · [LMX adapter: net.lm2:18781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18781)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_076d648319c28b5f).

  <a id="reading-method-capi_076d648319c28b5f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20458)

  **Форма вызова [`netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20458):**

  ```lm2
  net.lwip\netconn_accept(input_conn input_new_conn)
  ```

  Источник: [api.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-331) · [LMX adapter: net.lm2:20451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20451) · [api.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-333) · [LMX adapter: net.lm2:20451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20451)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6bee189543bb6e9f).

  <a id="reading-method-capi_6bee189543bb6e9f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20373)

  **Форма вызова [`netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20373):**

  ```lm2
  net.lwip\netconn_bind(input_conn input_addr input_port)
  ```

  Источник: [api.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-323) · [LMX adapter: net.lm2:20364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20364) · [api.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-326) · [LMX adapter: net.lm2:20364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20364)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7cf620e70e3c3413).

  <a id="reading-method-capi_7cf620e70e3c3413"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20567)

  **Форма вызова [`netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20567):**

  ```lm2
  net.lwip\netconn_bind_if(input_conn input_if_idx)
  ```

  Источник: [api.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-327) · [LMX adapter: net.lm2:20560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20560)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2557aa88f6fe24b4).

  <a id="reading-method-capi_2557aa88f6fe24b4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_close`](../../docs/core_catalog/bindings/net.lm2#L23709)

  **Форма вызова [`netconn_close`](../../docs/core_catalog/bindings/net.lm2#L23709):**

  ```lm2
  net.lwip\netconn_close(input_conn)
  ```

  Источник: [api.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-350) · [LMX adapter: net.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a97db2c5dcda569d).

  <a id="reading-method-capi_a97db2c5dcda569d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20380)

  **Форма вызова [`netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20380):**

  ```lm2
  net.lwip\netconn_connect(input_conn input_addr input_port)
  ```

  Источник: [api.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-328) · [LMX adapter: net.lm2:20364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20364)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_59adbfc8da68fca5).

  <a id="reading-method-capi_59adbfc8da68fca5"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L23714)

  **Форма вызова [`netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L23714):**

  ```lm2
  net.lwip\netconn_delete(input_conn)
  ```

  Источник: [api.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-315) · [LMX adapter: net.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_caf2e1fc791cd7dd).

  <a id="reading-method-capi_caf2e1fc791cd7dd"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L23719)

  **Форма вызова [`netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L23719):**

  ```lm2
  net.lwip\netconn_disconnect(input_conn)
  ```

  Источник: [api.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-329) · [LMX adapter: net.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b6977505c64c211c).

  <a id="reading-method-capi_b6977505c64c211c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20556)

  **Форма вызова [`netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20556):**

  ```lm2
  net.lwip\netconn_listen_with_backlog(input_conn input_backlog)
  ```

  Источник: [api.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-330) · [LMX adapter: net.lm2:20549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e56c5cb0804e786a).

  <a id="reading-method-capi_e56c5cb0804e786a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19169)

  **Форма вызова [`netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19169):**

  ```lm2
  net.lwip\netconn_new_with_proto_and_callback(input_t input_proto input_callback)
  ```

  Источник: [api.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-307) · [LMX adapter: net.lm2:19160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19160) · [api.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-312) · [LMX adapter: net.lm2:19160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19160)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d4040f04438be836).

  <a id="reading-method-capi_d4040f04438be836"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L23729)

  **Форма вызова [`netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L23729):**

  ```lm2
  net.lwip\netconn_prepare_delete(input_conn)
  ```

  Источник: [api.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-314) · [LMX adapter: net.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4fcdbfbfd42f9ed).

  <a id="reading-method-capi_e4fcdbfbfd42f9ed"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20580)

  **Форма вызова [`netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20580):**

  ```lm2
  net.lwip\netconn_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  Источник: [api.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-351) · [LMX adapter: net.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c40cf28fc55ce46a).

  <a id="reading-method-capi_c40cf28fc55ce46a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22079)

  **Результат:** error code lwIP.
  - ERR_OK. Успешный. Никакой ошибки не произошло.
  - ERR_USE. Указанный адрес IP уже привязан к другому RAW PCB..

  **Форма вызова [`raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22079):**

  ```lm2
  net.lwip\raw_bind(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_disconnect()

  </details>

  **Реализация C:** [raw.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-221)

  Источник: [raw.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-205) · [raw.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-107) · [LMX adapter: net.lm2:22070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22070)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_333f6362f10f1892).

  <a id="reading-method-capi_333f6362f10f1892"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22086)

  **Результат:** error code lwIP

  **Форма вызова [`raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22086):**

  ```lm2
  net.lwip\raw_connect(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_disconnect() и raw_sendto().

  </details>

  **Реализация C:** [raw.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-278)

  Источник: [raw.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-263) · [raw.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-109) · [LMX adapter: net.lm2:22070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22070)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c68516c9b2f83226).

  <a id="reading-method-capi_c68516c9b2f83226"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24067)

  **Форма вызова [`raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24067):**

  ```lm2
  net.lwip\raw_disconnect(input_pcb)
  ```

  **Реализация C:** [raw.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-304)

  Источник: [raw.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-297) · [raw.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-110) · [LMX adapter: net.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24063)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_36434f0a4e13a5ac).

  <a id="reading-method-capi_36434f0a4e13a5ac"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_new`](../../docs/core_catalog/bindings/net.lm2#L24416)

  Следующие function представляют собой интерфейс прикладного уровня для кода RAW.

  **Форма вызова [`raw_new`](../../docs/core_catalog/bindings/net.lm2#L24416):**

  ```lm2
  net.lwip\raw_new(input_proto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_remove()

  </details>

  **Реализация C:** [raw.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-596)

  Источник: [raw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-584) · [raw.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-102) · [LMX adapter: net.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24410)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_201e99688949d848).

  <a id="reading-method-capi_201e99688949d848"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24073)

  **Форма вызова [`raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24073):**

  ```lm2
  net.lwip\raw_remove(input_pcb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: raw_new()

  </details>

  **Реализация C:** [raw.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-562)

  Источник: [raw.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-552) · [raw.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-106) · [LMX adapter: net.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24063)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_03ae4eee847a96b2).

  <a id="reading-method-capi_03ae4eee847a96b2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_open`](../../docs/core_catalog/bindings/net.lm2#L24378)

  Открывает последовательное устройство для связи.

  **Результат:** handle последовательного устройства в случае успеха, NULL в противном случае

  **Форма вызова [`sio_open`](../../docs/core_catalog/bindings/net.lm2#L24378):**

  ```lm2
  net.lwip\sio_open(input_devnum)
  ```

  <a id="worked-capi_66b15e08bfe085c8"></a>
  **Пример на LMX · `sio_open`**

  Соберём входные данные для `sio_open` в одном описании метода.

  ```lm2
  ReadSioOpen:
      devnum :net.lwip\u8_t
      return: net.lwip\sio_fd_t
      run:
          return: net.lwip\sio_open(devnum)
  ```

  При вызове `run` получим значение типа `sio_fd_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C — варианты исходников:** [netif/sio.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-327) · [win32/sio.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-145)

  Источник: [sio.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-55) · [LMX adapter: net.lm2:24371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24371) · [sio.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-61) · [LMX adapter: net.lm2:24371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24371)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_66b15e08bfe085c8).

  <a id="reading-method-capi_66b15e08bfe085c8"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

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

- [`net.socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L571)

  Запросить указанный socket, если он находится на отметке данных OOB/Urgent.

  **Форма вызова [`apr_socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L571):**

  ```lm2
  net.apr\socket_atmark(input_sock input_atmark)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-118) · [unix/sockopt.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-373) · [win32/sockopt.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-276)

  Источник: [apr_network_io.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-742) · [LMX adapter: net.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-563) · [apr_network_io.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-748) · [LMX adapter: net.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_eeff56ba0531e5a2).

  <a id="reading-method-capi_eeff56ba0531e5a2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L679)

  Вернуть данные, связанные с текущим socket

  **Форма вызова [`apr_socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L679):**

  ```lm2
  net.apr\socket_data_get(input_data input_key input_sock)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-217) · [unix/sockets.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-472) · [win32/sockets.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-449)

  Источник: [apr_network_io.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-529) · [LMX adapter: net.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-669) · [apr_network_io.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-535) · [LMX adapter: net.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8cd4ab9f246e0d7).

  <a id="reading-method-capi_b8cd4ab9f246e0d7"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L390)

  Установите данные, связанные с текущим socket.

  **Форма вызова [`apr_socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L390):**

  ```lm2
  net.apr\socket_data_set(input_sock input_data input_key input_cleanup)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-237) · [unix/sockets.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-489) · [win32/sockets.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-467)

  Источник: [apr_network_io.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-538) · [LMX adapter: net.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-378) · [apr_network_io.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-545) · [LMX adapter: net.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-378)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fddebd00063e1216).

  <a id="reading-method-capi_fddebd00063e1216"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L327)

  Запрос параметров socket для указанного socket

  **Форма вызова [`apr_socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L327):**

  ```lm2
  net.apr\socket_opt_get(input_sock input_opt input_on)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-107) · [unix/sockopt.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-362) · [win32/sockopt.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-256)

  Источник: [apr_network_io.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-712) · [LMX adapter: net.lm2:312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-312) · [apr_network_io.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-731) · [LMX adapter: net.lm2:312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-312)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_402b34f7a18965fc).

  <a id="reading-method-capi_402b34f7a18965fc"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L307)

  Настройка параметров socket для указанного socket

  **Форма вызова [`apr_socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L307):**

  ```lm2
  net.apr\socket_opt_set(input_sock input_opt input_on)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-40) · [unix/sockopt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-113) · [win32/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-99)

  Источник: [apr_network_io.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-672) · [LMX adapter: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-292) · [apr_network_io.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-695) · [LMX adapter: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1eaae524a8b2b8ce).

  <a id="reading-method-capi_1eaae524a8b2b8ce"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L600)

  Верните протокол socket.

  **Форма вызова [`apr_socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L600):**

  ```lm2
  net.apr\socket_protocol_get(input_sock input_protocol)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-76) · [unix/sockets.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-110) · [win32/sockets.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-86)

  Источник: [apr_network_io.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-855) · [LMX adapter: net.lm2:592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-592) · [apr_network_io.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-860) · [LMX adapter: net.lm2:592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e244bd1ee2991a06).

  <a id="reading-method-capi_e244bd1ee2991a06"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L428)

  timeout запроса socket для указанного socket

  **Форма вызова [`apr_socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L428):**

  ```lm2
  net.apr\socket_timeout_get(input_sock input_t)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-99) · [unix/sockopt.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-355) · [win32/sockopt.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-249)

  Источник: [apr_network_io.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-734) · [LMX adapter: net.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-420) · [apr_network_io.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-739) · [LMX adapter: net.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_054734347793cbed).

  <a id="reading-method-capi_054734347793cbed"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L342)

  Настройка timeout socket для указанного socket

  **Форма вызова [`apr_socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L342):**

  ```lm2
  net.apr\socket_timeout_set(input_sock input_t)
  ```

  **Реализация C — варианты исходников:** [os2/sockopt.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=ru#line-32) · [unix/sockopt.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=ru#line-75) · [win32/sockopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=ru#line-53)

  Источник: [apr_network_io.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-698) · [LMX adapter: net.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-332) · [apr_network_io.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-709) · [LMX adapter: net.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d2af1d4035e3ba20).

  <a id="reading-method-capi_d2af1d4035e3ba20"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L612)

  Возвращает type socket.

  **Форма вызова [`apr_socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L612):**

  ```lm2
  net.apr\socket_type_get(input_sock input_type)
  ```

  **Реализация C — варианты исходников:** [os2/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=ru#line-211) · [unix/sockets.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=ru#line-466) · [win32/sockets.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=ru#line-443)

  Источник: [apr_network_io.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-804) · [LMX adapter: net.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-604) · [apr_network_io.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-809) · [LMX adapter: net.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-604)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_198a73cb1e943d44).

  <a id="reading-method-capi_198a73cb1e943d44"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L7977)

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

  **Форма вызова [`dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L7977):**

  ```lm2
  net.dyad\dyad_addListener(input_stream input_event input_callback input_udata)
  ```

  **Реализация C:** [dyad.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-884)

  Источник: [dyad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-83) · [LMX adapter: net.lm2:7966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7966) · [echoserv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_68440d9d1f7e342e).

  <a id="reading-method-capi_68440d9d1f7e342e"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7855)

  **Форма вызова [`dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7855):**

  ```lm2
  net.dyad\dyad_atPanic(input_func)
  ```

  **Реализация C:** [dyad.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-859)

  Источник: [dyad.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-76) · [LMX adapter: net.lm2:7850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7850)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ca09e4186464a2bb).

  <a id="reading-method-capi_ca09e4186464a2bb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8100)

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

  **Форма вызова [`dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8100):**

  ```lm2
  net.dyad\dyad_end(input_stream)
  ```

  <a id="worked-capi_5162133b7573cf20"></a>
  **Пример на LMX · `dyad_end`**

  Фрагмент создаёт stream и просит dyad_end закрыть его после отправки очереди.

  ```lm2
  net.dyad\dyad_init()
  stream := net.dyad\dyad_newStream()
  net.dyad\dyad_end(stream)
  ```

  End планирует закрытие после отправки queued data. Объект нельзя считать немедленно уничтоженным: завершение доводится через events.

  **Реализация C:** [dyad.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-941)

  Источник: [dyad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-88) · [LMX adapter: net.lm2:8089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8089) · [httpserv.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5162133b7573cf20).

  <a id="reading-method-capi_5162133b7573cf20"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8067)

  **Форма вызова [`dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8067):**

  ```lm2
  net.dyad\dyad_getBytesReceived(input_stream)
  ```

  **Реализация C:** [dyad.c:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1149)

  Источник: [dyad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-99) · [LMX adapter: net.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_080bdce2df9904b4).

  <a id="reading-method-capi_080bdce2df9904b4"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8073)

  **Форма вызова [`dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8073):**

  ```lm2
  net.dyad\dyad_getBytesSent(input_stream)
  ```

  **Реализация C:** [dyad.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1144)

  Источник: [dyad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-98) · [LMX adapter: net.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5d416440fd4f8901).

  <a id="reading-method-capi_5d416440fd4f8901"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8079)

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

  **Форма вызова [`dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8079):**

  ```lm2
  net.dyad\dyad_getPort(input_stream)
  ```

  **Реализация C:** [dyad.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1139)

  Источник: [dyad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-97) · [LMX adapter: net.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8061) · [httpserv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f486148b4b283820).

  <a id="reading-method-capi_f486148b4b283820"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8057)

  **Форма вызова [`dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8057):**

  ```lm2
  net.dyad\dyad_getSocket(input_stream)
  ```

  **Реализация C:** [dyad.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1154)

  Источник: [dyad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-100) · [LMX adapter: net.lm2:8051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8051)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_bc0802f1d25621ff).

  <a id="reading-method-capi_bc0802f1d25621ff"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8085)

  **Форма вызова [`dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8085):**

  ```lm2
  net.dyad\dyad_getState(input_stream)
  ```

  **Реализация C:** [dyad.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1129)

  Источник: [dyad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-95) · [LMX adapter: net.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8061)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_eb501fb38ddf8645).

  <a id="reading-method-capi_eb501fb38ddf8645"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8011)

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

  **Форма вызова [`dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8011):**

  ```lm2
  net.dyad\dyad_getStreamCount()
  ```

  **Реализация C:** [dyad.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-844)

  Источник: [dyad.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-73) · [LMX adapter: net.lm2:8006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8006) · [echoserv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_c4c65c183a0edbeb).

  <a id="reading-method-capi_c4c65c183a0edbeb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8003)

  **Форма вызова [`dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8003):**

  ```lm2
  net.dyad\dyad_getTime()
  ```

  <a id="worked-capi_afb91618be6565a4"></a>
  **Пример на LMX · `dyad_getTime`**

  Измерим отклонение результата `dyad_getTime` от опорного значения `reference`.

  ```lm2
  double:
      observed := net.dyad\dyad_getTime(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [dyad.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-831)

  Источник: [dyad.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-72) · [LMX adapter: net.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7998)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_afb91618be6565a4).

  <a id="reading-method-capi_afb91618be6565a4"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L7995)

  **Форма вызова [`dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L7995):**

  ```lm2
  net.dyad\dyad_getVersion()
  ```

  **Реализация C:** [dyad.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-826)

  Источник: [dyad.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-71) · [LMX adapter: net.lm2:7990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7990)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_881aefd1e87296ff).

  <a id="reading-method-capi_881aefd1e87296ff"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8026)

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

  **Форма вызова [`dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8026):**

  ```lm2
  net.dyad\dyad_init()
  ```

  **Реализация C:** [dyad.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-798)

  Источник: [dyad.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-68) · [LMX adapter: net.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8022) · [echoserv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f3883e3d797134ff).

  <a id="reading-method-capi_f3883e3d797134ff"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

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
          destroyed :int 0
          net.dyad\dyad_init()
          net.dyad\dyad_setUpdateTimeout(0)
          @net.dyad\dyad_Stream:
              first := net.dyad\dyad_newStream()
              second := net.dyad\dyad_newStream()
          standard.assert(first != 0 && second != 0 && net.dyad\dyad_getStreamCount() = 2)
          net.dyad\dyad_addListener(first systems_dyad.DYAD_EVENT_DESTROY() systems_dyad.destroyCallback() @destroyed)
          net.dyad\dyad_addListener(second systems_dyad.DYAD_EVENT_DESTROY() systems_dyad.destroyCallback() @destroyed)
          net.dyad\dyad_removeListener(second systems_dyad.DYAD_EVENT_DESTROY() systems_dyad.destroyCallback() @destroyed)
          net.dyad\dyad_update()
          standard.assert(net.dyad\dyad_getStreamCount() = 0 && destroyed = 1)
          net.dyad\dyad_shutdown()
          standard.puts("Dyad: 2 streams released, 1 listener called")
          return: 0
  ```

  Цикл удаляет оба закрытых потока, но счётчик вызывается только один раз. Регистрация обработчика и время жизни потока учитываются независимо.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.lm3&lang=ru&ref=main#line-1)

- [`net.dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L7949)

  **Форма вызова [`dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L7949):**

  ```lm2
  net.dyad\dyad_setNoDelay(input_stream input_opt)
  ```

  **Реализация C:** [dyad.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1123)

  Источник: [dyad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-94) · [LMX adapter: net.lm2:7942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7942)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_38999bb868130675).

  <a id="reading-method-capi_38999bb868130675"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7840)

  **Форма вызова [`dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7840):**

  ```lm2
  net.dyad\dyad_setTickInterval(input_seconds)
  ```

  **Реализация C:** [dyad.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-849)

  Источник: [dyad.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-74) · [LMX adapter: net.lm2:7836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7836)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_fc57773ffeb3deb7).

  <a id="reading-method-capi_fc57773ffeb3deb7"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L7926)

  **Форма вызова [`dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L7926):**

  ```lm2
  net.dyad\dyad_setTimeout(input_stream input_seconds)
  ```

  <a id="worked-capi_982ae3c518460d9d"></a>
  **Пример на LMX · `dyad_setTimeout`**

  Фрагмент вызывает dyad_init, создаёт stream и ставит timeout 5 секунд.

  ```lm2
  net.dyad\dyad_init()
  stream := net.dyad\dyad_newStream()
  net.dyad\dyad_setTimeout(stream 5.0)
  ```

  Это правило library для данного stream, а не таймер, прерывающий любой участок программы. Обслуживание loop всё ещё должно продолжаться.

  **Реализация C:** [dyad.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1118)

  Источник: [dyad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-93) · [LMX adapter: net.lm2:7919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7919)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_982ae3c518460d9d).

  <a id="reading-method-capi_982ae3c518460d9d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7845)

  **Форма вызова [`dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7845):**

  ```lm2
  net.dyad\dyad_setUpdateTimeout(input_seconds)
  ```

  **Реализация C:** [dyad.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-854)

  Источник: [dyad.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-75) · [LMX adapter: net.lm2:7836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7836)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5b61c4462fba5bdb).

  <a id="reading-method-capi_5b61c4462fba5bdb"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8036)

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

  **Форма вызова [`dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8036):**

  ```lm2
  net.dyad\dyad_update()
  ```

  **Реализация C:** [dyad.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-677)

  Источник: [dyad.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-69) · [LMX adapter: net.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8022) · [echoserv.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3b09078e8b02fff1).

  <a id="reading-method-capi_3b09078e8b02fff1"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8429)

  **Форма вызова [`enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8429):**

  ```lm2
  net.enet\enet_socket_destroy(input_arg1)
  ```

  **Реализация C — варианты исходников:** [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433) · [win32.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-316)

  Источник: [enet.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-511) · [LMX adapter: net.lm2:8425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8425) · [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_459544fb1e50a070).

  <a id="reading-method-capi_459544fb1e50a070"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8502)

  **Форма вызова [`enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8502):**

  ```lm2
  net.enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362) · [win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-246)

  Источник: [enet.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-509) · [LMX adapter: net.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8493) · [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8ad77c281a13f935).

  <a id="reading-method-capi_8ad77c281a13f935"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8566)

  **Форма вызова [`enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8566):**

  ```lm2
  net.enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480) · [win32.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-360)

  Источник: [enet.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-506) · [LMX adapter: net.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8554) · [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_bddda9c53cbe1a94).

  <a id="reading-method-capi_bddda9c53cbe1a94"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8488)

  **Форма вызова [`enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8488):**

  ```lm2
  net.enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300) · [win32.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-195)

  Источник: [enet.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-508) · [LMX adapter: net.lm2:8479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8479) · [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_0843378ecce8241f).

  <a id="reading-method-capi_0843378ecce8241f"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8630)

  **Форма вызова [`enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8630):**

  ```lm2
  net.enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536) · [win32.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-416)

  Источник: [enet.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-507) · [LMX adapter: net.lm2:8621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8621) · [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_97a47f0b07fdfda4).

  <a id="reading-method-capi_97a47f0b07fdfda4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8581)

  **Форма вызова [`enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8581):**

  ```lm2
  net.enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525) · [win32.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-405)

  Источник: [enet.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-512) · [LMX adapter: net.lm2:8571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8571) · [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9b0259f2a5e010de).

  <a id="reading-method-capi_9b0259f2a5e010de"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.fcntl`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e)

  Это помогает анализаторам кода/завершению кода, поскольку у него отсутствуют function COMPAT, как определено

  **Форма вызова `fcntl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [sockets.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-552) · [Описание LMX: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555) · [sockets.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-588) · [Описание LMX: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8008d92d81012e1e).

  <a id="reading-method-capi_8008d92d81012e1e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L18818)

  **Форма вызова [`lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L18818):**

  ```lm2
  net.lwip\lwip_fcntl(input_s input_cmd input_val)
  ```

  Источник: [sockets.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-626) · [LMX adapter: net.lm2:18811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18811)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dff443e26cbe27f0).

  <a id="reading-method-capi_dff443e26cbe27f0"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19469)

  **Форма вызова [`lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19469):**

  ```lm2
  net.lwip\lwip_getpeername(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-598) · [LMX adapter: net.lm2:19460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19460)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2955d42c79e1f5fe).

  <a id="reading-method-capi_2955d42c79e1f5fe"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19476)

  **Форма вызова [`lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19476):**

  ```lm2
  net.lwip\lwip_getsockname(input_s input_name input_namelen)
  ```

  Источник: [sockets.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-599) · [LMX adapter: net.lm2:19460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19460)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ab31ae92650b714).

  <a id="reading-method-capi_4ab31ae92650b714"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19283)

  **Форма вызова [`lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19283):**

  ```lm2
  net.lwip\lwip_getsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Источник: [sockets.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-600) · [LMX adapter: net.lm2:19272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19272)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5b0e353bbd618ef9).

  <a id="reading-method-capi_5b0e353bbd618ef9"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19297)

  **Форма вызова [`lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19297):**

  ```lm2
  net.lwip\lwip_ioctl(input_s input_cmd input_argp)
  ```

  Источник: [sockets.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-625) · [LMX adapter: net.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19288)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bd13573fb483e6c3).

  <a id="reading-method-capi_bd13573fb483e6c3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22052)

  **Форма вызова [`lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22052):**

  ```lm2
  net.lwip\lwip_poll(input_fds input_nfds input_timeout)
  ```

  Источник: [sockets.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-623) · [LMX adapter: net.lm2:22043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22043)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78cb9f398c26a8e3).

  <a id="reading-method-capi_78cb9f398c26a8e3"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19426)

  **Форма вызова [`lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19426):**

  ```lm2
  net.lwip\lwip_select(input_maxfdp1 input_readset input_writeset input_exceptset input_timeout)
  ```

  Источник: [sockets.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-619) · [LMX adapter: net.lm2:19415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19415)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a5a65fc1c4b021d).

  <a id="reading-method-capi_7a5a65fc1c4b021d"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19267)

  **Форма вызова [`lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19267):**

  ```lm2
  net.lwip\lwip_setsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Источник: [sockets.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-601) · [LMX adapter: net.lm2:19256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19256)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ae3b5af86fc8cb70).

  <a id="reading-method-capi_ae3b5af86fc8cb70"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_err`](../../docs/core_catalog/bindings/net.lm2#L23724)

  **Форма вызова [`netconn_err`](../../docs/core_catalog/bindings/net.lm2#L23724):**

  ```lm2
  net.lwip\netconn_err(input_conn)
  ```

  Источник: [api.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-369) · [LMX adapter: net.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_014e3fec705d434c).

  <a id="reading-method-capi_014e3fec705d434c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

<a id="example-capi_5d416440fd4f8901"></a>
#### Пример на LMX · `dyad_getBytesSent`

Сразу после `dyad_newStream` прочитаем счётчик переданных байтов, ещё до соединения и записи.

```lm2
NewStreamBytes:
    stream :@net.dyad\dyad_Stream
    return: int
    run:
        return: net.dyad\dyad_getBytesSent(stream)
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

- [`net.socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L588)

  Определите, была ли часть приема socket закрыта узлом (таким образом, что последующий вызов apr_socket_read вернет APR_EOF), если buffer приема socket пуст. Эта function не блокирует ожидание ввода-вывода.

  **Результат:** ошибка возвращается, если не удалось определить статус, и в этом случае *atreadeof не изменяется.

  **Форма вызова [`apr_socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L588):**

  ```lm2
  net.apr\socket_atreadeof(input_sock input_atreadeof)
  ```

  **Реализация C:** [socket_util.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsocket_util.c&lang=ru#line-20)

  Источник: [apr_network_io.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-388) · [LMX adapter: net.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-575) · [apr_network_io.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-400) · [LMX adapter: net.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-575)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8690cde3668e6083).

  <a id="reading-method-capi_8690cde3668e6083"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`net.socket_recv`](../../docs/core_catalog/bindings/net.lm2#L527)

  Чтение данных из сети.

  **Форма вызова [`apr_socket_recv`](../../docs/core_catalog/bindings/net.lm2#L527):**

  ```lm2
  net.apr\socket_recv(input_sock input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующее чтение.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
  Фактически полученное количество byte хранится в argument 3.

  Возможно получение обоих byte и возврат APR_EOF или другой ошибки.

  APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-94) · [os2/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-68) · [unix/sendrecv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-70) · [win32/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-68)

  Источник: [apr_network_io.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-650) · [LMX adapter: net.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-517) · [apr_network_io.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-669) · [LMX adapter: net.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d350334eedb35b07).

  <a id="reading-method-capi_d350334eedb35b07"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247)

  Чтение данных из socket. В случае успеха адрес узла, от которого были отправлены данные, копируется в parameter `from`, а parameter len обновляется, чтобы указать количество byte, записанных в buf.

  **Форма вызова [`apr_socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247):**

  ```lm2
  net.apr\socket_recvfrom(input_from input_sock input_flags input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [beos/sendrecv.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-170) · [sendrecv_udp.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=ru#line-66) · [unix/sendrecv.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-146) · [win32/sendrecv.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-171)

  Источник: [apr_network_io.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-603) · [LMX adapter: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-232) · [apr_network_io.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-616) · [LMX adapter: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b4a1b33dbe04722b).

  <a id="reading-method-capi_b4a1b33dbe04722b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_send`](../../docs/core_catalog/bindings/net.lm2#L373)

  Отправка данных по сети.

  **Форма вызова [`apr_socket_send`](../../docs/core_catalog/bindings/net.lm2#L373):**

  ```lm2
  net.apr\socket_send(input_sock input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.

  Возможна как отправка byte, так и возврат ошибки.

  APR_EINTR никогда не возвращается.

  osreldate.h необходим только во FreeBSD для обнаружения файла отправки.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-60) · [os2/sendrecv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-24) · [unix/sendrecv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-30) · [win32/sendrecv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-39)

  Источник: [sendrecv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-25) · [apr_network_io.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-549) · [LMX adapter: net.lm2:363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6e0327c06e5dfa3).

  <a id="reading-method-capi_c6e0327c06e5dfa3"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L415)

  Отправка файла из открытого file descriptor в socket вместе с необязательными заголовками и трейлерами. Эта function по умолчанию действует как блокирующая запись. Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK. Количество фактически отправленных byte хранится в parameter len. parameter offset передается по ссылке без причины; его значение никогда не будет изменено function apr_socket_sendfile().

  **Форма вызова [`apr_socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L415):**

  ```lm2
  net.apr\socket_sendfile(input_sock input_file input_hdtr input_offset input_len input_flags)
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

  Источник: [apr_network_io.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-623) · [LMX adapter: net.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-395) · [apr_network_io.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-641) · [LMX adapter: net.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6cb21d3b75285246).

  <a id="reading-method-capi_6cb21d3b75285246"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`net.socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L479)

  **Форма вызова [`apr_socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L479):**

  ```lm2
  net.apr\socket_sendto(input_sock input_where input_flags input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [beos/sendrecv.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-135) · [sendrecv_udp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=ru#line-26) · [unix/sendrecv.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-112) · [win32/sendrecv.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-151)

  Источник: [apr_network_io.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-591) · [LMX adapter: net.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-466) · [apr_network_io.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-598) · [LMX adapter: net.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_56a72a2ba0239006).

  <a id="reading-method-capi_56a72a2ba0239006"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L558)

  Отправка нескольких buffer по сети.

  **Форма вызова [`apr_socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L558):**

  ```lm2
  net.apr\socket_sendv(input_sock input_vec input_nvec input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
  Количество фактически отправленных byte хранится в argument 4.

  Возможна как отправка byte, так и возврат ошибки.

  APR_EINTR никогда не возвращается.

  </details>

  **Реализация C — варианты исходников:** [beos/sendrecv.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=ru#line-127) · [os2/sendrecv.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=ru#line-108) · [unix/sendrecv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=ru#line-194) · [win32/sendrecv.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=ru#line-97)

  Источник: [apr_network_io.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-569) · [LMX adapter: net.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-546) · [apr_network_io.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=ru#line-587) · [LMX adapter: net.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfb1277ddd06ef11).

  <a id="reading-method-capi_dfb1277ddd06ef11"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7900)

  **Форма вызова [`dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7900):**

  ```lm2
  net.dyad\dyad_vwritef(input_stream input_fmt input_args)
  ```

  **Реализация C:** [dyad.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1048)

  Источник: [dyad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-91) · [LMX adapter: net.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7891)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8532646cddeca41c).

  <a id="reading-method-capi_8532646cddeca41c"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_write`](../../docs/core_catalog/bindings/net.lm2#L7914)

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

  **Форма вызова [`dyad_write`](../../docs/core_catalog/bindings/net.lm2#L7914):**

  ```lm2
  net.dyad\dyad_write(input_stream input_data input_size)
  ```

  **Реализация C:** [dyad.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=ru#line-1039)

  Источник: [dyad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=ru#line-90) · [LMX adapter: net.lm2:7905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7905) · [echoserv.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=ru#line-9)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f98987410de1e9b6).

  <a id="reading-method-capi_f98987410de1e9b6"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.dyad_writef`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52)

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

  <a id="reading-method-capi_0e33c3e6a20bce52"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8616)

  **Форма вызова [`enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8616):**

  ```lm2
  net.enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440) · [win32.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-323)

  Источник: [enet.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-505) · [LMX adapter: net.lm2:8604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8604) · [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_165657401fb916e2).

  <a id="reading-method-capi_165657401fb916e2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19312)

  **Форма вызова [`lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19312):**

  ```lm2
  net.lwip\lwip_read(input_s input_mem input_len)
  ```

  Источник: [sockets.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-606) · [LMX adapter: net.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19302)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3fce336ac426bf1).

  <a id="reading-method-capi_b3fce336ac426bf1"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19366)

  **Форма вызова [`lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19366):**

  ```lm2
  net.lwip\lwip_readv(input_s input_iov input_iovcnt)
  ```

  Источник: [sockets.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-607) · [LMX adapter: net.lm2:19357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19357)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed9b23111ed86056).

  <a id="reading-method-capi_ed9b23111ed86056"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19330)

  **Форма вызова [`lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19330):**

  ```lm2
  net.lwip\lwip_recv(input_s input_mem input_len input_flags)
  ```

  Источник: [sockets.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-605) · [LMX adapter: net.lm2:19317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19317)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_de7570fa72eff904).

  <a id="reading-method-capi_de7570fa72eff904"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19352)

  **Форма вызова [`lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19352):**

  ```lm2
  net.lwip\lwip_recvfrom(input_s input_mem input_len input_flags input_from input_fromlen)
  ```

  Источник: [sockets.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-608) · [LMX adapter: net.lm2:19335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19335)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_60f403675a93888a).

  <a id="reading-method-capi_60f403675a93888a"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19442)

  **Форма вызова [`lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19442):**

  ```lm2
  net.lwip\lwip_recvmsg(input_s input_message input_flags)
  ```

  Источник: [sockets.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-610) · [LMX adapter: net.lm2:19431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19431)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cd5858bfadb63fd2).

  <a id="reading-method-capi_cd5858bfadb63fd2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19230)

  **Форма вызова [`lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19230):**

  ```lm2
  net.lwip\lwip_send(input_s input_dataptr input_size input_flags)
  ```

  Источник: [sockets.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-611) · [LMX adapter: net.lm2:19218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19218)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_504f36a5299bb072).

  <a id="reading-method-capi_504f36a5299bb072"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19389)

  **Форма вызова [`lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19389):**

  ```lm2
  net.lwip\lwip_sendmsg(input_s input_message input_flags)
  ```

  Источник: [sockets.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-612) · [LMX adapter: net.lm2:19378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19378)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f502b3f3d3b12b87).

  <a id="reading-method-capi_f502b3f3d3b12b87"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19251)

  **Форма вызова [`lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19251):**

  ```lm2
  net.lwip\lwip_sendto(input_s input_dataptr input_size input_flags input_to input_tolen)
  ```

  Источник: [sockets.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-613) · [LMX adapter: net.lm2:19235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19235)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_06429e1c8fe0a337).

  <a id="reading-method-capi_06429e1c8fe0a337"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23202)

  LWIP_NETCONN_SEM_PER_THREAD==1: уничтожить локальный semaphore thread

  **Форма вызова [`lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23202):**

  ```lm2
  net.lwip\lwip_socket_thread_cleanup()
  ```

  Источник: [sockets.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-549) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8ef6492aa7989f4b).

  <a id="reading-method-capi_8ef6492aa7989f4b"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23208)

  LWIP_NETCONN_SEM_PER_THREAD==1: Инициализация локального semaphore thread

  **Форма вызова [`lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23208):**

  ```lm2
  net.lwip\lwip_socket_thread_init()
  ```

  Источник: [sockets.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-548) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_22a2ca29edd13188).

  <a id="reading-method-capi_22a2ca29edd13188"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19213)

  **Форма вызова [`lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19213):**

  ```lm2
  net.lwip\lwip_write(input_s input_dataptr input_size)
  ```

  Источник: [sockets.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-616) · [LMX adapter: net.lm2:19204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19204)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe2da290ed32a205).

  <a id="reading-method-capi_fe2da290ed32a205"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19373)

  **Форма вызова [`lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19373):**

  ```lm2
  net.lwip\lwip_writev(input_s input_iov input_iovcnt)
  ```

  Источник: [sockets.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-617) · [LMX adapter: net.lm2:19357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19357)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_631f8ea62e29d528).

  <a id="reading-method-capi_631f8ea62e29d528"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20425)

  **Форма вызова [`netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20425):**

  ```lm2
  net.lwip\netconn_recv(input_conn input_new_buf)
  ```

  Источник: [api.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-334) · [LMX adapter: net.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20418)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d8c71afae4c71ef4).

  <a id="reading-method-capi_d8c71afae4c71ef4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20497)

  **Форма вызова [`netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20497):**

  ```lm2
  net.lwip\netconn_send(input_conn input_buf)
  ```

  Источник: [api.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-342) · [LMX adapter: net.lm2:20490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20490)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_270de1054b4c21a2).

  <a id="reading-method-capi_270de1054b4c21a2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20513)

  **Форма вызова [`netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20513):**

  ```lm2
  net.lwip\netconn_sendto(input_conn input_buf input_addr input_port)
  ```

  Источник: [api.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-340) · [LMX adapter: net.lm2:20502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20502)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7ebeb83699684f2).

  <a id="reading-method-capi_a7ebeb83699684f2"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23242)

  **Форма вызова [`netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23242):**

  ```lm2
  net.lwip\netconn_thread_cleanup()
  ```

  Источник: [api.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-422) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_17a2a5153f434b06).

  <a id="reading-method-capi_17a2a5153f434b06"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23247)

  **Форма вызова [`netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23247):**

  ```lm2
  net.lwip\netconn_thread_init()
  ```

  Источник: [api.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-421) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_153192d86c52bb8e).

  <a id="reading-method-capi_153192d86c52bb8e"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20344)

  **Форма вызова [`netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20344):**

  ```lm2
  net.lwip\netconn_write_partly(input_conn input_dataptr input_size input_apiflags input_bytes_written)
  ```

  Источник: [api.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-343) · [LMX adapter: net.lm2:20330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20330)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d1460d09a8475405).

  <a id="reading-method-capi_d1460d09a8475405"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20532)

  **Форма вызова [`netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20532):**

  ```lm2
  net.lwip\netconn_write_vectors_partly(input_conn input_vectors input_vectorcnt input_apiflags input_bytes_written)
  ```

  Источник: [api.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-345) · [LMX adapter: net.lm2:20518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20518)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7677eb51815eb520).

  <a id="reading-method-capi_7677eb51815eb520"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22065)

  **Форма вызова [`raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22065):**

  ```lm2
  net.lwip\raw_recv(input_pcb input_recv input_recv_arg)
  ```

  **Реализация C:** [raw.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-334)

  Источник: [raw.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-116) · [LMX adapter: net.lm2:22057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22057)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_da251f753a81227c).

  <a id="reading-method-capi_da251f753a81227c"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_send`](../../docs/core_catalog/bindings/net.lm2#L22109)

  **Форма вызова [`raw_send`](../../docs/core_catalog/bindings/net.lm2#L22109):**

  ```lm2
  net.lwip\raw_send(input_pcb input_p)
  ```

  **Реализация C:** [raw.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-547)

  Источник: [raw.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-538) · [raw.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-114) · [LMX adapter: net.lm2:22102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22102)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e1d946b9a6b3e176).

  <a id="reading-method-capi_e1d946b9a6b3e176"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22123)

  **Форма вызова [`raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22123):**

  ```lm2
  net.lwip\raw_sendto(input_pcb input_p input_ipaddr)
  ```

  **Реализация C:** [raw.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-354)

  Источник: [raw.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-342) · [raw.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-112) · [LMX adapter: net.lm2:22114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3f93291dbc7b1762).

  <a id="reading-method-capi_3f93291dbc7b1762"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22141)

  **Форма вызова [`raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22141):**

  ```lm2
  net.lwip\raw_sendto_if_src(input_pcb input_p input_dst_ip input_netif input_src_ip)
  ```

  **Реализация C:** [raw.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-421)

  Источник: [raw.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-407) · [raw.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-113) · [LMX adapter: net.lm2:22128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22128)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f60ea99136ff246).

  <a id="reading-method-capi_0f60ea99136ff246"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_read`](../../docs/core_catalog/bindings/net.lm2#L22762)

  Чтение с последовательного устройства.

  **Результат:** количество фактически полученных byte — может быть 0, если прервано sio_read_abort

  **Форма вызова [`sio_read`](../../docs/core_catalog/bindings/net.lm2#L22762):**

  ```lm2
  net.lwip\sio_read(input_fd input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока не будут получены данные. Блокировку можно отменить вызовом sio_read_abort().

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-314) · [win32/sio.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-239)

  Источник: [sio.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-88) · [LMX adapter: net.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22751) · [sio.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-99) · [LMX adapter: net.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22751)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2c783adea4619989).

  <a id="reading-method-capi_2c783adea4619989"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24303)

  Прерывает блокирующий вызов sio_read().

  **Форма вызова [`sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24303):**

  ```lm2
  net.lwip\sio_read_abort(input_fd)
  ```

  **Реализация C — варианты исходников:** [netif/sio.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-320) · [win32/sio.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-298)

  Источник: [sio.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-130) · [LMX adapter: net.lm2:24298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24298) · [sio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-135) · [LMX adapter: net.lm2:24298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24298)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2f33fe80f0a9b8be).

  <a id="reading-method-capi_2f33fe80f0a9b8be"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24294)

  Получает один символ от последовательного устройства.

  **Форма вызова [`sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24294):**

  ```lm2
  net.lwip\sio_recv(input_fd)
  ```

  <a id="worked-capi_979622454bff387d"></a>
  **Пример на LMX · `sio_recv`**

  Соберём входные данные для `sio_recv` в одном описании метода.

  ```lm2
  ReadSioRecv:
      fd :net.lwip\sio_fd_t
      return: net.lwip\u8_t
      run:
          return: net.lwip\sio_recv(fd)
  ```

  При вызове `run` получим значение типа `u8_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет блокироваться до тех пор, пока не будет получен символ.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-265) · [win32/sio.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-218)

  Источник: [sio.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-77) · [LMX adapter: net.lm2:24288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24288) · [sio.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-84) · [LMX adapter: net.lm2:24288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24288)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_979622454bff387d).

  <a id="reading-method-capi_979622454bff387d"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_send`](../../docs/core_catalog/bindings/net.lm2#L23003)

  Отправляет один символ на последовательное устройство.

  **Форма вызова [`sio_send`](../../docs/core_catalog/bindings/net.lm2#L23003):**

  ```lm2
  net.lwip\sio_send(input_c input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока персонаж не будет отправлен.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-232) · [win32/sio.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-203)

  Источник: [sio.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-65) · [LMX adapter: net.lm2:22996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22996) · [sio.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-73) · [LMX adapter: net.lm2:22996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22996)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eaff8901b85a15f4).

  <a id="reading-method-capi_eaff8901b85a15f4"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L22772)

  Пытается прочитать с последовательного устройства. То же, что sio_read, но возвращает немедленно, если данные недоступны, и никогда не блокируется.

  **Результат:** количество фактически полученных byte

  **Форма вызова [`sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L22772):**

  ```lm2
  net.lwip\sio_tryread(input_fd input_data input_len)
  ```

  **Реализация C:** [sio.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-259)

  Источник: [sio.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-103) · [LMX adapter: net.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22751) · [sio.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-112) · [LMX adapter: net.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22751)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc5fbddaf2b36286).

  <a id="reading-method-capi_fc5fbddaf2b36286"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sio_write`](../../docs/core_catalog/bindings/net.lm2#L22746)

  Записывает на последовательное устройство.

  **Результат:** количество фактически отправленных byte

  **Форма вызова [`sio_write`](../../docs/core_catalog/bindings/net.lm2#L22746):**

  ```lm2
  net.lwip\sio_write(input_fd input_data input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function будет заблокирована до тех пор, пока не будут отправлены все данные.

  </details>

  **Реализация C — варианты исходников:** [netif/sio.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-308) · [win32/sio.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-281)

  Источник: [sio.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-116) · [LMX adapter: net.lm2:22735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22735) · [sio.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-126) · [LMX adapter: net.lm2:22735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22735)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78a1036adf8bb843).

  <a id="reading-method-capi_78a1036adf8bb843"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`net.sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L18929)

  **Форма вызова [`sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L18929):**

  ```lm2
  net.lwip\sys_thread_new(input_name input_thread input_arg input_stacksize input_prio)
  ```

  **Реализация C — варианты исходников:** [freertos/sys_arch.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-462) · [port/sys_arch.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-191) · [win32/sys_arch.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-448)

  Источник: [sys.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-405) · [LMX adapter: net.lm2:18917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18917) · [sys.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-420) · [LMX adapter: net.lm2:18917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18917)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6fd6419047b6e631).

  <a id="reading-method-capi_6fd6419047b6e631"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
