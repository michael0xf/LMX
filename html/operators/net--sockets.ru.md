# Сокеты и операции соединения

Сокеты и операции соединения — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Сокет открывают, связывают с локальным адресом при необходимости, затем соединяют с узлом или переводят в режим ожидания подключений. Чтение и запись учитывают частичную передачу; параметры сокета управляют блокировкой, ожиданием и поведением соединения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L2784) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L15240) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L6133) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L6434) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L649)

  Принять новый запрос на подключение

  **Форма вызова:**

  ```lm2
  net\apr\socket_accept(new_sock := input_new_sock; sock := input_sock; connection_pool := input_connection_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L364) · [apr_network_io.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_89aaa2a776f6b29d).

- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L439)

  Установите фильтр приема уровня OS. имя и аргументы должны были быть объявлены как const char *, как в APR 2.0.

  **Форма вызова:**

  ```lm2
  net\apr\socket_accept_filter(sock := input_sock; name := input_name; args := input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L842) · [apr_network_io.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5c836d88c621b287).

- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L347)

  Привяжите socket к связанному с ним порту. Возможно, именно здесь мы узнаем, есть ли какой-либо другой процесс, использующий выбранный порт.

  **Форма вызова:**

  ```lm2
  net\apr\socket_bind(sock := input_sock; sa := input_sa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L344) · [apr_network_io.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edbb6a3b227375ae).

- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L712)

  Закройте socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_close(thesocket := input_thesocket)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L338) · [apr_network_io.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05d69f9e4ef6480b).

- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L354)

  Выполните запрос на подключение к socket на том же или другом компьютере.

  **Форма вызова:**

  ```lm2
  net\apr\socket_connect(sock := input_sock; sa := input_sa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L379) · [apr_network_io.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_92aeb9216719bc30).

- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L633)

  Создайте socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_create(new_sock := input_new_sock; family := input_family; type := input_type; protocol := input_protocol; cont := input_cont)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L306) · [apr_network_io.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_080db3e2d5a1a304).

- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L162)

  Прослушивайте связанный socket на наличие соединений.

  **Форма вызова:**

  ```lm2
  net\apr\socket_listen(sock := input_sock; backlog := input_backlog)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L354) · [apr_network_io.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_daa49d1e37e35939).

- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L234)

  Выключение чтения, записи или обеих сторон socket. На самом деле это не закрывает descriptor socket, а просто контролирует, какие вызовы все еще действительны в socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_shutdown(thesocket := input_thesocket; how := input_how)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L322) · [apr_network_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a6d37b218a2e3cce).

- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L2907)

  Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

  **Форма вызова:**

  ```lm2
  net\cute_net\cn_generate_connect_token(application_id := input_application_id; creation_timestamp := input_creation_timestamp; client_to_server_key := input_client_to_server_key; server_to_client_key := input_server_to_client_key; expiration_timestamp := input_expiration_timestamp; handshake_timeout := input_handshake_timeout; address_count := input_address_count; address_list := input_address_list; client_id := input_client_id; user_data := input_user_data; shared_secret_key := input_shared_secret_key; token_ptr_out := input_token_ptr_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#method-capi_93ec65605d376fc0).

- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L6378)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_close(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:89](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8b31b3ea8acb4da9).

- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L6182)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_connect(stream := input_stream; host := input_host; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:82](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_630ddf05ab68f9ec).

- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L6254)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:79](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L79) · [echoserv.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_03653648ed0903e6).

- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L6198)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_listenEx(stream := input_stream; host := input_host; port := input_port; backlog := input_backlog)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:80](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_790a2019d66ce168).

- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L6310)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:78](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L78) · [echoserv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_82f44c29c13d60b5).

- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L6233)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_removeAllListeners(stream := input_stream; event := input_event)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:87](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_d99ba88aa0fa73fb).

- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L6277)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_removeListener(stream := input_stream; event := input_event; callback := input_callback; udata := input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:85](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3e7dd30bcd6cc18a).

- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L6322)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [dyad.h:70](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ee3b2ae7082936e1).

- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L6605)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_accept(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:503](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_2b5a0667c6356a64).

- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L6559)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_bind(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:500](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_55b4ee12db086ad9).

- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L6565)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_connect(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:504](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8bd13727cd9bfd27).

- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L6461)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_create(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:496](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L496) · [enet.h:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_67d12146cf03a855).

- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L6593)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_listen(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:502](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_09a81d54f42de622).

- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L6547)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_shutdown(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:510](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_e954a58a9a70648a).

- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L20223)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_accept(s := input_s; addr := input_addr; addrlen := input_addrlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f74ae4d18f2aadb4).

- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L20122)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_bind(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:596](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_1c2ebec2a8083ac5).

- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L16392)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_close(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:602](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2b649d850b1bc8af).

- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L20129)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_connect(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c775303dc2512711).

- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L16403)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_listen(s := input_s; backlog := input_backlog)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:604](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_63393506bf59c0f3).

- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L16427)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_shutdown(s := input_s; how := input_how)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:597](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4258e281f542a082).

- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L16383)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_socket(domain := input_domain; type := input_type; protocol := input_protocol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_076d648319c28b5f).

- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L17430)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_accept(conn := input_conn; new_conn := input_new_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L331) · [api.h:333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6bee189543bb6e9f).

- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L17490)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_bind(conn := input_conn; addr := input_addr; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:323](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L323) · [api.h:326](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7cf620e70e3c3413).

- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L17578)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_bind_if(conn := input_conn; if_idx := input_if_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:327](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2557aa88f6fe24b4).

- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L15691)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_close(conn := input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:350](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a97db2c5dcda569d).

- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L17497)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_connect(conn := input_conn; addr := input_addr; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:328](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_59adbfc8da68fca5).

- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L15696)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_delete(conn := input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_caf2e1fc791cd7dd).

- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L15701)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_disconnect(conn := input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:329](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b6977505c64c211c).

- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L17567)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_listen_with_backlog(conn := input_conn; backlog := input_backlog)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:330](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e56c5cb0804e786a).

- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L16454)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_new_with_proto_and_callback(t := input_t; proto := input_proto; callback := input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L307) · [api.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d4040f04438be836).

- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L15711)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_prepare_delete(conn := input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e4fcdbfbfd42f9ed).

- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L17592)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_shutdown(conn := input_conn; shut_rx := input_shut_rx; shut_tx := input_shut_tx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:351](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c40cf28fc55ce46a).

- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L19178)

  **Результат:** error code lwIP.
  - ERR_OK. Успешный. Никакой ошибки не произошло.
  - ERR_USE. Указанный адрес IP уже привязан к другому RAW PCB..

  **Форма вызова:**

  ```lm2
  net\lwip\raw_bind(pcb := input_pcb; ipaddr := input_ipaddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:205](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L205) · [raw.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_333f6362f10f1892).

- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L19185)

  **Результат:** error code lwIP

  **Форма вызова:**

  ```lm2
  net\lwip\raw_connect(pcb := input_pcb; ipaddr := input_ipaddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L263) · [raw.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_c68516c9b2f83226).

- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L16050)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_disconnect(pcb := input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L297) · [raw.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_36434f0a4e13a5ac).

- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L16335)

  Следующие function представляют собой интерфейс прикладного уровня для кода RAW.

  **Форма вызова:**

  ```lm2
  net\lwip\raw_new(proto := input_proto)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:584](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L584) · [raw.h:102](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_201e99688949d848).

- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L16056)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_remove(pcb := input_pcb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L552) · [raw.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_03ae4eee847a96b2).

- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L16297)

  Открывает последовательное устройство для связи.

  **Результат:** handle последовательного устройства в случае успеха, NULL в противном случае

  **Форма вызова:**

  ```lm2
  net\lwip\sio_open(devnum := input_devnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:55](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L55) · [sio.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_66b15e08bfe085c8).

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

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L452)

  Запросить указанный socket, если он находится на отметке данных OOB/Urgent.

  **Форма вызова:**

  ```lm2
  net\apr\socket_atmark(sock := input_sock; atmark := input_atmark)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L742) · [apr_network_io.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_eeff56ba0531e5a2).

- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L540)

  Вернуть данные, связанные с текущим socket

  **Форма вызова:**

  ```lm2
  net\apr\socket_data_get(data := input_data; key := input_key; sock := input_sock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L529) · [apr_network_io.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b8cd4ab9f246e0d7).

- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L283)

  Установите данные, связанные с текущим socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_data_set(sock := input_sock; data := input_data; key := input_key; cleanup := input_cleanup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L538) · [apr_network_io.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fddebd00063e1216).

- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L203)

  Запрос параметров socket для указанного socket

  **Форма вызова:**

  ```lm2
  net\apr\socket_opt_get(sock := input_sock; opt := input_opt; on := input_on)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L712) · [apr_network_io.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_402b34f7a18965fc).

- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L183)

  Настройка параметров socket для указанного socket

  **Форма вызова:**

  ```lm2
  net\apr\socket_opt_set(sock := input_sock; opt := input_opt; on := input_on)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L672) · [apr_network_io.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1eaae524a8b2b8ce).

- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L481)

  Верните протокол socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_protocol_get(sock := input_sock; protocol := input_protocol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L855) · [apr_network_io.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e244bd1ee2991a06).

- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L321)

  timeout запроса socket для указанного socket

  **Форма вызова:**

  ```lm2
  net\apr\socket_timeout_get(sock := input_sock; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L734) · [apr_network_io.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_054734347793cbed).

- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L218)

  Настройка timeout socket для указанного socket

  **Форма вызова:**

  ```lm2
  net\apr\socket_timeout_set(sock := input_sock; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L698) · [apr_network_io.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d2af1d4035e3ba20).

- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L493)

  Возвращает type socket.

  **Форма вызова:**

  ```lm2
  net\apr\socket_type_get(sock := input_sock; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L804) · [apr_network_io.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_198a73cb1e943d44).

- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L6269)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:83](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L83) · [echoserv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_68440d9d1f7e342e).

- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L6141)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_atPanic(func := input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:76](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_ca09e4186464a2bb).

- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L6383)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

  Источник: [dyad.h:88](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L88) · [httpserv.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5162133b7573cf20).

- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L6355)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getBytesReceived(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:99](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_080bdce2df9904b4).

- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L6360)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getBytesSent(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:98](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5d416440fd4f8901).

- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L6365)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

  Источник: [dyad.h:97](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L97) · [httpserv.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f486148b4b283820).

- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L6337)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getSocket(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:100](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_bc0802f1d25621ff).

- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L6370)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getState(stream := input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:95](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_eb501fb38ddf8645).

- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L6302)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:73](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L73) · [echoserv.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_c4c65c183a0edbeb).

- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L6294)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getTime()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [dyad.h:72](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_afb91618be6565a4).

- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L6286)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_getVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [dyad.h:71](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_881aefd1e87296ff).

- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L6317)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:68](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L68) · [echoserv.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f3883e3d797134ff).

- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L6243)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_setNoDelay(stream := input_stream; opt := input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:94](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_38999bb868130675).

- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L6150)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_setTickInterval(seconds := input_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:74](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_fc57773ffeb3deb7).

- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L6222)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_setTimeout(stream := input_stream; seconds := input_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:93](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_982ae3c518460d9d).

- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L6155)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_setUpdateTimeout(seconds := input_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:75](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_5b61c4462fba5bdb).

- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L6327)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:69](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L69) · [echoserv.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_3b09078e8b02fff1).

- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L6451)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_destroy(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:511](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_459544fb1e50a070).

- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L6535)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_get_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:509](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_8ad77c281a13f935).

- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L6632)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_receive(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:506](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_bddda9c53cbe1a94).

- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L6521)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_set_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:508](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_0843378ecce8241f).

- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L6662)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_wait(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:507](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_97a47f0b07fdfda4).

- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L6648)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socketset_select(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:512](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_9b0259f2a5e010de).

- [`net\fcntl`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e)

  Это помогает анализаторам кода/завершению кода, поскольку у него отсутствуют function COMPAT, как определено

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [sockets.h:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L552) · [sockets.h:588](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8008d92d81012e1e).

- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L16416)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_fcntl(s := input_s; cmd := input_cmd; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_dff443e26cbe27f0).

- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L20236)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_getpeername(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2955d42c79e1f5fe).

- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L20243)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_getsockname(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:599](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_4ab31ae92650b714).

- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L20293)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_getsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:600](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5b0e353bbd618ef9).

- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L20257)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_ioctl(s := input_s; cmd := input_cmd; argp := input_argp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:625](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_bd13573fb483e6c3).

- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L19132)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:623](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78cb9f398c26a8e3).

- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L20361)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_select(maxfdp1 := input_maxfdp1; readset := input_readset; writeset := input_writeset; exceptset := input_exceptset; timeout := input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:619](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7a5a65fc1c4b021d).

- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L20275)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_setsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:601](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ae3b5af86fc8cb70).

- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L15706)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_err(conn := input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_014e3fec705d434c).

<a id="example-capi_5d416440fd4f8901"></a>
#### Шаблон вызова: `net\dyad_getBytesSent`

Чтение счётчика отправленных байтов нового потока до соединения или записи.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.dyad_Stream: stream
        return: int
        run:
            return: net\dyad_getBytesSent(stream := stream)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `stream` | A nonnull stream returned by dyad_newStream in an initialized fixture, with no connect, listen or write operation performed. |

Условия этого примера:

- Run this fixture in an isolated dyad lifecycle and check stream allocation.
- The fixture closes the stream and performs the library's normal cleanup; the counter accessor does not take ownership.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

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

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L469)

  Определите, была ли часть приема socket закрыта узлом (таким образом, что последующий вызов apr_socket_read вернет APR_EOF), если buffer приема socket пуст. Эта function не блокирует ожидание ввода-вывода.

  **Результат:** ошибка возвращается, если не удалось определить статус, и в этом случае *atreadeof не изменяется.

  **Форма вызова:**

  ```lm2
  net\apr\socket_atreadeof(sock := input_sock; atreadeof := input_atreadeof)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L388) · [apr_network_io.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8690cde3668e6083).

- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L424)

  Чтение данных из сети.

  **Форма вызова:**

  ```lm2
  net\apr\socket_recv(sock := input_sock; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L650) · [apr_network_io.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d350334eedb35b07).

- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L122)

  Чтение данных из socket. В случае успеха адрес узла, от которого были отправлены данные, копируется в parameter `from`, а parameter len обновляется, чтобы указать количество byte, записанных в buf.

  **Форма вызова:**

  ```lm2
  net\apr\socket_recvfrom(from := input_from; sock := input_sock; flags := input_flags; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L603) · [apr_network_io.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b4a1b33dbe04722b).

- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L249)

  Отправка данных по сети.

  **Форма вызова:**

  ```lm2
  net\apr\socket_send(sock := input_sock; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sendrecv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/network_io/unix/sendrecv.c#L25) · [apr_network_io.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6e0327c06e5dfa3).

- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L308)

  Отправка файла из открытого file descriptor в socket вместе с необязательными заголовками и трейлерами. Эта function по умолчанию действует как блокирующая запись. Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK. Количество фактически отправленных byte хранится в parameter len. parameter offset передается по ссылке без причины; его значение никогда не будет изменено function apr_socket_sendfile().

  **Форма вызова:**

  ```lm2
  net\apr\socket_sendfile(sock := input_sock; file := input_file; hdtr := input_hdtr; offset := input_offset; len := input_len; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L623) · [apr_network_io.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6cb21d3b75285246).

- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L372)

  **Форма вызова:**

  ```lm2
  net\apr\socket_sendto(sock := input_sock; where := input_where; flags := input_flags; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L591) · [apr_network_io.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_56a72a2ba0239006).

- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L266)

  Отправка нескольких buffer по сети.

  **Форма вызова:**

  ```lm2
  net\apr\socket_sendv(sock := input_sock; vec := input_vec; nvec := input_nvec; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_network_io.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L569) · [apr_network_io.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfb1277ddd06ef11).

- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L6168)

  **Форма вызова:**

  ```lm2
  net\dyad\dyad_vwritef(stream := input_stream; fmt := input_fmt; args := input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dyad.h:91](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_8532646cddeca41c).

- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L6211)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:90](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L90) · [echoserv.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_f98987410de1e9b6).

- [`net\dyad_writef`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52)

  **Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Источник: [dyad.h:92](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L92) · [echoserv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_dyad.ru.md#method-capi_0e33c3e6a20bce52).

- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L6581)

  **Форма вызова:**

  ```lm2
  net\enet\enet_socket_send(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [enet.h:505](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_enet.ru.md#method-capi_165657401fb916e2).

- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L20307)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_read(s := input_s; mem := input_mem; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_b3fce336ac426bf1).

- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L20087)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_readv(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:607](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_ed9b23111ed86056).

- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L20323)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_recv(s := input_s; mem := input_mem; len := input_len; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:605](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_de7570fa72eff904).

- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L20343)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_recvfrom(s := input_s; mem := input_mem; len := input_len; flags := input_flags; from := input_from; fromlen := input_fromlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:608](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_60f403675a93888a).

- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L20209)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_recvmsg(s := input_s; message := input_message; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_cd5858bfadb63fd2).

- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L20195)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_send(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:611](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_504f36a5299bb072).

- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L20108)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_sendmsg(s := input_s; message := input_message; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:612](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f502b3f3d3b12b87).

- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L20179)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_sendto(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags; to := input_to; tolen := input_tolen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:613](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_06429e1c8fe0a337).

- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L20799)

  LWIP_NETCONN_SEM_PER_THREAD==1: уничтожить локальный semaphore thread

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_socket_thread_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549) · [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_8ef6492aa7989f4b).

- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L20805)

  LWIP_NETCONN_SEM_PER_THREAD==1: Инициализация локального semaphore thread

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_socket_thread_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548) · [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_22a2ca29edd13188).

- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L20159)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_write(s := input_s; dataptr := input_dataptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:616](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fe2da290ed32a205).

- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L20094)

  **Форма вызова:**

  ```lm2
  net\lwip\lwip_writev(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sockets.h:617](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_631f8ea62e29d528).

- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L17412)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_recv(conn := input_conn; new_buf := input_new_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d8c71afae4c71ef4).

- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L17509)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_send(conn := input_conn; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_270de1054b4c21a2).

- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L17476)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_sendto(conn := input_conn; buf := input_buf; addr := input_addr; port := input_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:340](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_a7ebeb83699684f2).

- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L20839)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_thread_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [api.h:422](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_17a2a5153f434b06).

- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L20844)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_thread_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [api.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_153192d86c52bb8e).

- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L17527)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_write_partly(conn := input_conn; dataptr := input_dataptr; size := input_size; apiflags := input_apiflags; bytes_written := input_bytes_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:343](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_d1460d09a8475405).

- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L17400)

  **Форма вызова:**

  ```lm2
  net\lwip\netconn_write_vectors_partly(conn := input_conn; vectors := input_vectors; vectorcnt := input_vectorcnt; apiflags := input_apiflags; bytes_written := input_bytes_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [api.h:345](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_7677eb51815eb520).

- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L19221)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_recv(pcb := input_pcb; recv := input_recv; recv_arg := input_recv_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_da251f753a81227c).

- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L19208)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_send(pcb := input_pcb; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:538](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L538) · [raw.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_e1d946b9a6b3e176).

- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L19164)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_sendto(pcb := input_pcb; p := input_p; ipaddr := input_ipaddr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L342) · [raw.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3f93291dbc7b1762).

- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L19150)

  **Форма вызова:**

  ```lm2
  net\lwip\raw_sendto_if_src(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; netif := input_netif; src_ip := input_src_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [raw.c:407](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L407) · [raw.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_0f60ea99136ff246).

- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L19836)

  Чтение с последовательного устройства.

  **Результат:** количество фактически полученных byte — может быть 0, если прервано sio_read_abort

  **Форма вызова:**

  ```lm2
  net\lwip\sio_read(fd := input_fd; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L88) · [sio.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2c783adea4619989).

- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L16222)

  Прерывает блокирующий вызов sio_read().

  **Форма вызова:**

  ```lm2
  net\lwip\sio_read_abort(fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L130) · [sio.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_2f33fe80f0a9b8be).

- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L16213)

  Получает один символ от последовательного устройства.

  **Форма вызова:**

  ```lm2
  net\lwip\sio_recv(fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L77) · [sio.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_979622454bff387d).

- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L20036)

  Отправляет один символ на последовательное устройство.

  **Форма вызова:**

  ```lm2
  net\lwip\sio_send(c := input_c; fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L65) · [sio.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_eaff8901b85a15f4).

- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L19846)

  Пытается прочитать с последовательного устройства. То же, что sio_read, но возвращает немедленно, если данные недоступны, и никогда не блокируется.

  **Результат:** количество фактически полученных byte

  **Форма вызова:**

  ```lm2
  net\lwip\sio_tryread(fd := input_fd; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L103) · [sio.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fc5fbddaf2b36286).

- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L19820)

  Записывает на последовательное устройство.

  **Результат:** количество фактически отправленных byte

  **Форма вызова:**

  ```lm2
  net\lwip\sio_write(fd := input_fd; data := input_data; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sio.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L116) · [sio.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_78a1036adf8bb843).

- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L16570)

  **Форма вызова:**

  ```lm2
  net\lwip\sys_thread_new(name := input_name; thread := input_thread; arg := input_arg; stacksize := input_stacksize; prio := input_prio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sys.h:405](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L405) · [sys.h:420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_6fd6419047b6e631).

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
